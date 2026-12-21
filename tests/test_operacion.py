import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from fastapi.testclient import TestClient
from src.operacion.cola import Cola, FILTROS
from src.operacion.piloto import demo, importar_ep001
from src.operacion.dashboard import crear_app


class PruebasOperacion(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "cola.db"
        self.ahora = 1000.0
        self.cola = Cola(self.db, lambda: self.ahora)
        self.aprobados = dict.fromkeys(FILTROS, True)

    def alta(self, simulacion=True, filtros=None):
        return self.cola.registrar("DEMO", "Caso de prueba", "1", "b"*64,
                                   filtros or self.aprobados, {}, simulacion=simulacion)

    def trabajo(self):
        self.alta()
        return self.cola.programar_simulacion("DEMO", "instagram")

    def test_ep001_cuarentena(self):
        self.assertEqual(importar_ep001(self.cola), "cuarentena")
        with self.assertRaises(ValueError):
            self.cola.programar_simulacion("EP001-v0.2", "instagram")

    def test_filtro_pendiente(self):
        filtros = {**self.aprobados, "licencias": None}
        self.assertEqual(self.alta(filtros=filtros), "cuarentena")
        with self.assertRaises(ValueError):
            self.cola.programar_simulacion("DEMO", "instagram")

    def test_sin_publicacion_real_aun_aprobado(self):
        self.alta(simulacion=False)
        with self.assertRaises(ValueError):
            self.cola.programar_simulacion("DEMO", "instagram")

    def test_filtros_incompletos(self):
        with self.assertRaises(ValueError):
            self.alta(filtros={"cientifico": True})

    def test_plataforma_no_admitida(self):
        self.alta()
        with self.assertRaises(ValueError):
            self.cola.programar_simulacion("DEMO", "youtube")

    def test_registro_inmutable(self):
        self.alta()
        with self.assertRaises(ValueError):
            self.cola.registrar("DEMO", "Otro título", "1", "b"*64,
                                self.aprobados, {}, simulacion=True)

    def test_idempotencia_y_doble_plataforma(self):
        a = demo(self.cola)
        b = demo(Cola(self.db, lambda: self.ahora))
        self.assertEqual(a["recibos_simulados"], 2)
        self.assertEqual(b["recibos_simulados"], 2)
        self.assertEqual(len(b["trabajos"]), 2)
        self.assertEqual(len(a["eventos"]), len(b["eventos"]))
        self.assertFalse(b["publicacion_real_habilitada"])

    def test_reclamo_concurrente(self):
        self.trabajo()
        with ThreadPoolExecutor(2) as executor:
            recibidos = list(executor.map(lambda _: self.cola.reclamar(), range(2)))
        self.assertEqual(sum(t is not None for t in recibidos), 1)

    def test_pausa_y_reanudacion(self):
        self.trabajo()
        self.cola.pausa(True)
        self.assertIsNone(self.cola.reclamar())
        self.cola.pausa(False)
        t = self.cola.reclamar()
        self.cola.pausa(True)
        with self.assertRaises(ValueError):
            self.cola.publicar_simulado(t)
        self.cola.pausa(False)
        self.cola.publicar_simulado(t)
        self.cola.completar(t)
        self.assertEqual(self.cola.resumen()["recibos_simulados"], 1)

    def test_reintento_backoff_y_tope(self):
        self.trabajo()
        for espera in (2,4,8):
            t = self.cola.reclamar()
            self.cola.fallar(t,"transitorio")
            self.assertIsNone(self.cola.reclamar())
            self.ahora += espera
        self.assertIsNone(self.cola.reclamar())
        self.assertEqual(self.cola.resumen()["trabajos"][0]["estado"], "fallido")

    def test_error_permanente(self):
        self.trabajo()
        self.cola.fallar(self.cola.reclamar(), "permanente", recuperable=False)
        self.ahora += 60
        self.assertIsNone(self.cola.reclamar())

    def test_recuperacion_antes_de_accion(self):
        self.trabajo()
        t = self.cola.reclamar(lease=1)
        self.ahora += 2
        nuevo = self.cola.reclamar()
        self.assertNotEqual(nuevo["token"], t["token"])
        with self.assertRaises(ValueError):
            self.cola.publicar_simulado(t)
        self.cola.publicar_simulado(nuevo)
        self.cola.completar(nuevo)

    def test_recuperacion_despues_de_accion_sin_duplicar(self):
        self.trabajo()
        t = self.cola.reclamar(lease=1)
        self.assertEqual(self.cola.publicar_simulado(t), self.cola.publicar_simulado(t))
        self.ahora += 2
        nueva = Cola(self.db, lambda: self.ahora)
        self.assertIsNone(nueva.reclamar())
        datos = nueva.resumen()
        self.assertEqual(datos["recibos_simulados"], 1)
        self.assertEqual(datos["trabajos"][0]["estado"], "completado")

    def test_dashboard_autenticacion_y_pausa(self):
        clave = "clave-exclusiva-de-prueba-1234"
        with TestClient(crear_app(self.db, clave)) as c:
            auth = ("intellecta", clave)
            self.assertEqual(c.get("/").status_code, 401)
            self.assertEqual(c.get("/api/resumen", auth=("intellecta","incorrecta")).status_code, 401)
            self.assertEqual(c.get("/", auth=auth).status_code, 200)
            self.assertEqual(c.get("/api/resumen", auth=auth).status_code, 200)
            self.assertEqual(c.post("/api/pausa/true", auth=auth).status_code, 403)
            self.assertEqual(c.post("/api/pausa/true", auth=auth,
                                    headers={"X-Intellecta":"supervision"}).status_code, 200)
            self.assertTrue(self.cola.resumen()["pausa"])
            self.assertEqual(c.get("/docs", auth=auth).status_code, 404)

    def test_rechaza_clave_debil(self):
        with self.assertRaises(ValueError):
            crear_app(self.db, "123")


if __name__ == "__main__":
    unittest.main()
