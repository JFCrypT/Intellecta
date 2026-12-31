# Ciclo 02 — Autovalores y autovectores: refactor editorial v3
**Previsualizaciones silenciosas en Manim.** No se altera el enfoque ni los ejemplos del dossier v2.0; cambia su presentación y el orden narrativo. No equivalen a máster final narrado.

## EP054 — Interpretación geométrica
Pregunta conductora: **¿Qué direcciones sobreviven al deformar?**
- Gancho desde el primer cuadro: círculo unitario y guía tenue de su imagen; tres flechas en movimiento mientras la matriz A transforma realmente la cuadrícula y el contorno.
- Regancho: dos flechas conservan sus rectas, la tercera gira. A=[[3,1],[1,3]]; v₁=(1,1)ᵀ, λ₁=4; v₂=(−1,1)ᵀ, λ₂=2; w=(1,0)ᵀ→(3,1)ᵀ. La definición Av=λv, v≠0 se revela después del efecto; no se confunde preservar una recta con dejar fijo un vector.
- Matriz M=diag(−2,0): una flecha invierte su sentido, la otra se anula. |λ| determina el factor de longitud para λ real.
- La recta propia admite todo representante no nulo; A(cv₁)=4cv₁ con c≠0. Se anima la variación de c y se normaliza a v₁/√2.
- Cierre: rotación R de 90°; todas las direcciones reales no nulas cambian de recta, λ=±i.
- Voz futura: explicar y=Ax, todos los ejemplos, normalización y definición conforme a la fuente aprobada.

## EP055 — Cálculo y diagonalización
Pregunta conductora: **¿Dónde aparecen los autovalores?**
- Gancho: marcador recorre polinomio; encuentra λ=2 antes del segundo 2 y λ=4 unos segundos después. det(A−λI)=0 implica singularidad y sistema homogéneo con solución no nula; desarrollar (3−λ)²−1=λ²−6λ+8=(λ−4)(λ−2).
- Dos escenas para resolver (A−4I)v=0 y (A−2I)v=0, rectas y representantes enteros.
- Regancho: elegir la base propia, columnas unitarias ortogonales; P=(1/√2)[[1,−1],[1,1]], D=diag(4,2), D=P⁻¹AP=PᵀAP. El orden de D corresponde a las columnas de P.
- J=[[2,1],[0,2]] transforma realmente eₓ y eᵧ; λ=2 repetido, dim ker(J−2I)=1, no diagonalizable.
- Cierre con los códigos originales: NumPy eigh(A) y allclose(A@V,V@diag(w)); GNU Octave [V,D]=eig(A), norm(A*V−V*D). Mantener código exacto y distinguir orden ascendente NumPy y orden no garantizado Octave.

## EP056 — Rotación de cónicas
Pregunta conductora: **¿Una elipse inclinada puede quedar alineada?**
- Gancho: elipse 3x²+2xy+3y²=8 y punto permanecen fijos mientras los ejes u,v rotan hasta +45°. Es cambio pasivo de coordenadas del punto/curva, no rotación física de la curva.
- Q simétrica, reparto b/2, x=Pz, z=(u,v)ᵀ, D=PᵀQP, P ortogonal det +1. Para b≠0, cot(2θ)=(a−c)/b.
- Sustitución explícita x=(u−v)/√2, y=(u+v)/√2; expresión (3(u−v)²+2(u−v)(u+v)+3(u+v)²)/2, cancelación de uv y 4u²+2v²=8.
- En ejes principales: u²/2+v²/4=1, semiejes √2 y 2. Misma curva en coordenadas nuevas y escalas x/y iguales.
- Regancho hipérbola 2xy=4 → u²−v²=4 en la misma rotación. Q=[[0,1],[1,0]], D=diag(1,−1), dos ramas y asíntotas v=±u.
- Parábola (x+y)²=2(y−x) → v=u²/√2. Q=[[1,1],[1,1]], D=diag(2,0), término lineal no nulo en dirección v. Autovalores solos no descartan degeneraciones; términos lineales también se transforman y puede requerirse traslación.

## CS022 — 5 láminas de referencia
1. Definición, p(λ), autoespacio, escala, complejos conjugados y λ=0.
2. Ejercicio A 2×2, raíces, autovectores y diagonalización.
3. Forma cuadrática y rotación con P, θ y elipse; términos lineales y traslación.
4. Tres curvas y ejemplos; cautela sobre degeneración.
5. Comparación gráfica de las mismas tres curvas en sistemas x,y y u,v.

**Identidad visual:** paleta navy/cian/ámbar, movimiento significativo desde el inicio, resultado antes de 7 s, comparación y fórmulas progresivas, títulos/subtítulos legibles. Las fichas conservan cinco láminas separadas, sin audio, gráficos analíticos. Se mantiene la revisión de voz, sonido, sincronización y música existente synthwave para máster posterior; nada se publicó.
