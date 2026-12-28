# AGENTES IA: LLM, ESTADO Y OBJETIVO

## Escena 1: ¿Cuándo una IA es un agente?

Un agente basado en un modelo de lenguaje añade objetivo, estado, acciones y una política. Puede actuar sobre un entorno y recibir resultados. No todos los agentes necesitan un modelo de lenguaje.

## Escena 2: Objetivo y criterio de cierre

Definamos una tarea simulada: calcular la temperatura media y el máximo. El informe debe avisar si el máximo supera veinticinco grados Celsius.

## Escena 3: Estado: qué sabe el sistema

El estado conserva la meta, los datos obtenidos y los pasos completados. Primero registra la lectura, luego la media y el máximo. No significa que el modelo cambie sus pesos.

## Escena 4: Bucle: ejemplo simplificado

Una política elige una acción según el estado. El entorno devuelve una observación. La acción y la observación actualizan el estado. Después comprobamos si terminar o seguir. ReAct intercala razonamiento y acciones cuando corresponde. El diagrama es solo un esquema didáctico.

## Escena 5: La solución debe comprobarse

Las temperaturas simuladas son veintidós, veinticuatro y veintiséis. La media vale veinticuatro grados. El máximo vale veintiséis, supera el umbral. Corresponde un aviso y un resultado verificado.

## Escena 6: Límites de autonomía

El sistema controla permisos, presupuesto y reglas de parada. Ante un error puede revisar el plan. Si no dispone de evidencia suficiente, informa el bloqueo.
