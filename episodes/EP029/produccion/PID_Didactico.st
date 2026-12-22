(* Ejemplo de simulación. No compilado ni cableado a un PLC.
   Llamar una vez por muestra, con Ts fijo e igual al período de la tarea.
   PV y SP: °C; U: puntos %; ganancias coherentes con esas unidades. *)
FUNCTION_BLOCK PID_Didactico
VAR_INPUT
    SP, PV, Ts : REAL;
END_VAR
VAR_OUTPUT
    U : REAL;
END_VAR
VAR CONSTANT
    Kp : REAL := 3.0;
    Ki : REAL := 0.25;
    Kd : REAL := 1.0;
END_VAR
VAR
    E, P, I, D, DeltaI, ICandidato, Bruta, PVAnterior : REAL;
    Inicializado : BOOL := FALSE;
END_VAR
IF Ts > 0.0 THEN
    IF NOT Inicializado THEN
        PVAnterior := PV;
        I := 0.0;
        Inicializado := TRUE;
    END_IF;
    E := SP - PV;
    P := Kp * E;
    D := Kd * (PVAnterior - PV) / Ts;
    DeltaI := Ki * E * Ts;
    ICandidato := I + DeltaI;
    Bruta := P + ICandidato + D;
    IF ((Bruta >= 0.0) AND (Bruta <= 100.0)) OR
       ((Bruta > 100.0) AND (DeltaI < 0.0)) OR
       ((Bruta < 0.0) AND (DeltaI > 0.0)) THEN
        I := ICandidato;
    END_IF;
    U := LIMIT(0.0, P + I + D, 100.0); // pedido limitado
    PVAnterior := PV;
ELSE
    U := 0.0;
END_IF;
END_FUNCTION_BLOCK
