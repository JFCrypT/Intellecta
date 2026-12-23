// Intellecta / Scilab: modelos continuos, ejemplos SISO.
// Abrir en SciNotes y ejecutar. Los gráficos requieren interfaz gráfica.
clear;
clc;
s = poly(0, "s");
R = 1000;
C = 100e-6;
tau = R*C;
Hrc = syslin("c", 1/(tau*s+1));

// Respuesta al escalón de 1 V, condiciones iniciales nulas.
t = 0:0.001:0.5;
v = csim("step", t, Hrc);
scf(1); clf();
plot(t, v);
xlabel("Tiempo (s)"); ylabel("vC (V)");
xgrid();

// Bode: Scilab recibe frecuencias en Hz.
fc = 1/(2*%pi*tau);
disp(fc);
scf(2); clf();
bode(Hrc, 0.01, 100);

// RLC serie con salida en el capacitor.
R = 20; L = 0.1; C = 100e-6;
Hrlc = syslin("c", 1/(L*C*s^2+R*C*s+1));
p = roots(Hrlc.den);
disp(p);
t2 = 0:0.0001:0.06;
v2 = csim("step", t2, Hrlc);
scf(3); clf();
plot(t2, v2);
xlabel("Tiempo (s)"); ylabel("vC (V)");
xgrid();

// Realimentación unitaria negativa: /. (barra-punto).
G = syslin("c", 1/(s*(s+2)));
K = 2;
T = (K*G) /. 1;
disp(roots(T.den));
t3 = 0:0.01:10;
y = csim("step", t3, T);
scf(4); clf();
plot(t3, y);
xlabel("Tiempo (s)"); ylabel("y(t)");
xgrid();

// Comparar ganancias sin modificar el modelo de planta.
Ks = [0.5; 2; 8];
Y = zeros(length(t3), length(Ks));
for k = 1:length(Ks)
    Tk = (Ks(k)*G) /. 1;
    Y(:,k) = csim("step", t3, Tk)';
end
scf(5); clf();
plot(t3', Y);
legend("K=0.5", "K=2", "K=8");
xlabel("Tiempo (s)"); ylabel("y(t)");
xgrid();
