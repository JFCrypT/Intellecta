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
[y,t_out] = step(H,t);
assert(max(abs(y(:)-(1-exp(-t_out(:)/tau)))) < 1e-8);

% Respuesta en frecuencia (w en rad/s).
w = logspace(-1,3,400);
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
[y,t_out] = step(T,t);
assert(max(abs(y(:)-(1-exp(-t_out(:)).*(cos(t_out(:))+sin(t_out(:)))))) < 1e-7);

% Comparar tres ganancias positivas.
K = [0.5 2 8];
for k = K
  [y,tt] = step(feedback(k*G,1),t);
end
% Lugar de raices, sin ventana grafica.
[rlocus_poles,k_break] = rlocus(G,0.025,0,8);
assert(rows(rlocus_poles)==2);
assert(columns(rlocus_poles)>100);
assert(abs(k_break-1)<1e-12);
% Ganancia recuperada desde la ecuacion caracteristica s^2+2s+K.
q = -(rlocus_poles.^2 + 2*rlocus_poles);
assert(max(abs(imag(q(:))))<1e-12);
assert(max(abs(q(1,:)-q(2,:)))<1e-12);
assert(min(real(q(:))) > -1e-12);
assert(max(real(q(:))) <= 8+1e-12);
for k = [0.5 1 2 8]
  pp=pole(feedback(k*G,1));
  assert(max(abs(pp.^2+2*pp+k))<1e-12);
  xi=1/sqrt(k);
  fprintf('K=%g, xi=%.6f\n',k,xi);
  disp(pp);
end
D = [real(q(1,:)); real(rlocus_poles(1,:)); imag(rlocus_poles(1,:)); real(rlocus_poles(2,:)); imag(rlocus_poles(2,:))].';
assert(max(abs(D(:,1) - sort(D(:,1))))<1e-12);
fname = fullfile(fileparts(mfilename('fullpath')),'rlocus_octave.tsv');
dlmwrite(fname,D,'delimiter',char(9),'precision','%.17g');
fprintf('Pares de polos del lugar calculados: %d\n', rows(D));
disp('NATIVE_NUMERIC_QA_PASS');
