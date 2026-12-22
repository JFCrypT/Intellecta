(* Ejemplo didáctico IEC 61131-3, no compilado en un PLC real.
   Instanciar una vez y llamar en tarea periódica de Ts segundos.
   PV/SP en grados Celsius; salida en porcentaje de potencia.
   No sustituye protecciones independientes de sobretemperatura. *)
FUNCTION_BLOCK PID_Didactico
VAR_INPUT
    SP, PV, Kp, Ki, Kd, Ts : REAL;
END_VAR
VAR_OUTPUT
    U : REAL;
END_VAR
VAR
    E, P, I, D, ICandidato, UBruta, PVAnterior : REAL;
    Inicializado : BOOL := FALSE;
END_VAR
IF Ts > 0.0 THEN
    E := SP - PV;
    P := Kp * E;
    IF NOT Inicializado THEN
        PVAnterior := PV;
        Inicializado := TRUE;
    END_IF;
    D := -Kd * (PV - PVAnterior) / Ts;
    ICandidato := I + Ki * E * Ts;
    UBruta := P + ICandidato + D;
    (* Integración condicional: evitar acumulación en saturación. *)
    IF ((UBruta >= 0.0) AND (UBruta <= 100.0)) OR
       ((UBruta > 100.0) AND (E < 0.0)) OR
       ((UBruta < 0.0) AND (E > 0.0)) THEN
        I := ICandidato;
    END_IF;
    U := LIMIT(0.0, P + I + D, 100.0);
    PVAnterior := PV;
ELSE
    U := 0.0;
END_IF;
END_FUNCTION_BLOCK
