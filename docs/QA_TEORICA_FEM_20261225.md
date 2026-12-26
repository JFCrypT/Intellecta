# QA teórica e independiente del ciclo FEM v1.0 — 25/12/2026

**Resultado teórico: PASS.** Alcance: EP051 (6 fotogramas), EP052 (6), EP053 (7), CS021 (4). Se revisó el contenido versionado de `scripts/preproduccion_fem.py` (blob 65f02efa3694dc564c02459a3df19b72b39e65c4) y el manifiesto `docs/APROBACION_VISUAL_FEM_20261225_v1.json` (blob 919f5795af73ca8e5241a5f7fc6cbf75b8a6ee54). Comparación bibliográfica directa, derivaciones y comprobación independiente en aritmética exacta (enteros escalados) y numérica contra el registro NumPy anterior. No modifica los fotogramas, el estado de aprobación visual ni el orden de publicación.

## EP051 — fundamentos

- Poisson unidimensional: −u″=f, u(0)=u(1)=0. Multiplicar por v, integrar por partes: −∫u″v=∫u′v′−[u′v]₀¹. En este ejemplo u,v∈H¹₀(0,1), luego se anula el término de contorno. Se exige la ecuación variacional para toda función de prueba del espacio correspondiente. No se presupone derivada clásica continua en las interfaces: se requieren derivadas débiles primeras cuadrado-integrables.
- Elemento P1 de longitud h>0: ξ=(x−x₁)/h, N₁=1−ξ, N₂=ξ; N′₁=−1/h y N′₂=1/h. Así Kᵉ=(1/h)[[1,−1],[−1,1]]; Fᵉ=(fh/2)[1,1]ᵀ si f constante. Las dos matrices locales ensambladas aportan al nodo común. Al imponer Dirichlet: Kff Uf=Ff−Kfc Uc.
- Caso f=8: u=4x(1−x) satisface exactamente dominio y condiciones. Se verificaron ecuaciones nodales en mallas uniformes de 2,4,8,16,32 elementos. Las bases y valores nodales se refieren a P1 de Lagrange, no a todos los elementos posibles.
- Bibliografía cotejada: [DOLFINx/FEniCSx — Poisson, ecuaciones (2)–(5)](https://jsdokken.com/dolfinx-tutorial/stable/chapter1/fundamentals.html); [Universidad de Carolina del Sur, Burkardt, FEM1D_HEAT_STEADY](https://people.math.sc.edu/Burkardt/m_src/fem1d_heat_steady/fem1d_heat_steady.html).

## EP052 — barra axial

- Hipótesis: barra axial, material elástico lineal, deformaciones pequeñas, E constante y sección constante en cada elemento, sin carga distribuida. N=σA, ε=u′ y σ=Eε. Así Kᵉ=(EA/L)[[1,−1],[−1,1]].
- Conversión SI: E=200×10⁹ Pa, A₁=10⁻⁴ m², A₂=5×10⁻⁵ m², L₁=L₂=0,5 m; k₁=40 MN/m, k₂=20 MN/m. K global en MN/m = [[40,−40,0],[−40,60,−20],[0,−20,20]]. Con U₀=0, submatriz [[60,−20],[−20,20]] en MN/m y vector [0,0,001] MN.
- Comprobación independiente sin solver matricial: ambos tramos transmiten F=1000 N; δᵢ=F/kᵢ, U₁=25 µm, U₂=75 µm; σᵢ=F/Aᵢ=10 y 20 MPa, R₀=−1000 N. Coincide con el registro NumPy hasta redondeo. Equilibrio, signo, unidades y continuidad de desplazamiento correctos. El modelo no predice una concentración de tensiones local en el escalón.
- Bibliografía: [MIT OCW, Bathe, Lecture 3: Displacement-Based FEM](https://ocw.mit.edu/courses/res-2-002-finite-element-procedures-for-solids-and-structures-spring-2010/resources/lecture-3/), [MIT 2.092/2.093, Lecture 3, p. 2](https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/d44c7a907a0577610667821c3f6f98fb_MIT2_092F09_lec03.pdf#page=2), [Jönköping University, Model Problem 1D, ecuaciones de equilibrio, constitutiva y geométrica](https://fea.ju.se/modelProblem1D/).

## EP053 — conducción térmica y Python

- Balance estacionario −d(kT′)/dx=q. Para k uniforme: −kT″=q. Sección constante, sin pérdida lateral; matriz y carga están normalizadas **por unidad de área** (o dividir ambas por A). Kᵉ=(k/h)[[1,−1],[−1,1]], Fᵉ=(qh/2)[1,1]ᵀ. Mantener esta precisión en la narración y la descripción del CS; no es cambio material del fotograma existente, que ya plantea la sección constante y EP053 explicita normalización.
- Para L=1 m, k=10 W/(m·K), q=800 W/m³ y extremos a 20 °C, resolver T″=−80, T=20+40x(1−x), x medido en m. Tmáx=30 °C. Para malla uniforme P1, en el nodo i con xᵢ=i/n, Tᵢ=(20n²+40i(n−i))/n². Se verifica exactamente la ecuación discreta interna: (k/h)(2Tᵢ−Tᵢ₋₁−Tᵢ₊₁)=qh. En cada intervalo [a,b] la diferencia exacta frente a la interpolación lineal vale 40(x−a)(b−x), positiva hacia el interior; máximo en su punto medio, 10h² °C con h numérico en metros. Por tanto al dividir h por dos el error cae por cuatro **en este ejemplo**; no es una garantía universal.
- Código visible en EP053/03 y /04: `np.ix_(I,I)` selecciona productos de índices, el bucle suma por elemento, los nodos libres y fijos se separan y se calcula rhs=Ff−Kfc Tc antes de `np.linalg.solve(Kff,rhs)`. Kff es cuadrada y definida positiva tras Dirichlet. Para n=4: [20,27,5,30,27,5,20] °C. La implementación NumPy ya se ejecutó en la primera validación; esta segunda comprobación realiza una derivación y una verificación independiente, no afirma una nueva ejecución Python.
- Extensión a 2D para k escalar: −∇·(k∇T)=q. Malla triangular ilustrativa, no se presenta como simulación.
- Bibliografía: [MIT OCW, 2.092/2.093 Lecture 11, pp. 1–3: transferencia de calor](https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/af12e474276813bbcd3a2a832c24d53e_MIT2_092F09_lec11.pdf), [Burkardt, FEM1D_HEAT_STEADY](https://people.math.sc.edu/Burkardt/m_src/fem1d_heat_steady/fem1d_heat_steady.html), [NumPy: ix_](https://numpy.org/doc/stable/reference/generated/numpy.ix_.html), [NumPy: linalg.solve](https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html).

## CS021

Los cuatro paneles concuerdan con las derivaciones anteriores. La matriz y fuente térmicas se entienden por unidad de área (sección constante); precisar esto en la descripción al publicar. No presentar FEM como un método que siempre produce una solución exacta, ni prometer el orden de convergencia en casos arbitrarios.

## Resultados independientes

{
  "checks": 202,
  "maxNodalError_C": 4.973799150320701e-14,
  "maxErrorDiff_C": 1.0658141036401503e-14,
  "structural": {
    "k": [
      40000000,
      20000000
    ],
    "u": [
      0,
      0.000025,
      0.00007500000000000001
    ],
    "sigma": [
      10000000,
      20000000
    ],
    "reaction": -1000
  },
  "thermal": [
    {
      "n": 2,
      "e": 2.5
    },
    {
      "n": 4,
      "e": 0.625
    },
    {
      "n": 8,
      "e": 0.15625
    },
    {
      "n": 16,
      "e": 0.0390625
    },
    {
      "n": 32,
      "e": 0.009765625
    }
  ],
  "visual_frames": 23,
  "status": "PASS"
}

**Conclusión:** no se detectaron errores teóricos o prácticos materiales. Los 23 fotogramas/láminas v1.0 permanecen sin cambios. En ese corte estaba pendiente la aprobación visual, posteriormente otorgada a las 14:20 AR; consultar [ESTADO.md](ESTADO.md) para el estado del montaje, QA audiovisual, publicación y archivo privado.