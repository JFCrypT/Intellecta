# EP022 · SCADA: supervisar y adquirir datos

Versión visual revisada para nueva aprobación. Diagramas conceptuales ficticios; no son instrucciones de configuración real.

| Escena | Narración |
|---|---|
| 1 | ¿Cómo supervisar dos instalaciones desde un mismo lugar? Un sistema SCADA permite adquirir datos, visualizar estados y realizar acciones de supervisión sobre procesos distribuidos. |
| 2 | El sensor mide una magnitud física. Un PLC o una unidad terminal remota adquiere esa información y la comunica al sistema supervisor, que la presenta al operador. |
| 3 | En este ejemplo, el PLC mantiene el nivel del tanque. El error del lazo es referencia menos nivel medido. SCADA recibe mediciones y puede enviar consignas autorizadas sin reemplazar ese cálculo local. |
| 4 | La HMI muestra valores y tendencias. Si la consigna es sesenta por ciento y el nivel sesenta y cuatro, el error es menos cuatro puntos porcentuales. La alarma depende de sus propias reglas. |
| 5 | ¿Puede el operador cambiar la consigna? Sí, dentro de permisos y límites del sistema. El controlador local aplica la lógica prevista y el operador verifica el nuevo estado mediante las mediciones. |
| 6 | SCADA es una arquitectura de supervisión y adquisición, no simplemente una pantalla. Su diseño depende de la instalación, los requisitos de comunicación y las funciones de control necesarias. |
