# Cómo un filtro estima lo que no puede medir bien

**Gancho visual:** Un robot navega con un sensor ruidoso.

## Narración propuesta

¿Y si tus sensores te mienten un poquito cada vez? Un robot necesita saber dónde está, pero su medición salta de un lado a otro. El filtro de Kalman primero predice su estado con un modelo. Después corrige la predicción con la nueva medición, considerando la incertidumbre de ambas. Si el sensor es muy ruidoso, confía más en el modelo. Si la predicción es incierta, pesa más la medición. Así estima posición y velocidad sin conocerlas perfectamente.

## Animación

Simular movimiento, mediciones ruidosas, estimación y bandas de incertidumbre; no confundir estimación con certeza.

## Estado

Borrador editorial; requiere revisión científica, storyboard, voz, mezcla, render y QA. No es un video final.
