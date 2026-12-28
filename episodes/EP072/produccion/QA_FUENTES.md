# EP072 v1.1: revisión posterior a aprobación de José (28/12/2026)
**PASS teórico y numérico.** Se preservan los seis fotogramas aprobados. Fuentes consultadas de nuevo, 28/12/2026.

| Escena | Cotejo directo | Resultado |
|---|---|---|
|1|Frantar et al. [GPTQ](https://arxiv.org/pdf/2210.17323), ICLR 2023 §1, memoria de parámetros; Jurafsky y Martin [SLP cap.7](https://web.stanford.edu/~jurafsky/slp3/7.pdf) §7.8, KV cache.|PASS: pesos nominales Nb/8 bytes, activaciones, escalas y cache aparte.|
|2|GPTQ §1 y §5, formatos 16/4/3 bits; cálculo independiente.|PASS: N=7×10⁹, memoria nominal decimal 14, 7, 3,5 GB; no presupuesto real de VRAM.|
|3|Jacob et al. [Quantization and Training](https://arxiv.org/pdf/1712.05877#page=3), CVPR 2018 §2.1 eq. (1) r=S(q−Z); aquí Z=0, escala ilustrativa.|PASS: entero simétrico restringido a −7…7, 15 niveles; no afirma todo el rango INT4. Cálculo independiente [2,−6,7,−7].|
|4|Jacob §2.1 y aritmética de redondeo a rejilla; código visual exacto ejecutado.|PASS: errores [.03,.04,0,.12]; cota s/2 en 14001 puntos no saturados, último satura.|
|5|Frantar et al. GPTQ §5 Practical Speedups **tabla 6 p.8**: OPT-175B, A100–80GB, 230 y 71 ms/token; 5 GPU FP16 vs 1 GPU GPTQ 3 bits; batch 1 secuencia 128.|PASS: cociente 230/71=3.2394366; dato publicado, configuraciones diferentes, no INT4 ni benchmark propio.|
|6|Frantar §5 tareas zero-shot y limitaciones; Jurafsky/Martin §7.8 memoria de KV cache.|PASS: comparar mismo modelo/datos/condiciones, calidad y latencia; no prometer velocidad.|
 
Pruebas reproducibles qa_post.py. QA audiovisual pendiente. No se genera audio en esta etapa.
