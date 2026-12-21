# Intellecta — MVP v0.1 / EP001

Sistema autónomo de producción científica y tecnológica para Instagram y TikTok.
Fecha: 2026-12-21. Estado: cuarentena, no publicar.

## Resultado
Animación procedimental original del péndulo invertido, 1080×1920, 30 fps, 34 s, H.264/AAC, 1020 cuadros. Sonido ambiente sintetizado, sin voz; textos incrustados y SRT con tiempos editoriales provisionales. No constituye el video final exigido por el prompt maestro. No se crearon cuentas ni se contrató ningún servicio. Renderizado en el entorno remoto de ChatGPT, no en hardware del propietario. El entorno es efímero, no un runtime recurrente validado.

## Reproducción (en cómputo remoto autorizado)
Python y FFmpeg con libx264/AAC, fuentes Inter Regular y Bold (configurar INTELLECTA_FONT_DIR para su ruta). Instalar requirements.txt en el entorno remoto. Ejecutar `python src/render.py --preview` para imágenes y `python src/render.py` para MP4, audio, SRT y simulación. Las salidas nuevas se escriben en `build/EP001/`, fuera del versionado. El episodio original permanece intacto en `episodes/EP001/`. Se puede elegir otro destino con `--output-dir`. El script no descarga recursos ni realiza publicación. La licencia de la tipografía Inter es SIL OFL; no se distribuyen sus archivos. No se utilizó música ni material gráfico de terceros.

## Modelo y validación
Carro de masa M=1 kg, masa puntual m=0,2 kg, varilla ideal sin masa de longitud l=0,65 m, gravedad 9,81 m/s². θ desde la vertical superior, positivo hacia la derecha. Estado [x, dx/dt, θ, dθ/dt]. Modelo ideal sin fricción, saturación ni ruido. Fuerza horizontal u. Ecuaciones: (M+m) x'' + ml cos(θ) θ'' − ml sin(θ) θ'^2 = u; l θ'' + cos(θ) x'' = g sin(θ). Control LQR calculado a partir de la linealización y aplicado al modelo no lineal mediante u=−Kz. No se afirma estabilidad global ni validación experimental. Las dos pruebas parten de idéntico estado inicial; reinicio explícito en pantalla. La escala temporal de reproducción cambia para facilitar la explicación. Ver `episodes/EP001/qa/simulacion_qa.json` y `episodes/EP001/simulation/simulacion.csv`. Los cinco asserts se ejecutaron con éxito. Referencias conceptuales para revisión: MIT Underactuated Robotics, capítulo Acrobot (https://underactuated.mit.edu/acrobot.html), y University of Michigan CTMS, Inverted Pendulum: System Modeling (https://ctms.engin.umich.edu/CTMS/index.php?example=InvertedPendulum&section=SystemModeling). No se verificó tendencia editorial: selección impuesta por sección 12 del prompt.

## Narración y limitaciones
El entorno no contiene Piper ni ONNX Runtime; la conexión al repositorio Hugging Face falló por resolución DNS. El sintetizador eSpeak presente no lista una voz es-AR. No se usa acento sustituto. Daniela de Piper no se aprueba mientras sus derechos comerciales no estén confirmados de manera inequívoca. Azure/ElevenLabs requieren verificar derechos, acceso y límites de gasto antes de activarlos. Descript conectado (consulta de espacio exitosa), pero no se ha acreditado voz de catálogo es-AR, licencia y costo cero para este trabajo. No se realizó síntesis vocal allí. No se ha efectuado escucha ni evaluación de acento. El subtitulado es de guion, no sincronizado a una voz real. La revisión visual por fotogramas no reemplaza la aprobación comparativa del umbral POC ni prueba en interfaces móviles reales. No se evaluó runtime persistente, costos recurrentes, cuotas ni almacenamiento externo. No se mide costo de energía del proveedor.

## Plan
A: revisar POC y documento rector, realizado. B: simulación/render/montaje preliminar realizados; TTS, sincronización y QA audiovisual final bloqueados. C: implementar persistencia, cola, adaptador de publicación simulado, dashboard protegido y pruebas de recuperación; pendiente. D: producir catálogo de diez videos y validar umbral visual, pendiente. E: marca, correo y cuentas al final, pendiente. F: integrar publicación y métricas reales con autorización; pendiente. G: lanzar con al menos siete días en cola y realimentación; pendiente. No se declara autónomo el sistema hasta validar todos los pasos.

## Control de calidad
`episodes/EP001/estado.json` documenta el bloqueo y hash del archivo. No se debe cambiar publish_allowed a true hasta aprobar narración argentina, licencia, subtítulos sincronizados, comparación visual con el POC y control editorial. La salida preliminar no es publicable aunque pase el control de formato y simulación.

## Organización del repositorio

- `docs/`: documento rector y registro de cambios.
- `src/`: código fuente del motor audiovisual.
- `episodes/EP001/`: evidencia del primer piloto, con metadatos, simulación, subtítulos, QA, storyboard y medios separados.
- `references/`: POC audiovisual original aportado por el propietario.
- `tests/`: verificaciones reproducibles.
- `build/`: salidas de nuevas ejecuciones, no versionadas.

Los MP4 y WAV se incluyen en el ZIP, pero se excluyen de Git. Los metadatos, subtítulos, CSV, storyboard y resultados QA sí se versionan. El repositorio no contiene secretos. Para verificar el paquete completo en un entorno remoto con FFprobe disponible, ejecutar `python -m unittest discover -s tests -v`. La prueba del archivo audiovisual se omite si los medios no están presentes (por ejemplo, en un clon de Git sin almacenamiento multimedia). Las pruebas no aprueban el contenido para publicación.
