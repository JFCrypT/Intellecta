# EP027 · Modbus y OPC UA: comunicar datos industriales

Versión visual v1.0, pendiente de aprobación. Diagramas conceptuales ficticios; no son instrucciones de configuración real.

| Escena | Narración |
|---|---|
| 1 | ¿Cómo intercambian información un controlador y una aplicación? Modbus y OPC UA ofrecen mecanismos de comunicación industrial, pero organizan los datos y servicios de maneras diferentes. |
| 2 | Modbus usa solicitudes y respuestas. En un ejemplo didáctico, un cliente consulta un registro y el servidor devuelve su valor, cuyo significado debe conocer la aplicación. |
| 3 | El valor del registro no explica por sí mismo qué significa. Si el mapa ficticio define una escala de cero coma uno por ciento, seiscientos cuarenta representa sesenta y cuatro por ciento. |
| 4 | OPC UA permite modelar información mediante nodos, relaciones y servicios. Una variable de nivel puede tener tipos y propiedades; un cliente puede explorar la estructura según lo implementado. |
| 5 | Modbus clásico no proporciona autenticación ni cifrado por sí mismo; existe un perfil Modbus Security. OPC UA ofrece mecanismos de seguridad, pero la protección depende de configuración, perfiles y controles del sistema. |
| 6 | No hay un ganador universal. Se elige según los equipos, el significado de los datos y las necesidades de comunicación y seguridad; luego se prueba la interoperabilidad. |
