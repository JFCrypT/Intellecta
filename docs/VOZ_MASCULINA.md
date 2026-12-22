# Identidad sonora: narrador masculino rioplatense

La identidad sonora objetivo se fija por decisión expresa del propietario: **voz sintética masculina rioplatense, es-AR**, natural y profesional. No se clona ninguna voz ni se utilizan grabaciones personales. La narración femenina de v0.2 permanece como evidencia histórica, no como candidata a publicación.

## Motor seleccionado · 22/12/2026

El modelo Orpheus Rioplatense 1795 (GGUF) usa ahora el identificador por defecto `male`; `female` solo conserva la capacidad de reproducir la prueba histórica. Esta etiqueta condiciona el modelo; no acredita por sí sola género percibido ni acento. Se requiere comprobar cada toma y la consistencia entre episodios. Se mantiene este motor por decisión del propietario, en síntesis remota directa y sin cambiar de proveedor. Las pruebas de otras voces son históricas, no alternativas autorizadas. La [revisión de derechos de EP001](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md) separa las licencias públicas, los términos de acceso no verificados y el QA auditivo todavía pendiente. La narración nueva requiere créditos, divulgación de síntesis cuando aplique y ningún clip del corpus o peso redistribuido.

Prueba de voz en cómputo remoto autorizado (no ejecutar en la notebook):

```bash
python -m src.voz.orpheus --pesos build/voz/modelos/model.gguf \
    --snac build/voz/modelos/snac --salida build/voz/muestra-masculina \
    --voz male
```

El reconocimiento automático verifica inteligibilidad aproximada; no valida género, acento ni naturalidad. No se habilita publicación hasta aprobar la identidad auditiva, las licencias, el rigor y los demás filtros críticos.

## Producción del episodio en remoto

Usar las dependencias y descarga verificadas del piloto (ver VOZ_ORPHEUS.md), más un snapshot local de `Systran/faster-whisper-small`. La revisión del snapshot se conserva en la evidencia del episodio. Con los recursos listos y `INTELLECTA_FONT_DIR` apuntando a los archivos de tipografía en el entorno remoto:

```bash
bash scripts/producir_ep001.sh build/voz/modelos build/EP001/v0.3
```

El script ejecuta síntesis por frase, reconocimiento de transcripción, hasta tres variantes adicionales por frase cuando se detecta un error textual, selección de la toma con menor distancia y montaje audiovisual. El script no decide la publicación. Si quedan discrepancias o no están aprobados los demás filtros, conservar el resultado en cuarentena.

## Resultado de la prueba v0.3

Se sintetizaron efectivamente las ocho frases del primer episodio con `male`, en CPU remota. Tras detectar discrepancias mediante reconocimiento de voz, se eligieron las semillas [44, 42, 42, 42, 42, 42, 44, 43]. Las 53 palabras normalizadas coincidieron con el guion en el ASR. No se verificó acento ni prosodia por escucha humana; los acentos ortográficos y la puntuación se excluyen del cálculo.

El primer audio de muestra contenía una toma que posteriormente se sustituyó al detectar una discrepancia textual. El MP4 final utiliza las tomas seleccionadas, no la muestra preliminar.

Se generó nuevo MP4 de 25,23 s y 757 cuadros, 1080 × 1920, 30 FPS, H.264/AAC. La decodificación completa se ejecutó sin errores. El storyboard se extrajo del nuevo render y se revisó por fotogramas. Se conserva la animación física original; no se declara superado el POC ni aprobada la evaluación móvil. La evidencia y los metadatos están en `episodes/EP001/versiones/v0.3/`.

Costos adicionales comprometidos: USD 0. No demuestra un costo recurrente cero ni disponibilidad continua. La licencia comercial y la evaluación auditiva permanecen pendientes.

## v0.9 — bloqueo y ruta de verificación

Se confirmó nuevamente curl error 6 (no resuelve huggingface.co) en el entorno actual; no hay pesos en caché. Se mantiene Orpheus masculino con hashes verificados en la prueba histórica. GitHub Actions ya completó la prueba audiovisual histórica, pero debe comprobarse con EP011 v0.9. Se exportarán narración y mezcla para evaluación. Candidato alternativo Chatterbox es-AR (https://huggingface.co/franclarke/chatterbox-es-ar), declarado Apache-2.0, no probado; no se aprueba sin voz masculina de catálogo sin referencia/clonación, revisión de dataset y licencia, y prueba de acento. No se ha contratado ningún servicio.
