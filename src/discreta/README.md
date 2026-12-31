# Matemática Discreta — preproducción Manim

Módulos originales de Intellecta para EP100–153 y CS037–054. Cada ciclo se define en `cycles/mdNN.py`; `src/` contiene componentes reutilizables y pruebas reproducibles, y `render.py`/`pack.py` generan previsualizaciones y dossier. Ejecutar desde `src/discreta/` con Manim Community 0.19.0, Pillow, ReportLab, NetworkX, NumPy y FFmpeg instalados. Los resultados en `output/`, `logs/`, `media/`, `checkpoint/`, `cache/` son locales y no se versionan (se excluyen también documentos de clase privados). En la preproducción no hay voz ni música ni publicación. Solo una versión visual expresamente aprobada y con QA teórico/visual/audiovisual final pasa a publicación.

Ejemplo: `python src/verify_md01.py`; `MD_MODULE=md01 python -m manim --disable_caching --media_dir output/MD01/media render.py EP100 EP101 EP102`; guardar stdout en `logs/MD01_render.log`; `python pack.py MD01`. Los QA y manifiestos no incluyen enlaces privados.
