import unittest
from pathlib import Path
from scripts.reproducir_preproduccion_local import ROOT, SCENES, run
from scripts.verificar_entorno_local import versions

class MigracionLocal(unittest.TestCase):
    def test_adaptador_restringido(self):
        with self.assertRaises(ValueError):run('EP999',ROOT/'build')
        with self.assertRaises(ValueError):run('EP041',ROOT/'episodes')
    def test_catalogo_explicito(self):
        self.assertEqual(SCENES['EP041'][0],7)
        self.assertEqual(SCENES['EP036'][1][4],.85/2.4)
    def test_dependencia_ausente(self):
        self.assertEqual(versions(['intellecta_dependency_nonexistent'])['intellecta_dependency_nonexistent'],None)
