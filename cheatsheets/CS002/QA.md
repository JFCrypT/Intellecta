# CS002 v3.1 — Amplificadores operacionales

Siete láminas RGB de 1080 × 1350, candidato para revisión visual; no aprobado ni publicado. El segundo cotejo prevalece.

## Revisión de cátedra
Se cotejaron las diapositivas de amplificadores operacionales de Teoría de Circuitos 2026 (material docente de consulta privada), especialmente pp. 3–9 (ideal, alimentación, tierra virtual, SR, subida, saturación), 11–19 (inversor/no inversor, dos sumadores de tres entradas, diferencial, buffer, instrumentación), 21–27 (integrador y diferenciador ideales y realizaciones con limitación de ganancia), 35–38 (comparadores y PWM). Se redibujaron símbolos, componentes y conexiones originales propios; no se reprodujo material docente ni identificadores personales.

- Inversor y no inversor: R1 y R2 según la cátedra; ganancias y Zin.
- Sumadores: tres entradas, ponderación conductiva y ejemplos de suma y promedio.
- Diferencial: parejas R1/R2 ajustadas; buffer derivado del no inversor.
- Integrador y derivador: transferencia y condiciones iniciales. Prácticos con R2 paralelo al capacitor, R1 serie con el capacitor, respectivamente. Se indica frecuencia de transición y región de integración/derivación. En la hipótesis ideal no se necesita resistencia de compensación; las realizaciones prácticas la muestran.
- Comparadores inversor/no inversor con referencia y saturaciones; igualdad indeterminada.
- Amplificador de instrumentación de tres operacionales con resistencias diferenciales iguales; parámetros reales SR y tiempo de subida, relación BW aproximada para polo dominante. La proximidad a los rieles depende del dispositivo y su carga.
- No se aplica cortocircuito virtual a comparadores abiertos. El límite de salida no se fija genéricamente a 90 %.
- Aplicaciones avanzadas (multiplicador de capacidades, simulador de inductancias, log/antilog y osciladores) quedan fuera de este resumen y se pueden desarrollar separadamente. No se presenta como resumen exhaustivo de toda la unidad.

## QA
160 contrastes nodales contra fórmulas, con ganancia abierta finita Aol=10^10; máximo error relativo 1,00005e-8. Incluyen ambas sumas, diferencial, buffer, instrumentación, integrador/derivador ideal y práctico a tres frecuencias y tres resistencias/relaciones. Cuatro pruebas de signo de comparadores. 7/7 PNG decodificados, dimensiones y SHA256 en MANIFEST.json. Inspección visual de composición, rótulos y conexiones; se corrigieron cruces/colisiones y glifos no representables. Modelos analíticos, no mediciones ni simulación SPICE de un AOP específico. Fuente de respaldo técnico: material de cátedra citado arriba; texto y diagramas originales.

## Segundo cotejo (v3)
Las páginas 23 y 26 de las diapositivas de amplificadores operacionales indican los esquemas prácticos R1–C de entrada/R2 de realimentación y R1 de entrada/R2 en paralelo con C. Se dibujó también R3=R1||R2 como compensación, no garantía de anulación de offset. Se transcriben los criterios de diseño R1C<T/10 y R2C≥T/10 con T período; las condiciones asintóticas f≪fc y f≫fc son explícitas y no se confunden con una frontera exacta. Eliminada la topología extra de realimentación capacitiva del derivador práctico. Corrección de wording: impedancia de salida ideal nula. Reejecutados 160 contrastes nodales y 4 signos de comparador. Siete PNG verificados.

## Auditoría teórica final v3.1
Se precisó el promedio del sumador no inversor cuando Rf=0 y R1=R2=R3. En el derivador práctico se conserva R3=R1||R2 como criterio esquemático del material; para compensar corrientes de polarización iguales en continua, con C abierto, la resistencia vista desde la entrada inversora es R2 (R3≈R2). Para el integrador práctico es R1||R2. No se confunde compensación de polarización con tensión de offset intrínseca. SR≥2πfVp se aplica a una senoide. El control añade seis resultados de KCL en continua, además de los 160 contrastes nodales y las cuatro pruebas de signo. Siete láminas, sin aprobación ni publicación.
