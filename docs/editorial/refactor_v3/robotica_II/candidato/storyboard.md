# Robótica matemática II · orientación espacial

Convención única: rotaciones activas, vectores columna, ejes globales fijos, mano derecha. La orientación del gripper se estudia a centro fijo; no se afirma resolver la cinemática completa del manipulador. Su e_y local marca una llave asimétrica. Secuencia A: primero Z+90°, luego X+90°, matriz RxRz y e_y→−e_x. Secuencia B: primero X+90°, luego Z+90°, RzRx y e_y→e_z. Se ve por qué una ranura de orientación B acepta llave B y no A; no se simula colisión o controlador.

## EP154 · Dos giros, dos resultados
1. 0–6s: zoom desde ranura a dos muñecas, giro simultáneo; pregunta «¿Por qué sólo una encaja si las dos giran 90 grados dos veces?».
2. 6–16s: ejes de referencia global y local, misma llave de partida; orientar primero Z, luego X. La marca sigue y→−x→−x; el cuerpo cambia completamente.
3. 16–27s: invertir el orden, X y Z (y→z→z). Mostrar la rotación completa vs sólo el eje marcado.
4. 27–43s: columnas de la matriz son ejes locales expresados globalmente. A=RxRz; B=RzRx. El factor derecho actúa primero en convención de columna.
5. 43–54s: RᵀR=I indica ortogonalidad; det R=+1 preserva orientación derecha. Las dos son rotaciones válidas, distintas.
6. 54–65s: ambas orientaciones al objetivo: la segunda corresponde a ranura B, la primera no. Puente: «¿Y si describimos cualquier orientación con tres números?».

## EP155 · Euler y el bloqueo de cardán
1. Gancho: dos controles giran de 0° a 60° mientras el gripper permanece inmóvil. ¿Cómo es posible?
2. Convención yaw ψ, pitch θ y roll φ: intrínseca ZYX equivale a extrínseca XYZ. R=Rz(ψ)Ry(θ)Rx(φ). Dibujar ejes locales y globales y explicar orden.
3. θ=90°; dos tripletas (ψ,θ,φ)=(0,90,0) y (60,90,60) dan exactamente misma R. A esa inclinación, sólo ψ−φ distingue ambas; barrido simultáneo que conserva diferencia.
4. Con θ=0°, repetir mismo barrido: ahora orientación cambia. Gripper se mueve en espacio, no es un actuador roto.
5. R sigue ortogonal; singularidad de parametrización Euler, distinta al Jacobiano del manipulador estudiado antes. Regancho: «¿Cómo conservar la descripción sin perder independencia local?».
6. Introducir cuaterniones, sin confundir falta de unicidad q/−q con bloqueo.

## EP156 · Cuaterniones unitarios: combinar rotaciones
1. Gancho: misma llave, se orienta siguiendo el resultado exacto de EP154. ¿Cuatro números en vez de nueve?
2. q=(w,x,y,z)=(cos(α/2), n sin(α/2)); n unitario, α ángulo de giro. Norma uno, no son cuatro ángulos.
3. v' = q(0,v)q* (parte vectorial); conjugado equivale inversa para q unitario. Girar vector en espacio según ángulo α.
4. qx=(√2/2,√2/2,0,0), qz=(√2/2,0,0,√2/2). qxqz=(.5,.5,−.5,.5), qzqx=(.5,.5,.5,.5). Los signos distintos generan las dos orientaciones de EP154, e_y→−e_x y +e_z.
5. q y −q representan la misma orientación (doble cobertura), rotación no cambia si ambos factores cambian signo. Evita singularidad de Euler para orientación; no elimina singularidades físicas.
6. Cierre: distinguir pose de orientación y elegir representación según tarea. Matrices para cambio de base, Euler para lectura local, cuaterniones para composición.

No hay audio nuevo, máster ni autorización todavía. Fuente primaria: Lynch & Park Modern Robotics cap. 3.2.1 partes 1 y 2 y SciPy Rotation.from_euler/as_euler/from_quat. Ver qa.py.
