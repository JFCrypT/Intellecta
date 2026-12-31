# MD09 · Aritmética modular · refactor v3

Tres preliminares nativos Manim CE 0.19 540×960 a 24 fps, sin audio; cinco láminas estáticas CS045 1080×1350. No publicados.

- EP124: estructuras algebraicas, anillo y cuerpo, grupo de unidades y generador 2 en Z11.
- EP125: congruencias, inversos y ecuaciones; ejemplos centrales exactos de clase 7 p25, p38, p47, pp58–61.
- EP126: CRT exacto clase 7 pp66–68, cuatro módulos (5,2,7,3), solución 62 mod 210, verificación y caso no coprimo; se conserva ejemplo de dos módulos original checkpoint.

Fuente exacta original checkpoint SHA256 705dcc678600a88f8b3d881aec4adb088bd58047b1f3518cb7017cb05cc98314. Clase 7 SHA256 784f05562e373dcbd956d576192124a13aa7bf7d2847f1646c67d3a9d423b1fe. No incluye los PDF originales. No se declara que un anillo general sin divisores de cero sea de división, ni garantías de seguridad criptográfica por esa propiedad; el resultado específico de Z_n se formula correctamente.

QA: 216.224 ternas de axiomas de anillo; 22.139 ecuaciones lineales; 14.161 casos CRT de dos módulos; prueba explícita de cada término de CRT exacto. Bibliografía MIT Goemans, MIT Mathematics for Computer Science cap.8 y MIT 6.1200J lec.9. Más detalles y hashes individuales en qa/QA_MD09.json. Pruebas en dominios finitos, no garantía universal empírica. La narración, música autorizada, mezcla y QC audiovisual final quedan pendientes a la siguiente etapa.

Reproducción: ejecutar Manim CE 0.19 con -r 540,960 --fps 24 sobre md09_v3.py y las escenas EP124, EP125, EP126, una a una. Copiar MP4 de Manim a videos/. Ejecutar python cs045.py, python qa_md09.py (requiere ZIP/pdfs originales en sus rutas), y python contacts.py.
