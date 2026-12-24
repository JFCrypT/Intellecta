# EP022 · SCADA: supervisar y adquirir datos

Versión visual v1.0, pendiente de aprobación. Diagramas conceptuales ficticios; no son instrucciones de configuración real.

| Escena | Narración |
|---|---|
| 1 | ¿Cómo supervisar dos instalaciones desde un mismo lugar? Un sistema SCADA permite adquirir datos, visualizar estados y realizar acciones de supervisión sobre procesos distribuidos. |
| 2 | El sensor mide una magnitud física. Un PLC o una unidad terminal remota adquiere esa información y la comunica al sistema supervisor, que la presenta al operador. |
| 3 | En este ejemplo, el PLC mantiene el nivel del tanque mediante control local. SCADA puede recibir mediciones y enviar consignas autorizadas, sin ejecutar necesariamente cada cálculo del lazo. |
| 4 | La interfaz humana muestra valores actuales y tendencias. Una alarma indica una condición que requiere atención conforme a sus reglas; no es automáticamente una avería. |
| 5 | ¿Puede el operador cambiar la consigna? Sí, dentro de permisos y límites del sistema. El controlador local aplica la lógica prevista y el operador verifica el nuevo estado mediante las mediciones. |
| 6 | SCADA es una arquitectura de supervisión y adquisición, no simplemente una pantalla. Su diseño depende de la instalación, los requisitos de comunicación y las funciones de control necesarias. |
