import tempfile
import unittest
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from fastapi.testclient import TestClient

from src.operacion.cola import Cola, FILTROS
from src.operacion.produccion import ColaProduccion, LIMITE_PROMPT
from src.operacion.dashboard import crear_app


class PedidosPrioritarios(unittest.TestCase):

    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db=Path(self.tmp.name)/"operacion.sqlite3"
        self.ahora=1000.
        self.cola=Cola(self.db,lambda:self.ahora)
        self.produccion=ColaProduccion(self.cola)

    def encolar(self,prompt,origen="manual",clave=None,**kw):
        return self.produccion.encolar(prompt,origen=origen,clave=clave or uuid.uuid4().hex,**kw)

    def completar(self,t):
        self.produccion.completar(t,sha256="a"*64,artefacto="prueba/resultado.mp4")

    def test_prioridad_y_fifo(self):
        a=self.encolar("Auto primero","automatico")
        b=self.encolar("Pedido primero")
        c=self.encolar("Pedido segundo")
        d=self.encolar("Auto segundo","automatico")
        self.assertEqual([t["id"] for t in self.produccion.resumen()["pendientes"]],
                         [b["id"],c["id"],a["id"],d["id"]])
        obtenidos=[]
        while t:=self.produccion.reclamar():
            obtenidos.append(t["id"]); self.completar(t)
        self.assertEqual(obtenidos,[b["id"],c["id"],a["id"],d["id"]])

    def test_no_interrumpe_produccion_activa(self):
        a=self.encolar("Automático activo","automatico")
        t=self.produccion.reclamar()
        otro=self.encolar("Automático en cola","automatico")
        b=self.encolar("Pedido urgente")
        self.assertEqual(t["id"],a["id"])
        self.assertEqual(self.produccion.resumen()["activa"]["id"],a["id"])
        self.assertIsNone(self.produccion.reclamar())
        self.completar(t)
        t=self.produccion.reclamar()
        self.assertEqual(t["id"],b["id"])
        self.completar(t)
        self.assertEqual(self.produccion.reclamar()["id"],otro["id"])

    def test_concurrencia_un_solo_reclamo(self):
        self.encolar("Uno")
        self.encolar("Dos")
        with ThreadPoolExecutor(4) as e:
            ts=list(e.map(lambda _:self.produccion.reclamar(),range(4)))
        self.assertEqual(sum(t is not None for t in ts),1)

    def test_idempotencia_concurrente(self):
        k=uuid.uuid4().hex
        with ThreadPoolExecutor(4) as e:
            ts=list(e.map(lambda _:self.encolar("Mismo pedido",clave=k),range(4)))
        self.assertEqual(len(set(t["id"] for t in ts)),1)
        self.assertEqual(len(self.produccion.resumen()["pendientes"]),1)
        with self.assertRaises(ValueError):
            self.encolar("Otro pedido",clave=k)

    def test_persistencia(self):
        p=self.encolar("Tema persistente")
        nueva=ColaProduccion(Cola(self.db,lambda:self.ahora))
        self.assertEqual(nueva.resumen()["pendientes"][0]["id"],p["id"])

    def test_pausa_global_con_reserva_activa(self):
        self.encolar("Uno")
        self.cola.pausa(True)
        self.assertIsNone(self.produccion.reclamar())
        self.cola.pausa(False)
        t=self.produccion.reclamar()
        self.cola.pausa(True)
        self.completar(t)
        self.encolar("Pendiente")
        self.assertIsNone(self.produccion.reclamar())

    def test_reintento_manual_no_adelanta_automatico(self):
        a=self.encolar("Auto","automatico")
        b=self.encolar("Manual",max_intentos=2)
        t=self.produccion.reclamar()
        self.assertEqual(t["id"],b["id"])
        self.produccion.fallar(t,"transitorio")
        self.assertIsNone(self.produccion.reclamar())
        self.ahora+=3
        t=self.produccion.reclamar()
        self.assertEqual(t["id"],b["id"])
        self.produccion.fallar(t,"transitorio")
        self.assertEqual(self.produccion.resumen()["historial"][0]["estado"],"fallido")
        self.assertEqual(self.produccion.reclamar()["id"],a["id"])

    def test_reserva_vencida_con_fencing(self):
        self.encolar("Pedido")
        vieja=self.produccion.reclamar(lease=1)
        self.ahora+=2
        nueva=self.produccion.reclamar()
        self.assertNotEqual(vieja["token"],nueva["token"])
        with self.assertRaises(ValueError):
            self.completar(vieja)
        self.completar(nueva)

    def test_renovar_reserva(self):
        self.encolar("Pedido")
        t=self.produccion.reclamar(lease=2)
        self.ahora+=1
        self.produccion.renovar(t,lease=5)
        self.ahora+=3
        self.assertIsNone(self.produccion.reclamar())
        self.completar(t)

    def test_cancelar_pendiente_no_activo(self):
        a=self.encolar("Cancelar")
        b=self.encolar("Producir")
        self.assertEqual(self.produccion.cancelar(a["id"])["estado"],"cancelado")
        self.assertEqual(self.produccion.cancelar(a["id"])["estado"],"cancelado")
        t=self.produccion.reclamar()
        self.assertEqual(t["id"],b["id"])
        with self.assertRaises(ValueError):
            self.produccion.cancelar(b["id"])

    def test_no_habilita_publicacion(self):
        self.encolar("Video")
        self.completar(self.produccion.reclamar())
        r=self.produccion.resumen()["historial"][0]["resultado"]
        self.assertEqual(r["estado_calidad"],"cuarentena")
        self.assertFalse(r["publicacion_permitida"])
        self.assertFalse(self.produccion.resumen()["worker_habilitado"])

    def test_validaciones(self):
        for p in ("","  ","x"*(LIMITE_PROMPT+1),"x\x00y"):
            with self.assertRaises(ValueError):
                self.encolar(p)
        with self.assertRaises(ValueError):
            self.encolar("Texto",origen="no")
        with self.assertRaises(ValueError):
            self.encolar("Texto",clave="no")

    def test_migracion_y_separacion_de_publicacion(self):
        db=Path(self.tmp.name)/"legado.sqlite3"
        legado=Cola(db,lambda:self.ahora)
        legado.registrar("DEMO", "Prueba histórica", "1", "a"*64,
                         dict.fromkeys(FILTROS,True),{},simulacion=True)
        clave=legado.programar_simulacion("DEMO","instagram")
        prod=ColaProduccion(legado)
        prod.encolar("Pedido real",origen="manual",clave=uuid.uuid4().hex)
        self.assertEqual(legado.resumen()["trabajos"][0]["id"],clave)
        t=legado.reclamar()
        legado.publicar_simulado(t)
        legado.completar(t)
        self.assertEqual(len(prod.resumen()["pendientes"]),1)
        self.assertFalse(prod.resumen()["publicacion_real_habilitada"])

    def test_api_protegida_y_pedido(self):
        clave="clave-exclusiva-de-prueba-1234"
        auth=("intellecta",clave)
        headers={"X-Intellecta":"supervision"}
        ruta="/api/produccion/pedidos"
        body={"prompt":"¿Cómo funciona Kalman?","clave":uuid.uuid4().hex}
        with TestClient(crear_app(self.db,clave)) as c:
            self.assertEqual(c.get("/api/produccion").status_code,401)
            self.assertEqual(c.post(ruta,json=body,headers=headers).status_code,401)
            self.assertEqual(c.post(ruta,json=body,auth=auth).status_code,403)
            self.assertEqual(c.post(ruta,json={**body,"origen":"automatico"},auth=auth,headers=headers).status_code,422)
            r=c.post(ruta,json=body,auth=auth,headers=headers)
            self.assertEqual(r.status_code,201)
            pedido=r.json()
            self.assertEqual(pedido["origen"],"manual")
            self.assertNotIn("token",pedido)
            self.assertNotIn("clave",pedido)
            tekrar=c.post(ruta,json=body,auth=auth,headers=headers)
            self.assertEqual(tekrar.json()["id"],pedido["id"])
            q=c.get("/api/produccion",auth=auth).json()
            self.assertEqual(q["pendientes"][0]["id"],pedido["id"])
            self.assertFalse(q["worker_habilitado"])
            self.assertIn("Generar video a pedido",c.get("/",auth=auth).text)
            self.assertEqual(c.post(f"/api/produccion/{pedido['id']}/cancelar",auth=auth).status_code,403)
            self.assertEqual(c.post(f"/api/produccion/{pedido['id']}/cancelar",auth=auth,headers=headers).status_code,200)
            self.assertFalse(c.get("/api/produccion",auth=auth).json()["pendientes"])


if __name__=="__main__":
    unittest.main()
