import math,json
from decimal import Decimal as D
assert round(math.pi*150**2)==70686
assert D(90)/D(100)*100==90
E=1;mun=2;mup=1;n=3;p=2;q=1;vn=-mun*E;vp=mup*E
J=-q*n*vn+q*p*vp;assert J==q*(n*mun+p*mup)*E
cd=[D('.33')*lam/na for lam,na in [(D(193),D('1.35')),(D('13.5'),D('.33')),(D('13.5'),D('.55'))]]
assert abs(cd[0]-D('47.18'))<D('.005') and cd[1:]==[D('13.5'),D('8.1')]
# NMOS linear: Vds positive below overdrive -> positive conventional Id.
for a in [D('.1'),D('.5'),D(1),D(2)]:
 for r in [D('.01'),D('.25'),D('.5'),D('.99')]:
  vds=a*r;assert a*vds-vds*vds/2>0
json.dump(dict(status='PASS',wafer_area_mm2=math.pi*150**2,yield_percent=90,drift_current='opposite carrier drift, both conventional contributions aligned E',Rayleigh_CD_nm=list(map(str,cd)),NMOS_linear_16_checks='PASS'),open('qa_numeric.json','w'),indent=2)
