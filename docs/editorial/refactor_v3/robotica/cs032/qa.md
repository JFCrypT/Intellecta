# CS032 v3.0 — control final del contenido y de las figuras

**Resultado: PASS en el material estático.** Cuatro PNG RGB originales, 1080×1350 px; sin audio. No publicados.

## Fidelidad
- CS032 v1.0 placas 01–03 y v1.1 placa 04 cotejadas visualmente: se conservan todas las fórmulas, ejemplos, condiciones y advertencias. Se añadieron diagramas vectoriales a escala en las cuatro placas y verificación numérica explícita de cierre. Se conserva la identidad visual y el logotipo original.
- Placa 01: eslabones de 0,20 y 0,15 m, ángulos 0° y 90°, posición (0,20; 0,15) m. Proyecciones y referencia relativa de la segunda articulación.
- Placa 02: anillo de alcance ideal 0,05–0,35 m y dos ramas correctas de IK. Los extremos de ambos brazos coinciden. Fórmula atan2 y condición |c₂|≤1.
- Placa 03: flechas desde la punta proporcionales a J₁ q̇₁, J₂ q̇₂ y su suma; el brazo extendido tiene rango 1 y solo admite velocidades verticales instantáneas (en la orientación dibujada). J en el ejemplo=[[-0,15;-0,15],[0,20;0]], v=(-0,045;0,020) m/s.
- Placa 04: solución IK de 100 muestras con rama continua en el segmento original A=(0,16;0,10), B=(0,22;0,08) m; el gráfico usa posiciones y configuraciones de ambos extremos exactas.

## Comprobaciones independientes
- FK→IK→FK: las dos soluciones son (0°,90°) y (73,739795°,−90°).
- El mínimo radio continuo en el segmento corresponde a A (0,1886796 m), el máximo a B (0,2340940 m): el cuadrado de la distancia es creciente a lo largo del segmento porque A·(B−A)>0. Todo dentro del anillo.
- Rama positiva: error máximo de cierre 6,94×10⁻¹⁷ m; rama negativa: 7,85×10⁻¹⁷ m. Mínimo |det J|=0,02681599 m² en las dos ramas; sin singularidades. Máxima variación angular entre muestras consecutivas: 0,00395 y 0,00497 rad respectivamente. El error menor que 10⁻¹⁵ m es exclusivamente numérico/geometría modelada, no indica precisión mecánica.
- Inspección visual del contacto: se revisaron los cuatro títulos, fórmulas, pies, etiquetas y relaciones de las figuras. Sin cuadrados de sustitución ni recortes. Ecuaciones mediante MathText, textos mediante DejaVu Sans.

## Bibliografía de referencia oficial
Lynch, K. M. y Park, F. C. (2017), *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press.
- Cap. 6: https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/
- Cap. 5: https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/
- Sec. 5.3: https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/
- Verificación reproducible: render.py y qa.json.
