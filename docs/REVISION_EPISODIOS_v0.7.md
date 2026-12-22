# Revisión científica de EP001 y EP002

## EP001 — PID angular del carro-péndulo

Mismo modelo ideal no lineal de masa puntual, barra sin masa, sin fricción. Ángulo positivo hacia la derecha, error definido como θ−0 para la convención de fuerza elegida. F = Kp·θ + Ki·∫θ dt + Kd·θ̇. Ganancias 40 N/rad, 8 N/(rad·s), 10 N·s/rad. La aceleración del carro contrarresta la inclinación. La dinámica angular linealizada tiene polinomio M·l·s³ + Kd·s² + [Kp−(M+m)g]·s + Ki. Polos angulares estables; no se afirma estabilidad del estado completo ni global. Sin control, 8° pasan a 71,46° en 0,7 s; con PID, θ≈−0,0248° a los 12 s, carro desplazado ≈1,80 m. Un lazo adicional sería necesario para regular posición. No se modelan saturación, límites de riel, ruido ni filtrado derivativo. Simulación educativa, no diseño de hardware validado.

## EP002 — RC, RL y RLC serie

Fuente ideal escalón 5 V, estados iniciales nulos. RC: RC·dvC/dt + vC = Vs, τ=RC; RL: L·di/dt + R·i = Vs, τ=L/R. Ambos τ=1 s en los ejemplos. RLC: dvC/dt=i/C, di/dt=(Vs−Ri−vC)/L; al eliminar i, LC·d²vC/dt² + RC·dvC/dt + vC = Vs. L=2 H, C=0,5 F, R=1 Ω subamortiguado y R=6 Ω sobreamortiguado; R crítica=2√(L/C)=4 Ω. La resistencia afecta los polos, no agrega un estado de almacenamiento. El orden dinámico es la dimensión de estados independientes; contar C y L funciona cuando sus estados son independientes, no en toda topología. El orden de una función de transferencia particular puede ser menor por cancelaciones o modos no observables/controlables.

## Estado

Guiones y animaciones nuevas de 12 y 14 escenas, vistas previas 72 y 84 s, Full HD, 30 fps codificados (15 cuadros distintos/s para revisión). Ambas decodificadas. No hay narración nueva: el entorno no puede resolver huggingface.co y carece de llama.cpp/SNAC. Se probó la música con narración histórica, no se reutiliza esa voz para fingir el nuevo guion. El flujo de validación remoto admite los dos casos nuevos y deberá sintetizar, verificar ASR y montar a 30 cuadros distintos/s. No se declara calidad final, acento, licencia ni aprobación comercial. Publicación bloqueada.

## Adenda v0.8
El fotograma v0.7 muestra N en las fuerzas P, I, D y ganancias K sin unidad; no eran tres ganancias en N. La v0.8 explicita las tres unidades y revisa la narración. La cortina se reemplaza por la nueva versión de 116 BPM. EP002 conserva el guion v0.7.
