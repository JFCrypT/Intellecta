# EP030 · Dos métodos de Ziegler–Nichols para ajustar PID

Guion canónico [SRT](guion.srt), 13 escenas × 6 s, 78 s nominales. Único episodio activo. Fotogramas para revisión; no narrar, elegir pista, montar ni publicar antes de la aprobación visual expresa y los controles aplicables. Toda la planta es una simulación educativa incremental alrededor de un punto de operación, sin una instalación real.

## Método 1 · Curva de reacción (lazo abierto)

`G(s)=K exp(−Ls)/(1+Ts)`, K = 2 °C por punto porcentual de mando, L = 1 s, T = 5 s. Un escalón abierto de +5 puntos porcentuales produce ΔT final de +10 °C. Pendiente en el arranque de esta FOPDT exacta: 10 °C / 5 s. Su tangente derecha parte del quiebre en t=L y alcanza el valor final en t=L+T; la distancia entre cortes es T. Para una curva suave de reacción de una planta real, el procedimiento clásico usa la tangente en la máxima pendiente, sin confundirlo con una medición de este ejemplo.

Regla PID clásica en forma ideal/no interactiva: `Kp = 1,2 T/(KL)`, `Ti = 2L`, `Td = L/2`. Aquí: 3 pto/°C, 2 s, 0,5 s.

## Método 2 · Ganancia última (lazo cerrado)

Lazo cerrado, realimentación unitaria, integral y derivada apagadas, sin saturación. Primera raíz positiva de `ωL + atan(ωT) = π`, `Ku = sqrt(1+(ωT)^2)/K`, `Pu = 2π/ω`. El seno/coseno normalizado mostrado es el **modo crítico analítico**, no datos medidos, respuesta al escalón ni ciclo límite por saturación. Amplitud arbitraria. Solo aparece en la frontera ideal, no se debe confundir con una oscilación transitoria ni se pide provocar oscilaciones en equipo real.

Valor calculado: ωu = 1,688683 rad/s, Ku = 4,251212 pto/°C, Pu = 3,720761 s. Regla PID: `Kp = 0,6Ku`, `Ti = Pu/2`, `Td = Pu/8`: 2,550727 pto/°C; 1,860381 s; 0,465095 s.

Conversión de parámetros desde `C(s)=Kp(1+1/(Ti·s)+Td·s)` a forma paralela: `Ki = Kp/Ti` en pto/(°C·s), `Kd = Kp·Td` en pto·s/°C. No usar directo en un controlador serie ni confundir Ki/Kd con tiempos.

## Comparación calculada y límites

Misma planta, +1 °C de consigna, derivada sobre la **medición** con filtro N=10 (sin salto directo en D por la consigna), retención exacta de planta, retardo puro representado por pasos y discretización h=0,005 s; mando incremental no saturado. El caso no representa una receta de equipo. Asentamiento: primera entrada permanente a la banda de ±2 % dentro de la ventana simulada de 50 s. Curva de reacción: pico 1,6466 °C (+64,66 %), 9,85 s. Ganancia última: pico 1,5646 °C (+56,46 %), 9,535 s. Al reducir el paso a la mitad las conclusiones no cambian. Estos números son específicos de modelo e implementación, no garantías universales.

Storyboard revisado por el propietario el 22/12, 14:13 AR: 1, introducción; 2–5, método 1 completo (escalón, ganancia, tangente y regla PID exclusiva); 6–9, método 2 completo (lazo sólo P, modo crítico, período último y regla PID exclusiva); 10, conversión ideal/paralela; 11–12, comparación posterior; 13, límites. No presentar las reglas como un método unificado. La versión anterior (PR #42) queda preservada, sin aprobación visual. La revisión requiere nueva aprobación visual expresa. No asumir robustez ni resultados con saturación, retardo no modelado o ruido. No inducir oscilaciones en equipos reales; validación y protecciones de ingeniería quedan fuera del alcance.

Fuentes primarias: [Ziegler y Nichols, 1942](https://doi.org/10.1115/1.4019264); [Åström y Hägglund, 2004](https://doi.org/10.1016/j.jprocont.2004.01.002). Modelo, gráficas y números son propios, no reproducciones de figuras fuente.
