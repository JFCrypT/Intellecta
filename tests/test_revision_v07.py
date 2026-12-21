import unittest
import numpy as np
from src.produccion.temas import pid,rlc
from src.audio.musica import cortina,mezclar
from src.voz.montaje import planificar,SR,FPS

class Revision(unittest.TestCase):
    def test_pid(self):
        self.assertGreater(abs(pid.O(.7)[2]),pid.z0[2])
        self.assertLess(abs(np.rad2deg(pid.C(12)[2])),.05)
        self.assertGreater(pid.C(12)[0],1.) # no confundir regulación angular con posición
        self.assertAlmostEqual(pid.acciones(pid.z0)[0],pid.KP*pid.z0[2])
    def test_pid_polos_angulares(self):
        # M*l*theta''' + Kd*theta'' + (Kp-(M+m)*g)*theta' + Ki*theta=0
        p=np.roots([pid.M*pid.l,pid.KD,pid.KP-(pid.M+pid.m)*pid.g,pid.KI]);self.assertTrue(np.all(p.real<0))
    def test_rc_rl(self):
        self.assertAlmostEqual(rlc.rc(1)/rlc.V,1-np.exp(-1));self.assertAlmostEqual(rlc.rl(1)/(rlc.V/rlc.R),1-np.exp(-1))
    def test_rlc(self):
        t=np.linspace(0,12,1000);self.assertGreater(max(rlc.BAJA(t)[0]),rlc.V);self.assertTrue(np.all(np.diff(rlc.ALTA(t)[0])>=-1e-8));self.assertTrue(np.allclose(rlc.BAJA(0),[0,0]))
    def test_cortina(self):
        a=cortina(2*SR);self.assertTrue(np.isfinite(a).all());self.assertAlmostEqual(float(np.sqrt(np.mean(a*a))),1,places=5);self.assertEqual(a[0],0)
    def test_ducking(self):
        t=np.arange(4*SR)/SR;v=np.zeros(len(t));v[SR:3*SR]=.16*np.sin(2*np.pi*200*t[SR:3*SR]);m,b=mezclar(v)
        rms=lambda x:np.sqrt(np.mean(x*x));self.assertLess(rms(b[SR+SR//2:2*SR]),rms(b[:SR]));self.assertLess(np.max(abs(m)),.89);self.assertLess(rms(b[SR+SR//2:2*SR])/rms(v[SR+SR//2:2*SR]),.13)
    def test_duracion(self):
        for mod in (pid,rlc):
            plan,a=planificar(mod.CUES,[np.ones(SR)*.1]*len(mod.CUES),mod.MINIMO_ESCENA);self.assertGreaterEqual(len(a)/SR,65);self.assertEqual(len(a),plan[-1]['fin_cuadro']*SR//FPS)
