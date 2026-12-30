# Manim — estándar audiovisual de Intellecta

**Vigente desde 29/12/2026 23:00 AR.** El propietario eligió “cambiamos a manim. a partir de ahora todos con manim” después de comparar dos versiones privadas del EP076. Aplica a todos los videos nuevos desde EP076 inclusive. No cambia las fichas PNG silenciosas ni el orden diario de publicación.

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

## Refactor selectivo de videos históricos: propuesta, no autorización de retiro
De los 44 videos publicados al 29/12 se identificaron 12 con alto valor visual incremental. Orden propuesto:
1. EP036 Convolución
2. EP039 Transformada de Fourier y FFT
3. EP035 Problema de los tres cuerpos
4. EP071 Atención en Transformers
5. EP041 Tensores
6. EP060 Bit vs qubit
7. EP062 Circuito de Bell
8. EP040 Euler vs RK4
9. EP014 Navier–Stokes
10. EP057 Linealización mediante Taylor
11. EP001 Péndulo invertido y PID
12. EP030 Métodos de Ziegler–Nichols

Criterio: fenómeno explicable por movimiento; interés demostrado en el catálogo cuando hay métricas disponibles; no es pronóstico de viralidad. La selección definitiva y momento del reemplazo requieren decisión del propietario. Un reemplazo nativo por borrar y subir pierde métricas históricas y cambia posición cronológica del post; explicar ese efecto antes de retirar. No editar, retirar ni restaurar otras piezas ni fichas. Respaldo privado verificable del master original, nueva versión visual, aprobación, QA teórica y audiovisual, preservación del audio original salvo instrucción, misma identidad y descripción/hashtags. Preparar ambos destinos, realizar la sustitución espejo autorizada, verificar público y portada, guardar maestro corregido en Drive preservando original en archivo privado y actualizar recibos y métricas. No duplicar ni abrir un desbalance voluntario entre redes. Mantener planificación prioritaria sin intercalar refactor histórico salvo autorización.
