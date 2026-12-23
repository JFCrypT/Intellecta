// Validación numérica sin gráficos (Scilab CLI).
clear;
s=poly(0,"s");
tau=1000*100e-6;
Hrc=syslin("c",1/(tau*s+1));
t=0:0.001:0.5;
v=csim("step",t,Hrc);
assert_checkalmostequal(v, 1-exp(-t/tau), 1e-4, 1e-5);
fc=1/(2*%pi*tau);
h=repfreq(Hrc,fc);
assert_checkalmostequal(h,0.5-0.5*%i,1e-7,1e-9);
Hrlc=syslin("c",1/(0.1*100e-6*s^2+20*100e-6*s+1));
p=roots(Hrlc.den);
assert_checkalmostequal(real(p),-100*ones(p),1e-6,1e-6);
assert_checkalmostequal(abs(imag(p)),300*ones(p),1e-6,1e-6);
t2=0:0.0001:0.06;
v2=csim("step",t2,Hrlc);
a=100; wd=300;
ref=1-exp(-a*t2).*(cos(wd*t2)+a/wd*sin(wd*t2));
assert_checkalmostequal(v2,ref,1e-4,1e-5);
G=syslin("c",1/(s*(s+2)));
T=(2*G) /. 1;
p=roots(T.den);
assert_checkalmostequal(real(p),-ones(p),1e-6,1e-6);
assert_checkalmostequal(abs(imag(p)),ones(p),1e-6,1e-6);
t3=0:0.01:10;
y=csim("step",t3,T);
ref=1-exp(-t3).*(cos(t3)+sin(t3));
assert_checkalmostequal(y,ref,1e-4,1e-5);
Ks=[0.5;2;8];
Y=zeros(length(t3),length(Ks));
for k=1:length(Ks)
    Tk=(Ks(k)*G) /. 1;
    Y(:,k)=csim("step",t3,Tk)';
end
assert_checkequal(size(Y),[1001 3]);
assert_checkalmostequal(Y(:,2),y',1e-5,1e-6);
disp("CS018 PASS");
exit;
