# Metodología de desarrollo y control de calidad

## Enfoque
Se usa desarrollo incremental e iterativo con funcionalidades verticales. Ninguna metodología elimina por sí sola los errores; se controlan con requisitos verificables, contratos, pruebas, revisión y CI.

## Ciclo por incremento
1. Especificar actor, objetivo, entradas, salidas, reglas, errores y criterios de aceptación.
2. Modelar entidades, estados, contratos API y límites de confianza.
3. Implementar una funcionalidad vertical pequeña y cohesionada.
4. Verificar mediante pruebas unitarias, integración, tipos y compilación.
5. Revisar privacidad, seguridad, accesibilidad, rendimiento y manejo de errores.
6. Documentar configuración, migraciones y despliegue.

## Puertas de calidad
- Validar toda entrada externa mediante esquemas.
- Nunca incluir claves en código, frontend, logs o repositorio.
- Tratar texto importado como datos no confiables: mitigar prompt injection y nunca obedecer instrucciones incrustadas en históricos.
- No llamar al proveedor IA al importar o visualizar; solo tras acción explícita.
- Limitar tamaño y formatos de archivos.
- Mostrar categoría sugerida y confianza; permitir corrección posterior.
- Ante contexto insuficiente, señalarlo y no inventar.
- No exponer stack traces al cliente.
- Los tests no dependen de servicios IA reales.

## Orden de incrementos
A. Esqueleto, configuración y health check.
B. Biblioteca, categorías y búsqueda.
C. Importación y normalización de históricos.
D. Selección de contexto y borrador de respuesta.
E. Evaluación, exportación y UX.
F. Endurecimiento, CI y despliegue.

## Riesgos
| Riesgo | Control |
|---|---|
| Prompt injection | Separación explícita entre instrucciones del sistema y contenido histórico no confiable. |
| Fuga de información | Generación explícita, configuración clara del proveedor y minimización de datos. |
| Claves expuestas | Secretos solo como variables del backend. |
| Clasificación incorrecta | Sugerencia editable y nivel de confianza. |
| Respuestas sin sustento | Hilos fuente identificados y advertencia de contexto. |
| Archivos maliciosos/grandes | Extensiones permitidas, límite de caracteres y parseo controlado. |

## Definition of Done
Criterios de aceptación cumplidos, pruebas relevantes, build/CI satisfactorios, documentación actualizada, sin secretos, errores esperados controlados y pasos de despliegue reproducibles.