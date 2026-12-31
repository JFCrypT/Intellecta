# QA editorial y audiovisual — EP086

- Fuentes: seis placas de revisión de EP086 en `../source/review_robotica/EP086/` y código original `../source/robotica.py`; contraste teórico con Lynch y Park, *Modern Robotics*, Cambridge University Press, 2017, §6, material oficial de autores: https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/.
- La fórmula de la ley de cosenos corresponde al ángulo articular relativo q₂, no al ángulo interno suplementario. La fórmula atan2 usa la rama correspondiente, no una tangente de un solo argumento; admite ambos cuadrantes y signos.
- 4.000 comprobaciones independientes del extremo con matrices homogéneas 3×3 para 2.000 destinos aleatorios; 100 comprobaciones adicionales en los dos límites radiales, 8 rechazos de puntos no alcanzables y 2 signos inválidos. Error máximo de extremo: 1,63×10⁻¹⁶ m. Ver `qa_numeric.json`.
- Modelo estrictamente plano. La simulación de ambas ramas aplica FK a cada estado q computado; la trayectoria mostrada es geométrica, no evidencia de lazo de control físico.
- Paleta, composición vertical, alto contraste, primera placa efectiva como portada, gancho/pregunta conductora, regancho de alcanzabilidad y respuesta final.
- Revisados 16 fotogramas representativos a partir de MP4 realizado por Manim; las seis escenas muestran el contenido previsto. Se corrigió una superposición detectada en el primer render y la tipografía de la placa de código. El primer render no debe usarse.
- Decodificación íntegra con FFmpeg y ffprobe sin error; resolución 540×960, 24 cuadros por segundo, 1.218 cuadros, 50,75 s. Sin pista de voz ni música. La producción audiovisual final requerirá su QA independiente tras incorporar voz y música autorizada.
