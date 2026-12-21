"""Prueba de navegador del prototipo, con datos ficticios en una base temporal."""
import argparse
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import uuid

from playwright.sync_api import sync_playwright, expect

from src.operacion.cola import Cola
from src.operacion.produccion import ColaProduccion

def ejecutar(chromium, salida):
    salida.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as carpeta:
        db=Path(carpeta)/"prueba.sqlite3"
        clave=secrets.token_urlsafe(32)
        cola=ColaProduccion(Cola(db))
        cola.encolar("Simulación de prueba: respuesta de un péndulo invertido",origen="automatico",clave=uuid.uuid4().hex)
        cola.reclamar(lease=900)
        cola.encolar("Prueba automática: carga de un capacitor",origen="automatico",clave=uuid.uuid4().hex)
        with socket.socket() as s:
            s.bind(("127.0.0.1",0))
            port=s.getsockname()[1]
        env={**os.environ,"INTELLECTA_DB":str(db),"INTELLECTA_DASHBOARD_CLAVE":clave}
        proceso=subprocess.Popen([sys.executable,"-m","uvicorn",
                   "src.operacion.dashboard:desde_entorno","--factory","--host","127.0.0.1","--port",str(port)],
                   env=env, stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            for i in range(50):
                with socket.socket() as s:
                    if s.connect_ex(("127.0.0.1",port))==0:
                        break
                time.sleep(.1)
            with sync_playwright() as p:
                browser=p.chromium.launch(executable_path=str(chromium),args=["--no-sandbox","--disable-gpu"])
                contexto=browser.new_context(http_credentials={"username":"intellecta","password":clave},
                                             viewport={"width":1440,"height":1150},timezone_id="America/Argentina/Buenos_Aires")
                page=contexto.new_page()
                errores=[]
                page.on("pageerror",lambda error:errores.append(str(error)))
                page.goto(f"http://127.0.0.1:{port}/")
                page.get_by_role("button",name="Pausar sistema").wait_for()
                page.locator("#prompt").fill("Explicá el filtro de Kalman con una trayectoria y mediciones ruidosas.")
                page.get_by_role("button",name="Agregar pedido prioritario").click()
                page.locator("#estado-pedido").get_by_text("registrado con prioridad manual.",exact=False).wait_for()
                page.locator("#prompt").fill("Mostrá cómo un circuito RC suaviza una señal cuadrada.")
                page.get_by_role("button",name="Agregar pedido prioritario").click()
                expect(page.locator("#manuales")).to_have_text("2")
                assert "Kalman" in page.locator("#proximo").inner_text()
                assert "péndulo" in page.locator("#activo").inner_text()
                assert "Kalman" in page.locator("#solicitudes tr").nth(0).inner_text()
                assert "circuito RC" in page.locator("#solicitudes tr").nth(1).inner_text()
                assert "capacitor" in page.locator("#solicitudes tr").nth(2).inner_text()
                page.reload()
                expect(page.locator("#manuales")).to_have_text("2")
                page.get_by_role("button",name="Pausar sistema").click()
                page.get_by_role("button",name="Reanudar sistema").wait_for()
                page.get_by_role("button",name="Reanudar sistema").click()
                page.get_by_role("button",name="Pausar sistema").wait_for()
                page.screenshot(path=str(salida/"dashboard.png"),full_page=True)
                page.set_viewport_size({"width":390,"height":844})
                page.screenshot(path=str(salida/"dashboard-movil.png"),full_page=True)
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                page.on("dialog",lambda d:d.accept())
                page.locator("#solicitudes tr").nth(0).get_by_role("button",name="Cancelar").click()
                expect(page.locator("#manuales")).to_have_text("1")
                assert "circuito RC" in page.locator("#proximo").inner_text()
                assert not errores,errores
                browser.close()
        finally:
            proceso.terminate()
            proceso.wait(timeout=10)
    print("PASS: navegador autenticado, ingreso de pedidos, prioridad FIFO manual, persistencia tras recarga, pausa/reanudación, cancelación y vista móvil sin desborde horizontal. Datos ficticios.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium",type=Path,required=True)
    parser.add_argument("--salida",type=Path,default=Path("build/dashboard-prueba"))
    a=parser.parse_args()
    ejecutar(a.chromium.resolve(),a.salida)
