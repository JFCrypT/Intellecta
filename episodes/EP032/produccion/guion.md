# EP032 · El mismo tanque en Ladder y ST

Guion canónico [SRT](guion.srt): 13 escenas de 6 segundos, 78 s nominales. Comparación de programación; no repite la introducción a PLC ni incorpora PID. No narrar, montar ni publicar sin pasar la aprobación visual y los controles del proyecto.

Se reutilizan el equipo, los sensores, la válvula, el rango y las trayectorias ilustrativas del [tanque de EP021](../../EP021/produccion/guion.md). Los umbrales y las escenas de cambio de nivel proceden del [modelo original](../../../src/produccion/temas/plc.py); no es una simulación de caudal real. `NivelBajo` se activa debajo del mínimo (sensor inferior descubierto); `NivelAlto` desde el máximo inclusive (sensor superior cubierto). Entre ambos, los dos bits son cero. Son condiciones lógicas, no una especificación del cableado del sensor. Un contacto lógico NC niega su bit, no describe un contacto físico.

Ladder:
1. NC de `NivelAlto` en serie con dos ramas paralelas, NO de `NivelBajo` y NO de `Llenando` anterior, y bobina normal interna `Llenando`. El máximo tiene prioridad.
2. NO de `Llenando` recién actualizado y bobina de salida `Valvula` (DO0). La fase de escritura aplica la orden al final del ciclo de este ejemplo, no en el instante del cambio físico.

ST, dos asignaciones en el mismo orden:
```iecst
Llenando := NOT NivelAlto AND (NivelBajo OR Llenando);
Valvula := Llenando;
```

Se ejecuta un programa u otro, no los dos. Ambos apartan el bit de memoria de la salida física y reproducen la ecuación de EP021 con idéntico estado inicial. El par imposible bajo=alto=1 ordena cierre por prioridad del máximo; eso no es diagnóstico de falla ni sustituye protecciones de nivel independientes. Dibujos y ST son didácticos, sin prueba de compilación ni conexión de hardware.

Revisión: escenas 1–2, proceso y bits; 3–7, Ladder (arranque, mantenimiento, corte y salida); 8–10, ST (primera asignación, operadores, salida); 11–13, equivalencia, memoria y límites. [IEC 61131-3:2025](https://webstore.iec.ch/en/publication/68533) como referencia de lenguajes; no se atribuyen a todo PLC las E/S, el tiempo de scan ni el cableado de este ejemplo.
