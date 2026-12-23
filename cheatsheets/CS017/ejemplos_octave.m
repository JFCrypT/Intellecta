% CS017 — GNU Octave: circuitos y control
% Requisito: paquete control instalado.
clear; clc; close all;
pkg load control;
s = tf('s');

% Circuito RC pasa bajos: salida sobre C.
R = 1e3; C = 100e-6;
tau = R*C;
H = 1/(1 + tau*s);
pole(H)
dcgain(H)

t = 0:0.001:0.5;
figure;
step(H,t); grid on;
[y,t_out] = step(H,t);
assert(max(abs(y(:)-(1-exp(-t_out(:)/tau)))) < 1e-8);

% Respuesta en frecuencia (w en rad/s).
w = logspace(-1,3,400);
figure;
bode(H,w); grid on;
fc = 1/(2*pi*tau)
[mag,phase] = bode(H,1/tau);
assert(abs(20*log10(mag(:))+10*log10(2)) < 1e-6);
assert(abs(phase(:)+45) < 1e-6);

% RLC serie con salida sobre C.
R = 20; L = 0.1; C = 100e-6;
H2 = 1/(L*C*s^2 + R*C*s + 1);
pole(H2)
wn = 1/sqrt(L*C)
xi = R/(2*L*wn)
t = 0:0.0001:0.08;
figure;
step(H2,t); grid on;
[y,t_out] = step(H2,t);
alpha = R/(2*L);
wd = sqrt(wn^2-alpha^2);
ya = 1-exp(-alpha*t_out(:)).*(cos(wd*t_out(:))+(alpha/wd)*sin(wd*t_out(:)));
assert(max(abs(y(:)-ya)) < 1e-7);

% Lazo unitario negativo con ganancia proporcional K.
G = 1/(s*(s+2));
K = 2;
T = feedback(K*G,1);
p = pole(T)
dcgain(T)
assert(max(abs(real(p)+1)) < 1e-8);
assert(max(abs(abs(imag(p))-1)) < 1e-8);
t = 0:0.01:8;
figure;
step(T,t); grid on;
[y,t_out] = step(T,t);
assert(max(abs(y(:)-(1-exp(-t_out(:)).*(cos(t_out(:))+sin(t_out(:)))))) < 1e-7);

% Comparar tres ganancias positivas.
K = [0.5 2 8];
figure;
hold on;
for k = K
  [y,tt] = step(feedback(k*G,1),t);
  plot(tt,y);
end
grid on; hold off;
legend('K=0.5','K=2','K=8');
figure;
rlocus(G,0.025,0,8); grid on;
for k = [0.5 1 2 8]
  pole(feedback(k*G,1))
end
