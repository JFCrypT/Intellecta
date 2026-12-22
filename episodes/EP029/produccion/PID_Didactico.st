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
    MuestraOK, LimAlta, LimBaja, DeltaNeg, DeltaPos, PuedeIntegrar : BOOL;
END_VAR
MuestraOK := Ts > 0.0;
IF MuestraOK THEN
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
    LimAlta := Bruta > 100.0;
    LimBaja := Bruta < 0.0;
    DeltaNeg := DeltaI < 0.0;
    DeltaPos := DeltaI > 0.0;
    PuedeIntegrar := (NOT LimAlta AND NOT LimBaja) OR
                      (LimAlta AND DeltaNeg) OR
                      (LimBaja AND DeltaPos);
    IF PuedeIntegrar THEN
        I := ICandidato;
    END_IF;
    U := LIMIT(0.0, P + I + D, 100.0); // pedido limitado
    PVAnterior := PV;
ELSE
    PuedeIntegrar := FALSE;
    U := 0.0;
END_IF;
END_FUNCTION_BLOCK
