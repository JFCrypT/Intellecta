from math import exp
import unittest

from src.produccion.temas import pid_horno as m
from src.produccion.temas import pid_horno_ld as ld
from src.produccion.temas import plc_pid_video as v


class EP029PID(unittest.TestCase):
    def test_guion_temporizado(self):
        self.assertEqual(len(v.CUES), len(v.HEAD))
        self.assertEqual(len(v.CUES), 14)
        self.assertEqual(v.DURATION, 84)

    def test_planta_con_retencion_exacta(self):
        rows = m.simular()
        self.assertEqual(len(rows), 301)
        for a, b in zip(rows, rows[1:]):
            eq = m.AMBIENTE + m.GANANCIA_TERMICA * a.salida
            self.assertAlmostEqual(b.temperatura, eq + (a.temperatura-eq)*exp(-m.TS/m.TAU))
            self.assertAlmostEqual(b.t-a.t, m.TS)
            self.assertTrue(0 <= a.salida <= 100)

    def test_derivada_no_salta_con_consigna(self):
        self.assertEqual(m.paso_pid(20, 20, 0, 80)[3], 0)
        self.assertEqual(m.paso_pid(20, 20, 0, 90)[3], 0)
        self.assertLess(m.paso_pid(21, 20, 0, 80)[3], 0)
        self.assertGreater(m.paso_pid(19, 20, 0, 80)[3], 0)

    def test_integracion_en_ambos_limites(self):
        self.assertEqual(m.paso_pid(20, 20, 0, 80)[2:], (0, 0.0, True))
        self.assertTrue(m.paso_pid(100, 100, 0, 80)[4])
        self.assertFalse(m.paso_pid(81, 81, 110, 80)[4])
        self.assertLess(m.paso_pid(81, 81, 110, 80)[2], 110)
        self.assertFalse(m.paso_pid(79, 79, -10, 80)[4])
        self.assertGreater(m.paso_pid(79, 79, -10, 80)[2], -10)

    def test_ambas_respuestas_estables_en_este_ensayo(self):
        con, sin = m.simular(), m.simular(anti=False)
        self.assertAlmostEqual(max(x.temperatura for x in con), 80.12685144, places=5)
        self.assertAlmostEqual(max(x.temperatura for x in sin), 88.76346107, places=5)
        for seq in (con,sin):
            self.assertAlmostEqual(seq[-1].temperatura, m.CONSIGNA, places=3)
            self.assertAlmostEqual(seq[-1].salida, 60., places=3)

    def test_duracion_invalida(self):
        for ts in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                m.simular(ts=ts)

    def test_ladder_equivale_al_controlador_en_toda_la_trayectoria(self):
        previous = None
        for row in m.simular():
            args = (m.CONSIGNA,row.temperatura,previous.temperatura if previous else None,
                    previous.i if previous else 0.)
            left, variables = ld.evaluar_ld(*args,traza=True)
            for a,b in zip(left[:4],(row.salida,row.p,row.i,row.d)):
                self.assertAlmostEqual(a,b,places=10)
            self.assertEqual(left[4],row.i_pausada)
            self.assertEqual(variables["PVAnterior"],row.temperatura)
            previous=row

    def test_ladder_ramas_extremas_y_arranque(self):
        self.assertAlmostEqual(ld.evaluar_ld(80,20)[3],0.)
        for pv,i in ((20,0),(100,0),(81,110),(79,-10),(80,60)):
            u=ld.evaluar_ld(80,pv,pv,i)
            p=m.paso_pid(pv,pv,i,80)
            self.assertEqual(u,p)

    def test_contactos_y_bobina_reproducen_rangos_y_signos(self):
        for bruta,delta,esperado in (
            (0,4,True),(100,4,True),(101,-2,True),(101,2,False),
            (-1,2,True),(-1,-2,False),(101,0,False),(-1,0,False)):
            reg={"Ts":.5,"Bruta":bruta,"DeltaI":delta,"0":0.,"100":100.}
            self.assertEqual(ld.banderas_y_permiso(reg),esperado)
            self.assertEqual(reg["PuedeIntegrar"],esperado)
            self.assertTrue(reg["MuestraOK"])
        reg={"Ts":0,"Bruta":70,"DeltaI":-2,"0":0.,"100":100.}
        self.assertFalse(ld.banderas_y_permiso(reg))
        self.assertFalse(reg["MuestraOK"])


    def test_el_bloque_integrado_comparte_la_interfaz_ld_st(self):
        self.assertEqual(v.PID_INSTANCIA, "PID_Horno")
        self.assertEqual(v.PID_ST[2], "  PID_Horno(")
        for nombre, fuente in v.PID_ENTRADAS:
            self.assertIn(f"    {nombre} := {fuente},", v.PID_ST)
        self.assertEqual(dict(v.PID_ENTRADAS)["Ts"], str(m.TS))
        self.assertEqual(v.PID_ST[12], "    U => Potencia")
        for seconds in (43,49,55,61,67,73):
            self.assertEqual(v.frame(seconds).size, (1080,1920))


    def test_permiso_ladder_no_nc_y_alternativa_st(self):
        casos = {(False,False):False,(False,True):False,(True,False):True,(True,True):False}
        for (sensor,paro),habilita in casos.items():
            self.assertIs(v.permiso_pid(sensor,paro), habilita)
        self.assertEqual(v.PID_ST[0], "HabilitarPID := SensorValido AND NOT Paro;")
        self.assertEqual(v.PID_ST[1], "IF HabilitarPID THEN")
        self.assertEqual(v.PID_ST[14:], ("ELSE", "  Potencia := 0.0;", "END_IF;"))
