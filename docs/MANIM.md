# Manim — estándar audiovisual de Intellecta


**Mandato 30/12 01:58 AR:** entregar los fotogramas de los 18 ciclos pendientes juntos, incluidos Robótica ya entregado y los 18 CS. Cotejar antes de presentar contenido, cálculos, expresiones y gráficos animados con bibliografía y documentación técnica oficial fiable; conservar la información ya verificada y registrar cualquier corrección. Solo tras finalizar revisión visual y teórica del paquete completo, presentarlo y pedir aprobación conjunta. Tras aprobación repetir QA posterior prevista. No enviar nuevas tandas parciales, no sintetizar voz ni producir/publicar máster antes de aprobación. No tocar material publicado. Mantener calendario por potencial visual y desplazar si es necesario, sin agrupar publicaciones.

**Vigente desde 29/12/2026 23:00 AR; actualizado 23:33 AR.** El propietario eligió Manim después de la comparación privada EP076. Aplica a TODOS los videos nuevos desde el próximo (EP085 según nuevo orden), no por numeración. Fichas PNG silenciosas y cadencia diaria se conservan.

## Aprobación visual previa (30/12/2026 01:41 AR)
José requiere nueva aprobación de **todos los fotogramas de las 72 piezas pendientes, incluidas las fichas**. Entregar por ciclo y por versión fotogramas clave extraídos de una previsualización real Manim: portada inicial, escenas y estados/transiciones explicativos, numerados e identificados. Incluir cada lámina de la ficha, aunque no se modifique. Una previsualización puede ser muda, no es máster. Preservar los contenidos aprobados anteriormente como referencia. No montar máster final, sintetizar voz ni publicar hasta aprobación explícita del ciclo/versión; después auditar teoría y QA final, y volver a pedir aprobación si hay cambio material. La prueba A/B EP076 no implica aprobación de todo el ciclo.

## Producción
1. Usar los contenidos y guiones aprobados. Preparar animación nativa Manim (objetos vectoriales, curvas, transformaciones, flujos, simulación verificable) con una secuencia explicativa, no movimiento decorativo. Los marcos tipográficos de identidad y recursos de marca pueden componerse con PNG propios; el gráfico central debe utilizar Manim realmente.
2. Mantener fórmulas, unidades, subtítulos, identidad y navegación visual; ninguna modificación material de la teoría o contenido se incorpora sin revisión y aprobación correspondiente. Revisar las escenas dinámicas especialmente inicio, transiciones, datos, ejes y resultados, no únicamente fotogramas finales. Sin pérdida de información.
3. Sintetizar y QA de voz Orpheus Rioplatense 1795 masculino según pipeline vigente. Montar audio/animación a partir de las duraciones reales de cada toma; mantener la música synthwave instrumental existente, autorizada, con rotación y atribución. La prueba muda no reemplaza un master.
4. Render de publicación vertical 1080×1920, normalmente 30 FPS, H.264/AAC, duración adaptada al contenido. Portada inicial 00:00 legible, explícitamente cargar ambas redes; conservan vigencia todos los controles de QA teórico posterior, ASR, correspondencia subtítulos/voz y piezas espejo. Revisión de cada estado de transición y legibilidad en teléfono. Registrar motor y versión, fuente de escena, dependencias, pruebas, manifest de archivos y hash del MP4.
5. Si no hay un render de Manim correcto, corregir entorno o desplazar la ventana: no publicar con motor anterior ni sacrificar calidad. No introducir un nuevo servicio pago.

## Entorno probado

Manim Community 0.19.0, renderer Cairo, Python 3.12, Pillow 11.2.1 (Pillow 13 mostró incompatibilidad con ImageMobject), Pango/Cairo y FFmpeg. Dependencias Python específicas en [requirements-manim.txt](../requirements-manim.txt). En Linux se necesitan headers Cairo/Pango y pkg-config; si no están instalados, descargar y extraer paquetes de desarrollo y dependencias desde repositorios oficiales en un directorio privado autorizado, configurar PKG_CONFIG_PATH y PKG_CONFIG_SYSROOT_DIR, usar GCC y un entorno de paquetes Python local. No requiere cambios globales ni acceso de administrador. Antes de afirmar ejecución, verificar import y render real; [documentación oficial](https://docs.manim.community/).

## Prueba comparativa privada EP076
A y B: 82,25 s, 720×1280, 24 fps, 1974 cuadros, 13/13 textos del guion, seis estados, sin audio. A reproduce 6/6 fotogramas finales aprobados píxel por píxel. B renderizada realmente con Manim 0.19.0, 114 animaciones, flujo de decisiones, actualización de estado, lazo y recta de temperaturas con umbral. Los seis PNG originales cotejados por SHA-256 y cálculo independiente: (22+24+26)/3=24 °C, máximo 26 °C > 25 °C. Los dos MP4 se decodificaron sin error y se entregaron privadamente. No son máster, no están publicados.
- A SHA-256: dbba23b1fe47aa5f4786df91828bd8c76a3a21a160eeb6a04dd456d95a96279b
- B SHA-256: f019bd0e62383b127bf03ac8ad9fa0dfeaecce56aa38eda91c88d807399b2f11

## Videos publicados: refactor histórico descartado
José decidió el 29/12 a las 23:28 AR no reemplazar los videos publicados. Los 44 videos y 18 fichas ya cerrados, sus archivos Drive, orden, portadas y métricas permanecen intactos. La selección tentativa de 12 videos no se ejecuta. Se aplica Manim únicamente a todo video nuevo desde el próximo, cualquiera sea su ID. El orden de los 18 ciclos restantes fue reordenado por potencial visual a las 23:33 AR; consultar [calendario](CALENDARIO_PUBLICACION.md).
