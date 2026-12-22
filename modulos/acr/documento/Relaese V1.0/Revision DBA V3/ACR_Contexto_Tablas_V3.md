---
title: Contexto de las tablas del módulo ACR
subtitle: Guía de revisión del modelo lógico · NOVA · Versión 3 · Documento funcional 1.0
---

Esta guía acompaña al DBML y al diagrama entidad-relación de la entrega. Explica qué representa cada una de las 35 tablas propias del esquema `acr`, qué datos conserva y por qué se separó. Una regla de negocio justifica el comportamiento; la separación en tablas es una decisión de diseño documentada en el capítulo 6. Esta guía no modifica el modelo ni sustituye su certificación.

## BC01 · Expediente ACR

El expediente gestiona el caso derivado; el análisis desarrolla sus causas; los históricos conservan las asignaciones, decisiones y eventos sin sustituir los datos vigentes. En Draw.io, consultar las pestañas 01 a 05. Fuente: capítulo 6, sección 6.3.1.

| Tabla | Qué contiene | Por qué existe y fundamento |
|---|---|---|
| `ms_expedientes` | Una fila por caso: código ACR, origen y referencia, título, clasificación, unidad operativa, área, responsable, estado y fechas principales. | Es la unidad de gestión; evita duplicar un caso por origen y referencia. Guarda el identificador de Unidad Operativa y el nombre al registrar para preservar el historial. RN-ACR-01, RN-ACR-IO-01, RN-ACR-IO-02 y D-100. |
| `ms_analisis` | Un formato por expediente: tema, zona, seis respuestas del análisis, descripción, acciones inmediatas y datos opcionales de equipo y avería. | Separa el trabajo editable del caso recibido y su estado. Permite guardar el análisis sin exigir un mapa cuando este aún no se ha elaborado. RN-ACR-04, RN-ACR-05, RN-ACR-15 y D-91. |
| `ms_contextos_origen` | Datos complementarios por expediente: norma, requisito, proceso, auditoría, unidad de negocio, antecedente o monitoreo, según origen. | Conserva el contexto necesario para interpretar el caso sin copiar los maestros ni exigir a todos los orígenes los mismos campos específicos. RN-ACR-IO-05 y RN-ACR-IO-20. |
| `h_asignaciones` | Cada asignación o reasignación con responsables, actor, fecha y motivo cuando corresponde. | Permite reconstruir quién tuvo el caso y quién hizo la asignación; el expediente conserva solo el responsable vigente y las fechas relevantes. RN-ACR-02, RN-ACR-03 y RN-ACR-24. |
| `config_analisis_integrantes` | Vínculos entre el análisis y sus participantes, identificados en Seguridad NOVA. | Representa una lista de integrantes sin duplicar usuarios ni usar una lista de nombres como dato de autorización. Criterio de diseño: sección 6.3.1 y referencia externa de la sección 6.3.5. |
| `ms_causas_nodos` | Nodos del mapa: expediente, nivel, orden y texto del porqué. | Separa los elementos del mapa de las conexiones que los relacionan, para representar ramificaciones y reubicaciones. RN-ACR-07 y RN-ACR-08. |
| `config_causas_relaciones` | Identificador del expediente y par de nodos del mismo expediente que vinculan un efecto con su explicación (D-105). | Una conexión es un dato propio; se puede quitar o cambiar sin eliminar ambos nodos. RN-ACR-07, RN-ACR-08 y D-58. |
| `ms_causas_raiz` | Causas registradas, nodo asociado cuando existe, estado de validación, sustento y referencia de evidencia. | Distingue las causas que se validan y vinculan al plan de los demás nodos. Conserva rastros de causas descartadas y admite causas de registro previo sin nodo. Un nodo no nulo se vincula como máximo a una causa raíz (D-106). RN-ACR-09, RN-ACR-10 y RN-ACR-12. |
| `cat_medidas_cero_fallas` | Las cinco opciones de medidas, con sus identificadores y nombres. | Mantiene un conjunto único de opciones visibles en lugar de repetir sus nombres en cada causa. Criterio de catálogo: sección 6.3.1 y estándar de datos, sección 13.2. |
| `config_causas_medidas` | Pares de causa raíz y medida seleccionada. | Permite varias medidas por causa y reutilizar una medida en distintas causas, sin duplicar el par. Criterio de relación: sección 6.3.1. |
| `cat_estados_validacion_causa` | Por verificar, Verificada y Descartada. | Separa el estado visible de validación de la causa del estado del expediente. RN-ACR-12 y estándar de datos, sección 13.2. |
| `ms_documentos` | Registros de los archivos del análisis: expediente, causa cuando corresponda, clase de documento y nombre. | Distingue sustento de validación de documentación complementaria; no es el almacén de archivos. La integración y la referencia recuperable se homologan en B-71. RN-ACR-12, RN-ACR-13 y RN-ACR-SA-28. |
| `h_envios_propuestas` | Un registro por envío o reenvío de propuesta, con expediente, secuencia, actor y fecha. | Permite distinguir los intentos y enlazar la decisión al envío correspondiente, incluso después de una devolución. RN-ACR-17, RN-ACR-21 y sección 6.3.1. |
| `h_decisiones_propuestas` | Resultado de la revisión de un envío, con actor, fecha y motivo si se devuelve. | Separa el envío de su resolución y evita duplicar decisiones sobre un mismo envío. RN-ACR-21 y RN-ACR-24. |
| `ms_programaciones_eficacia` | Verificador y fecha de eficacia, vigentes y originales, para expedientes de Calidad. | Separa la designación del expediente y de la ejecución de eficacia, que continúa en el origen. El estado visible del panel se calcula, no se almacena. RN-ACR-25 y D-62. |
| `h_programaciones_eficacia_cambios` | Cambios de designación, con valores anteriores, actor, fecha y motivo. | Permite reconstruir la secuencia sin mezclarla con la programación vigente. Los valores nuevos se obtienen del cambio siguiente o de la programación vigente. RN-ACR-25 y sección 6.3.1. |
| `h_eventos_expediente` | Hechos del historial, con tipo, expediente, actor, fecha y comentario. | Conserva una cronología de negocio sin reescribir ni eliminar los hechos registrados. No sustituye el detalle de los históricos específicos. RN-ACR-27 y D-56. |
| `cat_enfoques` | Calidad, Medio Ambiente y Seguridad y Salud. | Normaliza una dimensión transversal de consulta sin confundirla con el sistema de origen. Sin enfoque informado representa un nulo, no una fila del catálogo. RN-ACR-IO-22 y D-47. |
| `cat_estados_expediente` | Los seis estados del flujo, desde Pendiente de asignación hasta Cerrado. | Da una referencia común a la gestión y a la consulta, separada del estado técnico o del cumplimiento del plazo. RN-ACR-01 y estándar de datos, sección 13.2. |

## BC02 · Seguimiento de acciones

Aquí se administra la ejecución del plan. La acción, la evidencia, las versiones y las decisiones tienen ciclos distintos. En Draw.io, consultar las pestañas 06 a 08. Fuente: capítulo 6, sección 6.3.2.

| Tabla | Qué contiene | Por qué existe y fundamento |
|---|---|---|
| `cat_tipos_accion` | Correctiva, Preventiva y Mejoramiento. | Evita clasificaciones libres para el tipo de acción y centraliza las opciones que se muestran. RN-ACR-16 y sección 6.3.2. |
| `cat_plazos_accion` | Corto, Mediano y Largo. | Conserva una clasificación seleccionada por el usuario, no calculada a partir de fechas. RN-ACR-16 y bitácora TR-06. |
| `cat_tipos_control_sho` | Opciones de tipo de control de Higiene Ocupacional. | Reutiliza la misma clasificación en la acción y en su control vinculado. RN-ACR-16, RN-ACR-SA-21 y sección 6.3.2. |
| `cat_estados_evidencia` | En preparación, Pendiente de revisión, Observada y Aprobada. | Define los estados que referencia la evidencia y cada versión sin crear un estado distinto por origen. RN-ACR-SA-03, RN-ACR-SA-07 y D-40. |
| `cat_estados_reprogramacion` | Pendiente, aprobada, rechazada y cancelada. | Separa el ciclo de la solicitud del progreso de la acción. RN-ACR-SA-13 a RN-ACR-SA-15. |
| `ms_acciones` | Compromisos del plan, cada uno con causa, responsable, tipo, plazo, inicio y fechas compromiso. | Es la unidad de seguimiento: recibe evidencias y solicitudes. El progreso se deriva; el inicio automático, si falta, depende de la primera carga confirmada. RN-ACR-16, RN-ACR-SA-01 y RN-ACR-SA-26. |
| `ms_controles_sho` | Identificador y tipo del control asociado a una acción de SHO. | Separa la identidad del control de la acción: al aprobar el plan de SHO se genera un control por acción y se conserva el vínculo. RN-ACR-SA-21 y RN-ACR-IO-16. |
| `ms_evidencias` | Identidad, título, acción asociada, estado vigente y nivel actual cuando corresponde. | Una evidencia conserva su identidad a pesar de las subsanaciones. El cupo cuenta evidencias distintas, no versiones. RN-ACR-SA-05, RN-ACR-SA-12 y RN-ACR-SA-28. |
| `h_evidencias_versiones` | Número de versión, nombre de archivo, descripción, fechas de carga y envío y estado. | La subsanación agrega una versión sin sobrescribir la anterior. Tras el envío no se modifican archivo ni descripción; el estado vigente puede cambiar en revisión. RN-ACR-SA-11, RN-ACR-SA-12 y D-82. |
| `cat_niveles_revision` | Local, Corporativa e Higiene Ocupacional. | Define los niveles reutilizados en la configuración por origen y en las decisiones de revisión. RN-ACR-SA-07 y RN-ACR-SA-09. |
| `h_evidencias_decisiones` | Resultado de un evaluador en un nivel para una versión concreta, con fecha y comentario. | Preserva qué se decidió, sobre qué versión y por quién; una subsanación no traslada las decisiones a la nueva versión. RN-ACR-SA-09, RN-ACR-SA-12, D-82 y D-94. |
| `h_reprogramaciones` | Solicitud, compromiso anterior, fecha propuesta, sustento y resultado de la evaluación. | Separa una fecha propuesta del compromiso vigente. Conserva quién solicitó y quién resolvió, sin permitir que una solicitud pendiente cambie el compromiso. RN-ACR-SA-13 a RN-ACR-SA-15. |

## BC03 · Integración con orígenes

Separa la configuración de cada origen de la trazabilidad de los intercambios. En Draw.io, consultar la pestaña 09. Fuente: capítulo 6, sección 6.3.3, y Anexo A.

| Tabla | Qué contiene | Por qué existe y fundamento |
|---|---|---|
| `cat_origenes` | Los sistemas de origen, su estado habilitado, plazos, tipo de cómputo, corte y capacidades propias. | Centraliza parámetros distintos por origen sin replicar sus sistemas. El expediente conserva sus propios parámetros de plazo al registrarse. RN-ACR-IO-02, RN-ACR-IO-07, D-01 y D-29. |
| `config_origenes_niveles_revision` | Vínculos ordenados entre cada origen y los niveles de revisión que le corresponden. | Separa la lista de niveles de su configuración: un mismo nivel puede aplicarse a distintos orígenes, con el orden correspondiente. RN-ACR-SA-07 y D-40. |
| `h_casos_recibidos` | Cada recepción de un caso: origen, referencia, contenido recibido, resultado y vínculo al expediente cuando corresponde. | Distingue el mensaje recibido del expediente. Permite rastrear reenvíos y rechazos sin duplicar el caso; lo registra la cuenta de servicio. RN-ACR-IO-01, RN-ACR-IO-02 y B-31. |
| `h_retornos_origen` | Un retorno por expediente y tipo, con resultado de envío y datos aplicables al hito. El origen funcional se obtiene del expediente, sin alterar la ruta de entrega (D-105). | Distingue el cierre del expediente del envío al origen; Calidad recibe además un hito al aprobarse el plan. RN-ACR-IO-08, RN-ACR-IO-09 y D-35. |

## Qué no son tablas propias de ACR

- **Seguridad NOVA y Unidad Operativa:** referencias lógicas, sin replicar maestros ni crear claves foráneas físicas fuera del módulo. `ms_expedientes` conserva `unidad_operativa_id` y el nombre histórico. Área y equipo mantienen el tratamiento de B-32; no se crean maestros adicionales. Véanse D-100 y B-91.
- **Repositorio Digital:** servicio transversal de almacenamiento y recuperación. Esta guía no fija el tipo de identificador recuperable ni cómo se almacena el sustento de reprogramación. Véanse la sección 8.4 y B-71.
- **Vistas:** la sección 6.3.4 propone seis vistas de consulta. No son tablas del modelo. Por ejemplo, la bandeja calcula la fecha límite; no se guarda una segunda fecha límite en el expediente.

**Para certificación:** revisar esta guía junto con el DBML Versión 3, las vistas editables en Draw.io y el capítulo 6 del Word. Los puntos técnicos del modelo que siguen abiertos están en el Anexo B, en particular B-29 a B-36 y B-91.

**Integridad del modelo revisado:** las restricciones de fila refuerzan las reglas sobre expedientes, reprogramaciones, contenido recibido y retornos con verificador. El servidor conserva los controles entre tablas. Los históricos de envíos y decisiones son fuente de los datos de consulta del expediente (D-107). `ACR_Indices_Filtrados_V3.sql` complementa el DBML con las dos unicidades condicionadas de SQL Server (D-106).
