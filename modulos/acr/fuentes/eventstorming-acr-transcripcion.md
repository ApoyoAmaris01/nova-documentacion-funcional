# EventStorming del módulo ACR · Transcripción

> Transcripción de la imagen «TASA / EventStorming del módulo transversal de Análisis de Causa Raíz». No sustituye al archivo `.excalidraw` original, que debe agregarse en esta misma carpeta (`docs/eventstorming/`). Si hay diferencias, prevalece el original.

Leyenda: Evento, Comando, Actor, Política, Vista de consulta, Sistema externo. Flujo objetivo de izquierda a derecha; los números indican el orden entre contextos.

## Flujo

| # | Etapa | Contexto | Actor / sistema | Comando | Evento | Política |
|---|---|---|---|---|---|---|
| 01 | Derivación | Sistema de origen | Sistema de origen (externo) | Derivar caso con su referencia | Caso derivado | El origen determina qué situación requiere análisis. |
| 02 | Recepción | BC 1 · Análisis y aprobación | Módulo ACR | Vincular caso y referencia | Caso recibido y vinculado | En SHO, asignar por área y notificar al responsable. |
| 03 | Investigación | BC 1 | Responsable ACR y equipo | Describir el problema e identificar causas raíz | Problema definido y causas raíz identificadas | Cada causa raíz identificada queda disponible para vincular acciones. |
| 04 | Plan | BC 1 | Responsable ACR | Proponer acciones por causa raíz | Plan de acción propuesto | Indicar responsable y fecha para cada acción. |
| 05 | Aprobación | BC 1 | Coordinador ACR | Aprobar análisis y plan | Análisis y plan aprobados | La aprobación habilita la ejecución de las acciones. |
| 06 | Ejecución | BC 2 · Seguimiento de acciones | Responsable de acción | Ejecutar acción y presentar evidencia | Evidencia presentada | El envío deja la evidencia pendiente de evaluación. |
| 07 | Evaluación | BC 2 | Evaluador de evidencia | Evaluar la evidencia presentada | Evidencia aprobada | Si se observa, volver a 06. Conservar la versión anterior y evaluar la subsanación. |
| 08 | Seguimiento | BC 2 | Módulo ACR | Completar la acción | Acción completada | Si quedan acciones pendientes, continuar el seguimiento. |
| 09 | Cierre | BC 1 · Análisis y aprobación (retorno) | Módulo ACR | Cerrar ACR al completarse el plan | ACR cerrado | Comprobar que todas las acciones están completas y aplicar la regla de cierre del origen. |
| 10 | Retorno | BC 1 (retorno) | Módulo ACR | Comunicar resultado y estado al origen | Resultado comunicado al origen | El origen retorna su flujo y realiza la evaluación técnica que corresponda. |

## Reglas de seguimiento y variantes por sistema de origen

- **Reprogramación (política):** el responsable sustenta la nueva fecha. La fecha vigente cambia al registrarse la autorización del coordinador.
- **SHO (actor):** el líder del proceso coordina el ACR y evalúa las evidencias.
- **SIGTASA Auditorías (política):** las no conformidades menor, mayor y seria requieren ACR. Las evidencias pasan por aprobación local y corporativa.
- **Consulta de avance (vista de consulta):** con una de dos acciones completadas, el avance es 50 % y el ACR sigue abierto.

## Modelo de dominio propuesto · Agregados, invariantes y relación entre contextos

- **BC 1 · Expediente ACR:** agrupa la referencia de origen, el problema, las causas raíz y el plan. El coordinador aprueba el análisis y habilita la ejecución del plan.
- **BC 2 · Acción correctiva:** reúne la fecha vigente, las reprogramaciones y las versiones de evidencia. La acción se completa al aprobarse el sustento requerido.
- **Relación entre contextos:** BC 1 entrega el plan aprobado a BC 2. BC 2 comunica las acciones completadas a BC 1 para determinar el cierre y devolver el resultado al origen.
