import importlib.util
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location('ep038_model',Path(__file__).resolve().parents[1]/'episodes/EP038/produccion/model.py')
aes=importlib.util.module_from_spec(spec);spec.loader.exec_module(aes)
class TestAES(unittest.TestCase):
    def test_nist_intermediate_states(self):
        self.assertEqual(aes.verify(),40)
    def test_mix_and_round_key(self):
        t=aes.trace()
        self.assertEqual(t[3][2][:4].hex(),'529f16c2')
        self.assertEqual(aes.expand(aes.K)[1].hex(),'a0fafe1788542cb123a339392a6c7605')
        self.assertEqual(t[4][2][0],0xf2)
    def test_gf(self):
        self.assertEqual(aes.mul(2,0xbf),0x65)
        for a in range(1,256):self.assertEqual(aes.mul(a,aes.power(a,254)),1)
