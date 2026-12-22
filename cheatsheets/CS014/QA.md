# CS014 — Funciones de activación (versión 1, candidato privado)

4 PNG 1080×1350, gráficos trazados a partir de las funciones matemáticas (no generativos). No publicar hasta aprobación visual explícita.

## Revisión
- Sigmoide logística: σ(x)=1/(1+exp(-x)); σ′=σ(1−σ), rango (0;1). Tanh: f′=1−tanh²(x), rango (−1;1). Saturación explicada.
- ReLU y Leaky ReLU (α=0,1): funciones y derivadas por tramos; no derivables en cero. Se dibujan dos círculos abiertos en f′ en x=0; implementaciones autodiff pueden escoger una convención/subgradiente.
- SiLU= xσ(x); derivada σ+xσ(1−σ). GELU exacta=xΦ(x), derivada Φ+xφ; Φ es CDF normal estándar, φ es densidad normal estándar. No se confunden GELU exacta con aproximación tanh. Los usos son ejemplos, no reglas técnicas exclusivas.
- Softmax sobre n≥2 logits finitos, `p_i=exp(z_i)/Σ_j exp(z_j)`; Jacobiano `∂p_i/∂z_j=p_i(δ_ij−p_j)`, normalización y clases excluyentes. Ejemplo [2,1,0] con 66,5241%, 24,4728%, 9,0031%; presentación redondeada 66,5%, 24,5%, 9,0%. No confundir con salidas multietiqueta ni probabilidades calibradas.

## Verificación ejecutada
`python render.py`: se calculó cada curva a 401 muestras entre x=−4 y x=4. Derivadas verificadas con diferencias centrales (h=10⁻⁵, seis puntos −4,−2,−0,3,0,3,2,4 alejados del punto no derivable). Error máximo: logística 6,55e−12; tanh 2,23e−11; ReLU 1,57e−11; Leaky ReLU 1,57e−11; SiLU 6,83e−12; GELU 2,16e−11; Jacobiano softmax 3,13e−12. Suma de las probabilidades verificada a precisión de máquina. Las curvas sólidas representan f(x) y las discontinuas f′(x); barras softmax calculadas, no aproximadas manualmente.
Revisión visual en tamaño real de los cuatro PNG: títulos, rótulos, fórmulas, barras, ejes y leyendas. Se aumentó el tamaño de las marcas de ejes, se evitó solapamiento de etiquetas y se utilizaron rangos numéricos explícitos y coma decimal en español. PNG decodifican vía PIL.

## Referencias primarias consultadas
- PyTorch [Activation Functions](https://docs.pytorch.org/cppdocs/api/nn/activation.html) y [nn API](https://docs.pytorch.org/docs/stable/nn.html) para definiciones y usos.
- PyTorch [Sigmoid](https://docs.pytorch.org/docs/stable/generated/torch.nn.Sigmoid.html), [ReLU](https://docs.pytorch.org/docs/stable/generated/torch.nn.ReLU), [LeakyReLU](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.activation.LeakyReLU.html), [SiLU](https://docs.pytorch.org/docs/stable/generated/torch.nn.SiLU.html), [GELU](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.activation.GELU.html), [Softmax](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.activation.Softmax.html).
- D. Hendrycks y K. Gimpel, [Gaussian Error Linear Units (GELUs)](https://arxiv.org/abs/1606.08415).
