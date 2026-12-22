from itertools import product
import unittest

from src.produccion.temas import plc
from src.produccion.temas import plc_tanque_comparacion as v
from src.produccion.temas.revision import wrap


class TanqueEP032(unittest.TestCase):
    def test_tabla_booleana_completa_y_ep021(self):
        for bajo, alto, anterior in product((0,1),repeat=3):
            con_ep021=plc.calcular(bajo,alto,anterior)
            self.assertEqual(v.ejecutar_ld(bajo,alto,anterior),(con_ep021,con_ep021))
            self.assertEqual(v.ejecutar_st(bajo,alto,anterior),(con_ep021,con_ep021))
        self.assertEqual(v.ejecutar_ld(1,1,1),(0,0))

    def test_transiciones_fisicas_y_memoria(self):
        m=0
        for nivel,objetivo in ((.5,0),(.18,1),(.5,1),(.73,0),(.5,0)):
            m,do=v.ejecutar_ld(*plc.sensores(nivel),m)
            self.assertEqual((m,do),(objetivo,objetivo))
        self.assertEqual(plc.sensores(plc.NIVEL_MIN),(0,0))
        self.assertEqual(plc.sensores(plc.NIVEL_MAX),(0,1))

    def test_storyboard_renders(self):
        self.assertEqual(len(v.HEAD),len(v.CUES))
        self.assertEqual(v.DURATION,78)
        for i,t in enumerate(range(3,78,6)):
            self.assertEqual(v.frame(t).size,(1080,1920))
            self.assertLessEqual(len(wrap(v.CUES[i][2],780,42)),4)
