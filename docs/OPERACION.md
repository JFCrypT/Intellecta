# Operación y validación remotas

## Prueba automatizada en GitHub Actions

El workflow `validacion.yml` se dispara manualmente y no por cada push. El run usa un runner estándar Linux de GitHub, no el equipo del propietario. Antes de iniciarlo:

1. Revisar la disponibilidad de uso incluido para Actions en la cuenta propietaria.
2. Confirmar que no existe método de pago habilitado para excedentes, o configurar un límite efectivo de USD 0 de gasto adicional con detención del uso al agotarlo. Un timeout no sustituye el límite de gasto. No iniciar si no se puede acreditar esta protección.
3. Confirmar que el repositorio continúa siendo privado, y que Actions está habilitado.
4. Configurar una variable de repositorio `INTELLECTA_PRESUPUESTO_CERO` con valor `confirmado` únicamente después de los pasos anteriores.

En la terminal del administrador, desde la raíz del repositorio:

```bash
gh variable set INTELLECTA_PRESUPUESTO_CERO --body confirmado
gh workflow run validacion.yml --ref main
gh run list --workflow validacion.yml --limit 5
```

Usar el identificador de la ejecución que devuelve la lista:

```bash
gh run watch ID_EJECUCION --exit-status
gh run download ID_EJECUCION -n evidencia-validacion -D evidencia-validacion
```

La ejecución instala dependencias de validación, corre pruebas y genera el resumen de la simulación, limitado a un único trabajo concurrente. Se guardan evidencias durante un día. No se descargan pesos neurales ni se publica contenido en esa prueba. En Git los medios están excluidos, por lo que la prueba del MP4 archivado se omite cuando no está presente. Una ejecución exitosa solo valida ese flujo.

Fuentes oficiales sobre uso y condiciones:
- https://docs.github.com/en/billing/reference/product-usage-included
- https://docs.github.com/en/billing/concepts/product-billing/github-actions
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners

## Prueba de producción y voz

Ver VOZ_MASCULINA.md y VOZ_ORPHEUS.md (esta última archiva la toma femenina histórica). Ejecutar solamente en entornos remotos autorizados. No convertir aún GitHub Actions en el runtime recurrente. No introducir una dependencia del equipo del propietario.

## Dashboard de supervisión (prototipo)

En el entorno remoto:

```bash
python -m pip install -r requirements-operacion.txt
python -m src.operacion.piloto
export INTELLECTA_DASHBOARD_CLAVE="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
export INTELLECTA_DB=build/operacion/piloto.sqlite3
python -m uvicorn src.operacion.dashboard:desde_entorno --factory --host 127.0.0.1 --port 8000
```

Acceso mediante túnel privado o mecanismo de previsualización autorizado del entorno remoto; usuario `intellecta`, contraseña definida como secreto. No mostrar ni copiar el secreto al repositorio. Para un despliegue persistente, configurar autenticación y TLS, almacenamiento durable, copias de seguridad y vigilancia.

El tablero muestra casos reales en cuarentena, trabajos y recibos **simulados**, intentos, eventos y pausa global. Pausar bloquea nuevas reservas y la acción ficticia; permite completar la conciliación de recibos ya persistidos. La base no se guarda en Git. El proceso no contiene adaptadores que puedan publicar en redes sociales.

## Validación audiovisual end-to-end en GitHub Actions (v0.4)

El workflow `validacion-audiovisual.yml` es una **prueba de integración del software**, limitada al caso EP001. Solo ejecutarlo después de que la validación corta haya terminado correctamente, con presupuesto cero efectivo verificado. Se usa un runner estándar Linux, un trabajo a la vez y timeout de 30 minutos. No hay cron, publicación social, entrenamiento, almacenamiento de modelos en Git ni cache de pesos por defecto. GitHub Actions no sustituye un servidor de producción genérico; respetar sus condiciones de uso.

Después de integrar v0.4 en la rama predeterminada, desde la terminal del administrador:

```bash
gh workflow run validacion-audiovisual.yml --ref main -f confirmar=true
gh run list --workflow validacion-audiovisual.yml --limit 5
```

Usar el ID real del run:

```bash
gh run watch ID_EJECUCION --exit-status
gh run download ID_EJECUCION -n evidencia-audiovisual -D evidencia-audiovisual
```

El workflow instala Python 3.12, FFmpeg, Inter y dependencias CPU; descarga pesos públicos y confirma sus hashes SHA-256 (incluido ASR fijado por revisión), sintetiza voz masculina, selecciona frases mediante ASR con reintentos limitados, renderiza y valida formato, texto, sincronización, duración, decodificación y hash. Los modelos no se publican como artefactos. El MP4 de prueba y la evidencia se conservan por un día en el repositorio privado. Si el control ASR no coincide, el job falla y el resultado queda en cuarentena.

No se acredita calidad perceptiva, licencia comercial ni umbral visual mediante esta prueba. La variable de GitHub es solo una confirmación operacional: no impone por sí misma un límite de facturación.

### Ejecución equivalente en otro entorno remoto autorizado

Con Python 3.12, FFmpeg, curl y fuentes Inter instalados:

```bash
bash scripts/preparar_dependencias_remotas.sh
export INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"
bash scripts/descargar_modelos_voz.sh
bash scripts/validar_audiovisual.sh
```

Estos comandos no deben ejecutarse en la notebook del propietario. Usar un nuevo directorio de resultados para cada prueba; el script no sobrescribe evidencia existente.

Condiciones de Actions:
https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#actions

### Videos a pedido

El dashboard v0.5 registra prompts libres en una cola SQLite persistente. No requiere reiniciar ni borrar la base de versiones anteriores: las tablas nuevas se crean al iniciar el panel. Ver PEDIDOS_PRIORITARIOS.md para reglas de prioridad y límites. El botón guarda el pedido real, pero no hay un worker temático general conectado aún; no interpreta el prompt como una orden de publicar.

Validación visual opcional en un entorno remoto de pruebas con Playwright y un Chromium compatible ya disponibles:

```bash
python -m scripts.verificar_dashboard --chromium /ruta/remota/chromium
```

Usa una base temporal y datos ficticios. No instala el navegador ni realiza ninguna publicación.

## Segundo caso de prueba (v0.6)

En GitHub Actions, con protección efectiva de gasto confirmada y únicamente para validar el software:

```bash
gh workflow run validacion-audiovisual.yml --ref main -f confirmar=true -f tema=rc_carga
gh run list --workflow validacion-audiovisual.yml --limit 5
```

El workflow sigue siendo manual y no publica nada. El caso anterior permanece disponible con tema=pendulo_invertido. El caso RC utiliza el catálogo común. Si el ASR informa ediciones, falla la validación aun cuando exista un MP4 de cuarentena; no se reemplaza por otro contenido. El cómputo remoto se realiza en GitHub exclusivamente con fines de validación del software.

## Revisiones v0.7
Casos de validación de software `pendulo_pid` y `circuitos_rc_rl_rlc` disponibles en `validacion-audiovisual.yml`. Despachar uno por vez con `-f confirmar=true -f tema=...` solo tras comprobar cuota y límite de gasto. La generación real de voz y ASR aún no se han ejecutado para estos guiones. Los MP4 de vista previa no son publicables.

## v0.8 — validación de revisiones y Laplace

Tras actualizar el repositorio y verificar cuota y protección de gasto, ejecutar de a un caso (no producción recurrente):

```bash
gh workflow run validacion-audiovisual.yml --ref main -f confirmar=true -f tema=pendulo_pid
# Esperar conclusión y revisar evidencia antes de ejecutar el siguiente.
gh workflow run validacion-audiovisual.yml --ref main -f confirmar=true -f tema=circuitos_rc_rl_rlc
# Esperar conclusión y revisar evidencia.
gh workflow run validacion-audiovisual.yml --ref main -f confirmar=true -f tema=transformada_laplace
```

La síntesis usa Orpheus male; los resultados no se consideran aprobados por completar el workflow. Revisar ASR, audio final, acento, licencia y umbral visual. No ejecutar modelos en el equipo del propietario. Si falla la descarga de pesos, registrar error y mantener cuarentena.

## v0.9 — prioridad voz

Tras aplicar el ZIP sobre v0.8, verificar presupuesto efectivo y cuota disponible. Ejecutar una única validación de software end-to-end para EP011: `gh workflow run validacion-audiovisual.yml --ref main -f confirmar=true -f tema=transformada_laplace`. Consultar `gh run list --workflow validacion-audiovisual.yml --limit 3`, observar `gh run watch ID --exit-status` y descargar con `gh run download ID -n evidencia-audiovisual -D build/evidencia-v09`. Los artefactos se conservan un día; revisar narracion.wav, mezcla.wav, seleccion.json, validacion.json y MP4 si existen. Si falla, consultar `gh run view ID --log-failed`; no lanzar en bucle. El workflow valida software, no es servicio de producción. No requiere inferencia local ni nuevas suscripciones.

## v0.10
El caso transformada_laplace apunta al nuevo guion de ocho escenas. La validación audiovisual existente todavía utiliza el motor musical histórico, no una pista synthwave aprobada. No considerar su salida lista para publicación. No lanzar nuevas pruebas de render solo para evaluar música hasta incorporar y revisar una pista autorizada.


## Un episodio activo por vez

1. Retomar en cada ciclo el mismo episodio y versión activa. Verificar fuentes, modelo, visuales, narración, subtítulos, audio y derechos con evidencia.
2. Si falla un control o falta evidencia, mantener el episodio en revisión o cuarentena, corregir, reprocesar y volver a validar. No abrir ni integrar trabajo de otro episodio. Las tareas comunes de voz, derechos, plataforma e infraestructura pueden continuar para destrabar el activo.
3. Una vez aprobado, tramitar de inmediato su publicación en Instagram y TikTok con integraciones verificadas. Guardar por separado los recibos confirmados o el impedimento de cada destino. No declarar publicado lo pendiente; reintentar solo el destino fallido y no duplicar el que confirmó.
4. Después de aprobar y dejar registrada la gestión de ambos destinos, pasar al siguiente episodio elegible. Un pedido manual conserva prioridad FIFO, pero no interrumpe al activo. El lote ZIP de cinco aprobados es independiente de este paso.

Registrar las decisiones posteriores del propietario en `AGENTS.md`, el Prompt Maestro y los documentos pertinentes de GitHub, con fecha, instrucción que sustituyen e historial conservado.

## Publicación por episodio

Cuando el agente aprueba un final y acredita los derechos, publicarlo automáticamente en Instagram y TikTok en cuanto el acceso de cada destino esté autorizado y verificado. No usar el total de 29 o el armado de un ZIP como condición. Usar integraciones oficiales y respetar sus límites. Si una plataforma no está operativa, dejarla pendiente sin reenviar la otra. Registrar por `episodio + plataforma` la versión aprobada, el identificador remoto, el estado, la fecha y los reintentos. Ante una respuesta incierta, consultar la plataforma antes de reintentar. Solo reintentar un fallo confirmado; no repetir un destino exitoso. No solicitar aprobación individual para episodios que superaron todos los controles.

Antes de publicar próximos episodios, verificar descripción, hashtags, legibilidad y atribuciones según la [estrategia de crecimiento orgánico](ESTRATEGIA_CRECIMIENTO.md). Conservar exacto el texto autorizado de la pieza inaugural. Revisar después la analítica disponible por plataforma a 24 h, 72 h y 7 días para comparar formatos, ganchos y horarios; mantener los experimentos fuera de la ruta crítica de publicación.

## Entregas de lotes y sincronización local

- Entregar por vía privada un ZIP en cuanto se aprueben cinco nuevos episodios finales. Completar el catálogo inicial con un lote de cuatro. El resumen semanal de producción, publicaciones y métricas no adjunta otro ZIP con los mismos episodios.
- El ZIP solo lleva medios, recursos audiovisuales y evidencia del lote bajo `episodes/EPxxx/final/`. No incluye código, borradores, modelos ni archivos de entregas anteriores.
- Antes de enviar, verificar integridad, ausencia de rutas inseguras, contenido esperado y SHA-256. Registrar IDs de episodios y de entrega, hashes y constancia de envío para evitar duplicados. No forzar la inclusión de archivos de `final/` con `git add -f`; el contenido versionado llega por GitHub.
- Al entregar, identificar el nombre exacto del ZIP real. El propietario puede actualizar su copia y abrir ese ZIP desde la raíz del proyecto, sin sobrescribir archivos locales. Después de descargarlo, reemplazar el valor de `ZIP_DESCARGADO` por la ruta absoluta real del archivo: usar `$HOME/Descargas`, `$HOME/Downloads` u otra carpeta solo si ahí se guardó. Si `git pull` no puede avanzar limpiamente, detenerse y no forzar un merge ni descomprimir.

```bash
ZIP_DESCARGADO="/ruta/real/al/archivo-que-descargaste.zip"
test -f "$ZIP_DESCARGADO" &&
  cd "$HOME/Documents/Proyectos/Intellecta" &&
  git pull --ff-only origin main &&
  unzip -n "$ZIP_DESCARGADO" -d .
```

La descarga y descompresión son para revisión y resguardo; la producción sigue online.


### v0.11 — preparación, no lanzamiento

- Estructura única `episodes/EPxxx/`, sin carpeta paralela de audiovisuales. Medios ignorados por extensión; `final/` se reserva para entregas aprobadas.
- Catálogo inicial obligatorio: 29 episodios completos. Música synthwave variada con mínimo diez pistas distintas aprobadas. Voz masculina rioplatense indispensable.
- Los 29 guiones están presentes como material editorial; tres tienen renderer vigente. No se generó ninguna nueva narración ni MP4 final. Pesos inaccesibles en esta sesión; derechos de voz y pistas, escucha y QA pendientes. No desplegar ni publicar.
