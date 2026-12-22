# Narrador masculino rioplatense: requisito y control de calidad

## Configuración vigente · 22/12/2026

Mantener **Orpheus Rioplatense 1795, GGUF Q4_K_M, preset `male`**, por decisión del propietario. Es una voz sintética de catálogo; no enviar grabaciones de referencia, clonar voces ni imitar a alguien identificable. El preset condiciona al modelo pero no demuestra por sí solo el timbre ni el acento. La ruta es [inferencia remota directa](VOZ_ORPHEUS.md), sin cuenta de TTS ni nueva suscripción. En caso de fallo, conservar checkpoint, reintentar de forma acotada o cambiar de entorno cloud autorizado, no de modelo.

## Control de cada episodio

1. Cerrar guion científico y normalizar para TTS: expandir siglas ambiguas, números, unidades y notación según se van a pronunciar. Mantener el significado y registrar el texto esperado.
2. Sintetizar por tomas. Conservar guion, hashes, preset, semilla, versión del motor y de los pesos y metadatos de cada toma seleccionada. Medir la duración de la voz resultante antes de ajustar escenas y subtítulos.
3. Transcribir las tomas y, por separado, el audio real del archivo final; contrastar contenido, unidades, terminología, omisiones y duplicaciones. Registrar WER y normalización. Una diferencia de segmentación no equivale a un cambio de contenido, pero debe quedar explicada. No usar solo ASR para inferir género percibido, acento, naturalidad ni calidad de mezcla.
4. Revisar las tomas y la mezcla de forma perceptiva sobre audio real. Registrar explícitamente si hubo escucha humana o evaluación automatizada. Contrastar descriptores auditivos, clases acústicas y controles con ejemplos pertinentes; medir también pitch, clipping, niveles y sincronización. Un clasificador, una clase de referencia o un proxy acústico aislado no acreditan origen del hablante ni calidad profesional. Si hay discrepancias, aislar voz/fondo, comparar candidatos y corregir o regenerar con el mismo motor.
5. Aprobar únicamente la versión comprobada con evidencia científica, técnica, perceptiva y de licencias; quien lleva la producción decide el QA rutinario. Si los controles son inconclusos o fallan, no publicar: registrar el límite, corregir y repetir el QA. No pedir aprobación del propietario por cada toma ni declarar escucha humana donde no la hubo.

## Evidencia de EP001

En el [QA final](../episodes/EP001/produccion/QA_FINAL_EP001.md) se aprobó el corte de 66 s con evaluación perceptiva **automatizada**, no humana. CommonAccent reconstruido favoreció la clase rioplatense en 4/4 grupos con ambas activaciones probadas; acertó 5/6 controles GELU. Las medianas de F0 por frase fueron 106,2–130,1 Hz. MiDashengLM detectó narrador masculino y música electrónica en 6/6 ventanas de la mezcla inicial, pero produjo errores puntuales; no se usó como prueba aislada. El AAC final registró WER **1,80 %**, con 12/12 escenas exactas al normalizar sin espacios. No extrapolar esos resultados a otros episodios o regeneraciones.

La [revisión de derechos](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md) halló compatible el uso comercial para narración original con los términos públicos revisados. La compatibilidad está sujeta a la licencia y la política de uso aplicables, los términos efectivos de acceso y derechos de terceros. Los análisis acústicos no resuelven derechos de voz, personalidad o privacidad. Atribuir modelo y corpus, identificar la síntesis en créditos y etiquetar IA donde corresponda. No redistribuir pesos ni grabaciones del corpus. Si aparece un fragmento reconocible, una semejanza problemática o un término incompatible, suspender publicación hasta resolverlo.

## Historial no operativo

En v0.3 se sintetizaron ocho frases con `male` en CPU remota (53 palabras normalizadas coincidieron con el ASR) y se generó un MP4 de 25,23 s, sin aprobar entonces acento ni naturalidad. Se preserva ese [registro del piloto](https://github.com/JFCrypT/Intellecta/blob/4bda446e6d9752a6e313835dffec71f17cfbd535/docs/VOZ_MASCULINA.md) y sus diagnósticos históricos; no describen el corte de 66 s ni autorizan voces sustitutas.
