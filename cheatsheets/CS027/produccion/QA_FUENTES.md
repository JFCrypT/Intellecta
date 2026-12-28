# CS027 revisión posterior a aprobación visual v1.1
- Lámina 1: Sennrich et al. (ACL 2016) [BPE §3.2](https://arxiv.org/pdf/1508.07909), Jurafsky/Martin [SLP cap.7 §§7.1,7.6](https://web.stanford.edu/~jurafsky/slp3/7.pdf): IDs de token, embedding y probabilidad condicional; ejemplo didáctico y vocabularios separados.
- Lámina 2: Jurafsky/Martin §7.6, logits y decodificación; softmax [2,1,0] produce [0,665;0,245;0,090]; argmax asociado al token y muestreo distinguidos.
- Lámina 3: Vaswani et al., [Attention §3.2.1–3.2.3](https://arxiv.org/pdf/1706.03762#page=4); Q/K/V, score y máscara antes de softmax, combinación ponderada. Pesos calculados [0,670;0,330] de q=[1,0], K=I₂.
- Lámina 4: Jacob et al. [§2.1 eq.1](https://arxiv.org/pdf/1712.05877#page=3); Frantar et al. GPTQ [tabla 6 p.8](https://arxiv.org/pdf/2210.17323#page=8), cotejada 28/12/2026. Nominal 7B: 14/7/3,5GB; cuantización simétrica ilustrativa, 0,23→q=2→0,2. Tabla de documento original: OPT-175B, A100 80GB, 5→1 GPU, 230/71 ms/token, batch=1, secuencia=128; 3,24×, configuraciones distintas y explícitas. No replicación GPU.
 
4/4 PNG RGB exactas aprobadas; comprobación por qa_post.py. Sin música.
