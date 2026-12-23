"""Independent checks for the two mathematical illustrations, not a blow-up solver."""
import numpy as np
def shear(y,t,nu,k):
    return np.exp(-nu*k*k*t)*np.sin(k*y)
def energy_scale(ell):
    return ell**-2*ell**3
def validate():
    y=np.linspace(-2,2,401); nu=.12;k=2.;t=.7;h=1e-4
    v=shear(y,t,nu,k)
    dt=(shear(y,t+h,nu,k)-shear(y,t-h,nu,k))/(2*h)
    dyy=(shear(y+h,t,nu,k)-2*v+shear(y-h,t,nu,k))/h**2
    residual=float(np.max(abs(dt-nu*dyy)))
    assert residual<1e-7
    # In this ansatz u_y=u_z=0, u_x independent of x, so div u
    # and (u dot grad)u both vanish identically.
    ell=np.array([1,.5,.25,.125])
    assert np.allclose(energy_scale(ell),ell)
    # Area-preserving animation: w * h constant, third axis fixed.
    u=np.linspace(0,1,201);w=265-100*u;hh=220*265/w
    err=float(max(abs(w*hh-220*265)))
    assert err<1e-9
    return residual,err
if __name__=='__main__': print('PASS shear residual, area drift:',validate())
