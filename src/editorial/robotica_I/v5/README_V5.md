# Robótica matemática I · EP087 y CS032 v5

Revisión pedagógica solicitada el 1 de enero de 2027. Conserva EP085 y EP086 v4 publicados, y los originales EP087 y CS032 v4 sin cambios. El nuevo EP087 añade dos escenas nativas Manim a la versión anterior: ángulos dependientes del tiempo y unidades; derivación temporal de las dos coordenadas y agrupación de los coeficientes. El jacobiano de posición de un brazo plano 2R describe la velocidad lineal instantánea de su punta; no se confunde con la dinámica ni con control de motores. No se afirma fidelidad a una cátedra específica sin verificar material de dicha cátedra. El CS032 pasa de cuatro a cinco láminas: las cuatro aprobadas se conservan, se renumeran y se introduce una nueva lámina con la derivación y matriz. Se preservan los diez hashtags y música synthwave existente archivada; no se genera música.

## Revisión teórica

Lynch & Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press (2017), cap. 5, sec. 5.1, fig. 5.1 y ejemplo 2R. Véase [Velocity Kinematics and Statics](https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/) y [Singularities](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/). La derivación simbólica de p(q(t)) confirma ṗ=J(q)q̇ y det J=L₁L₂ sin(q₂). Pruebas numéricas con 4.000 derivadas temporales direccionales independientes y 2.000 comparaciones del jacobiano, además de cinemática inversa, directa, singularidades y trayectoria. Las pruebas son numéricas, no mediciones físicas.

## Reproducción

Los dos bloques nuevos son `render/derivacion.py` (Manim CE 0.19 a 1080×1920 y 30 fps). Los guiones en `scripts/EP087_guion.json` conservan seis frases v4 y agregan dos frases; orden final 1,7,8,2,3,4,5,6. `scripts/ensamblar_v5.py` usa los segmentos visuales originales aprobados del archivo local `robotica_i_publicacion`, las tomas Orpheus Rioplatense 1795 y el stem musical local preexistente; los recursos audiovisuales se conservan fuera de Git. La ficha se regenera con `scripts/crear_cs032_v5.py` desde las láminas v4. Se requiere aprobación explícita de este nuevo candidato antes de publicar.
