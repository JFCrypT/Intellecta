# Infraestructura online: decisión técnica v0.6

## Decisión vigente

Por indicación del administrador (21/12/2026), no incorporar nuevas suscripciones. Continuar con ChatGPT y GitHub existentes. Modal queda pospuesto, sin cuenta, despliegue, compromiso económico ni dependencia de código. No se utilizará el hardware del propietario.

## Funciones y límites

| Componente | Función actual | Pendiente |
|---|---|---|
| ChatGPT/Codex | Investigación, guion, desarrollo, render remoto por trabajo y revisión | Probar continuidad entre ejecuciones, recuperación y tareas acotadas |
| GitHub | Versionado de código y evidencia técnica | Acceso autorizado y automatización de mantenimiento |
| GitHub Actions | Validaciones reproducibles del software | Comparar nuevos casos, revisar cuotas y artefactos |
| SQLite/FastAPI | Cola, pedidos prioritarios y dashboard prototipo | Runtime protegido y persistente |
| Almacenamiento audiovisual | Entregas de medios por separado y evidencia versionada | Durabilidad y recuperación online verificadas |
| Publicación y métricas | Adaptadores simulados | Integraciones oficiales, en la última etapa |

GitHub Actions no es un servidor de producción de contenidos. Sus condiciones limitan el uso de runners alojados al ciclo de vida del software y restringen usos propios de aplicaciones serverless y distribución de contenido. Consultar [términos oficiales](https://docs.github.com/es/site-policy/github-terms/github-terms-for-additional-products-and-features#actions) y [facturación](https://docs.github.com/en/billing/concepts/product-billing/github-actions). Mantener las ejecuciones manuales, con guardas de presupuesto y evidencia efímera para pruebas.

Las tareas programadas de ChatGPT podrán utilizarse para investigación y análisis acotados dentro de las capacidades efectivamente disponibles. No equivalen a una API ilimitada ni se presupone almacenamiento durable de una sesión. No automatizar la interfaz web ni simular integraciones.

## Evidencia

El administrador informó dos ejecuciones exitosas en GitHub Actions: 50910671605 y 50910877047. Se validó la operación remota declarada de los workflows. No se inspeccionaron sus artefactos, costo de facturación ni permisos de forma independiente.

El benchmark de v0.4, ejecutado en CPU remota de ChatGPT, duró 244 s sin descarga ni instalación; 786 cuadros y 53 palabras normalizadas sin discrepancias. Las pruebas no constituyen un SLA ni acreditan producción permanente.

## Criterio de avance

- Desarrollar y probar un catálogo de diez videos, con evidencias y medios separados de código.
- Evaluar continuidad de tareas y persistencia de resultados en los recursos disponibles.
- Conectar el generador temático con la cola de pedidos prioritarios, con autenticación, recuperación y límites.
- No activar publicación hasta cumplir los filtros científicos, técnicos, legales y presupuestarios, y completar las pruebas de integración oficial.
- Si los recursos existentes no permiten un requisito, informar el bloqueo y no contratar servicios ni usar equipos físicos como solución implícita.
