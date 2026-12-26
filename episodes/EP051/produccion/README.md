# EP051 · Método de elementos finitos — producción v1.0
Aprobación visual: `docs/APROBACION_VISUAL_FEM_20261225_v1.json`; seis fotogramas reproducidos con SHA-256 idéntico y cotejados píxel a píxel con el PDF aprobado. [Control teórico](../../../docs/QA_TEORICA_FEM_20261225.md).
## Reproducción
Desde raíz, preparar Inter Regular/Bold, Python, NumPy, Pillow, Matplotlib, FFmpeg. Para voz usar Orpheus Rioplatense 1795 male (GGUF Q4_K_M y SNAC con los hashes de `src/voz/orpheus.py`), Whisper small/medium CPU; SNAC 1.2.1 requiere PyTorch con torch.jit.script (se detectó incompatibilidad con 2.16.0, se fijó 2.5.1+cpu). No sustituir el motor. Los medios y pesos permanecen fuera de Git.
```bash
export INTELLECTA_FONT_DIR="$(realpath /usr/share/fonts/truetype/artifacts/inter)"
python scripts/preproduccion_fem.py build/FEM_v1.0
mkdir -p build/EP051/frames
cp build/FEM_v1.0/EP051_v1.0_*.png build/EP051/frames/
python episodes/EP051/produccion/qa_poisson.py
python episodes/EP051/produccion/animar_v3.py
python episodes/EP051/produccion/runtime_fuentes/sintetizar.py --threads 7
python episodes/EP051/produccion/runtime_fuentes/montar.py
python episodes/EP051/produccion/runtime_fuentes/qa_final.py
```
`musica_original.py` genera música synthwave original Circuito Reticular (semilla 5101) con osciladores, acordes, bajo, percusión y arpegios; sin muestras externas ni recreación de obras conocidas. Se debe aprobar aún el fragmento en el montaje final. Verificar ASR de cada cue, tiempos, archivo final, percepción y publicación nativa espejo. No confundir esta preparación con un video cerrado.
