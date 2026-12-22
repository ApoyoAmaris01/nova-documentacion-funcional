# 7. Reglas de negocio consolidadas

## 7.1 Matriz de reglas

Prioridad: Alta si el incumplimiento rompe el flujo principal o un dato compartido; Media si afecta un flujo alternativo o un cálculo; Baja si es de presentación u opcional. Estado: Firme (respaldada por una fuente de línea base) o Nuevo NOVA (definición adoptada por el analista).

### Dominio BC01 · Expediente ACR

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-ACR-01 | Seis estados del expediente y transiciones permitidas | Expediente ACR | Alta | CU-ACR-04, CU-ACR-10, CU-ACR-11, CU-ACR-20 |
| RN-ACR-02 | Asignación y reasignación; autoasignación solo con autorización para elaborar y otro coordinador habilitado para revisar | Expediente ACR, Asignación | Alta | CU-ACR-04 |
| RN-ACR-03 | Primera y última asignación según la fecha de registro en ACR; el plazo no se reinicia | Expediente ACR | Media | CU-ACR-01, CU-ACR-04 |
| RN-ACR-04 | Edición del análisis solo por el responsable asignado en En elaboración u Observado | Análisis del problema | Alta | CU-ACR-05 |
| RN-ACR-05 | 5W + 1H completo para guardar, aunque no exista mapa de causas | Análisis del problema | Alta | CU-ACR-05 |
| RN-ACR-06 | Descripción del problema manual o generada en orden fijo a partir de las respuestas disponibles, con confirmación antes de reemplazar | Análisis del problema | Media | CU-ACR-05 |
| RN-ACR-07 | Mapa conectado al guardar; eliminación y desconexión de porqués sin borrado en cascada | Nodo de causa, Relación de causa | Alta | CU-ACR-06 |
| RN-ACR-08 | Reubicación y cascada sobre los porqués que explican al nodo, sin mover sus efectos | Nodo de causa | Media | CU-ACR-06 |
| RN-ACR-09 | Identificación y conservación de causas raíz; como máximo una por nodo del mapa | Causa raíz, Nodo de causa | Alta | CU-ACR-06 |
| RN-ACR-10 | No se profundiza ni elimina directamente una causa con acciones; el guardado exige conservar sus vínculos válidos | Causa raíz, Acción | Alta | CU-ACR-06, CU-ACR-08 |
| RN-ACR-11 | Cinco medidas para cero fallas por causa | Causa raíz | Media | CU-ACR-06 |
| RN-ACR-12 | Validación opcional; al desactivarla se retiran el sustento escrito, la referencia de evidencia y los adjuntos de esa validación | Causa raíz | Media | CU-ACR-07 |
| RN-ACR-13 | Documentación complementaria opcional | Documento complementario | Baja | CU-ACR-07 |
| RN-ACR-14 | Integrantes del análisis tomados del directorio | Integrante del análisis | Media | CU-ACR-05 |
| RN-ACR-15 | Datos de avería opcionales en todos los orígenes y efecto de SHO | Análisis del problema | Baja | CU-ACR-05 |
| RN-ACR-16 | Datos y validaciones de una acción del plan | Acción | Alta | CU-ACR-08 |
| RN-ACR-17 | Completitud para enviar la propuesta | Expediente ACR, Causa raíz, Acción | Alta | CU-ACR-10 |
| RN-ACR-18 | Cambios sin guardar bloquean el envío | Análisis del problema | Media | CU-ACR-10 |
| RN-ACR-19 | Envío de propuesta y primer envío | Envío de propuesta, Expediente ACR | Alta | CU-ACR-10 |
| RN-ACR-20 | Estado del plazo de presentación | Expediente ACR | Media | CU-ACR-02, CU-ACR-10 |
| RN-ACR-21 | Quién revisa la propuesta | Decisión sobre la propuesta | Alta | CU-ACR-11 |
| RN-ACR-22 | La aprobación habilita la ejecución | Expediente ACR, Acción | Alta | CU-ACR-11 |
| RN-ACR-23 | Devolución con motivo obligatorio | Decisión sobre la propuesta | Alta | CU-ACR-11 |
| RN-ACR-24 | Revisión por último coordinador asignador habilitado o por coordinadores autorizados del origen | Asignación, Decisión sobre la propuesta | Alta | CU-ACR-10, CU-ACR-11 |
| RN-ACR-25 | Programación de eficacia de SIGTASA Calidad: la designa el Coordinador ACR al aprobar, la modifica en ejecución y el panel calcula el estado de la designación sin guardarlo | Programación de eficacia | Alta | CU-ACR-09, CU-ACR-10, CU-ACR-11 |
| RN-ACR-26 | Cierre automático del expediente | Expediente ACR | Alta | CU-ACR-15, CU-ACR-20 |
| RN-ACR-27 | Historial inmutable; registro del guardado de análisis y del retiro de acciones completados | Evento del historial | Media | CU-ACR-05, CU-ACR-08, CU-ACR-21 |
| RN-ACR-28 | Visibilidad por perfil | Expediente ACR | Alta | CU-ACR-02, CU-ACR-21 |
| RN-ACR-29 | Perfiles simulados e ilustrativos | Seguridad NOVA | Media | CU-ACR-02 |
| RN-ACR-30 | Avisos por perfil y acceso al destino de cada aviso sin ejecutar la tarea | Expediente ACR, Acción, Evidencia, Reprogramación | Media | CU-ACR-12 |
| RN-ACR-31 | Un usuario puede tener más de un perfil; permisos efectivos como unión; separación de funciones por persona | Seguridad NOVA | Alta | CU-ACR-02, CU-ACR-11, CU-ACR-15 |
| RN-ACR-32 | Mis pendientes y tarjetas de la bandeja por perfil; el Coordinador ACR global no tiene filtro inicial | Expediente ACR | Media | CU-ACR-02, CU-ACR-12 |
| RN-ACR-33 | Búsqueda por código, título o referencia de origen; filtros y columnas configurables, período inclusivo y orden descendente por gatillado y consecutivo | Expediente ACR, Enfoque | Media | CU-ACR-02, CU-ACR-03 |

### Dominio BC02 · Seguimiento de acciones

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-ACR-SA-01 | Progreso de la acción derivado de sus evidencias, con paso directo a En revisión en la primera carga con envío desde Mis pendientes | Acción, Evidencia | Alta | CU-ACR-13, CU-ACR-19 |
| RN-ACR-SA-02 | Acción completada solo con todas las evidencias aprobadas | Acción, Evidencia | Alta | CU-ACR-15, CU-ACR-19 |
| RN-ACR-SA-03 | Cinco estados de evidencia | Evidencia | Media | CU-ACR-13 |
| RN-ACR-SA-04 | Quién carga, envía y subsana evidencias | Evidencia | Alta | CU-ACR-13, CU-ACR-14, CU-ACR-16 |
| RN-ACR-SA-05 | Datos de carga y generación del título sin recortar la descripción | Evidencia, Versión de evidencia | Alta | CU-ACR-13 |
| RN-ACR-SA-06 | Envío individual o en lote por acción de evidencias En preparación al primer nivel | Evidencia | Alta | CU-ACR-14 |
| RN-ACR-SA-07 | Niveles de revisión por origen | Nivel de revisión del origen | Alta | CU-ACR-14 |
| RN-ACR-SA-08 | Aprobación por niveles | Evidencia, Decisión sobre la evidencia | Alta | CU-ACR-15 |
| RN-ACR-SA-09 | Quién revisa una evidencia y puede consultar archivos durante su evaluación | Decisión sobre la evidencia, Versión de evidencia | Alta | CU-ACR-15 |
| RN-ACR-SA-10 | Observación con motivo | Evidencia, Decisión sobre la evidencia | Alta | CU-ACR-15 |
| RN-ACR-SA-11 | Subsanación con nueva versión | Versión de evidencia | Alta | CU-ACR-16 |
| RN-ACR-SA-12 | Contenido enviado y decisiones inmutables; estado de la versión vigente según la revisión | Versión de evidencia, Decisión sobre la evidencia | Media | CU-ACR-15, CU-ACR-16 |
| RN-ACR-SA-13 | Solicitud de reprogramación | Reprogramación | Alta | CU-ACR-17 |
| RN-ACR-SA-14 | Evaluación y acceso al adjunto por un coordinador distinto del solicitante; fecha posterior al compromiso vigente y límite de eficacia solo en SIGTASA Calidad | Reprogramación, Acción | Alta | CU-ACR-18 |
| RN-ACR-SA-15 | Cancelación de la solicitud al completar la acción | Reprogramación | Media | CU-ACR-15, CU-ACR-18 |
| RN-ACR-SA-16 | Avance del plan | Acción | Alta | CU-ACR-02, CU-ACR-19 |
| RN-ACR-SA-17 | Fecha de cumplimiento y vencimiento al fin del día | Acción | Media | CU-ACR-19 |
| RN-ACR-SA-18 | Estado de plazo de la acción | Acción | Media | CU-ACR-19 |
| RN-ACR-SA-19 | Adherencia al corte en abiertos y final sobre todo el plan en Cerrados | Acción | Media | CU-ACR-02, CU-ACR-03, CU-ACR-19 |
| RN-ACR-SA-20 | Retraso y retraso acumulado | Acción | Media | CU-ACR-19 |
| RN-ACR-SA-21 | Control de SHO por acción | Control SHO | Alta | CU-ACR-11 |
| RN-ACR-SA-22 | Edición del plan antes de la aprobación | Acción | Alta | CU-ACR-08 |
| RN-ACR-SA-23 | Contadores por perfil y acceso a subsanación desde Mis pendientes: diálogo con una observada o lista filtrada con varias | Acción, Evidencia | Media | CU-ACR-12, CU-ACR-16 |
| RN-ACR-SA-24 | Exportación a Excel | Expediente ACR | Baja | CU-ACR-03 |
| RN-ACR-SA-25 | La acción completada se informa al expediente | Acción, Expediente ACR | Alta | CU-ACR-15, CU-ACR-20 |
| RN-ACR-SA-26 | Fecha de inicio de la acción, obligatoria solo en SHO y completada al confirmar la primera carga guardada, con la fecha de recepción en ACR | Acción | Media | CU-ACR-08, CU-ACR-13 |
| RN-ACR-SA-27 | Indicadores informativos sin metas; la adherencia consolidada no aplica si hay acciones exigibles completadas sin fecha efectiva de cumplimiento | Expediente ACR, Acción | Media | CU-ACR-03 |
| RN-ACR-SA-28 | Límites de archivos y cupo; las versiones no consumen otro cupo. Evidencias y documentos del análisis solo se registran con confirmación completa de la carga; máximo de cinco adjuntos nuevos por guardado del análisis, sumando validación y complementarios | Evidencia, Versión de evidencia, Reprogramación, Documento complementario | Media | CU-ACR-07, CU-ACR-13, CU-ACR-16, CU-ACR-17 |
| RN-ACR-SA-29 | No se admiten adjuntos sensibles ni se exige cifrado adicional por archivo | Evidencia, Versión de evidencia, Reprogramación, Documento complementario | Media | CU-ACR-07, CU-ACR-13, CU-ACR-16, CU-ACR-17 |

### Dominio BC03 · Integración con orígenes

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-ACR-IO-01 | Idempotencia por sistema de origen y referencia | Caso recibido, Expediente ACR | Alta | CU-ACR-01 |
| RN-ACR-IO-02 | Datos obligatorios, origen registrado y activo, identificador de unidad operativa existente y límites del contrato sin truncamiento. Al crear, se conserva el nombre del maestro | Caso recibido, Expediente ACR | Alta | CU-ACR-01 |
| RN-ACR-IO-03 | Recepción por identificador de usuario válido o asignación pendiente | Expediente ACR, Asignación | Alta | CU-ACR-01 |
| RN-ACR-IO-04 | Responsable predeterminado por área en SHO | Asignación | Media | CU-ACR-01 |
| RN-ACR-IO-05 | No se replican los datos propios del origen | Contexto del origen | Media | CU-ACR-01, CU-ACR-22 |
| RN-ACR-IO-06 | Sin alta manual de observaciones | Caso recibido | Media | CU-ACR-01 |
| RN-ACR-IO-07 | Plazo de elaboración por origen funcional, en días calendario o hábiles | Origen, Expediente ACR | Alta | CU-ACR-01 |
| RN-ACR-IO-08 | Retorno del resultado al cerrar y comunicación de la aprobación a Calidad; reporte de fallos para consulta restringida de soporte, sin aviso a perfiles del módulo | Retorno al origen | Alta | CU-ACR-20 |
| RN-ACR-IO-09 | Retorno según origen: última versión aprobada por evidencia y sus decisiones asociadas solo para Calidad; Auditorías recibe PAC completado sin detalle de evidencias | Retorno al origen | Alta | CU-ACR-20 |
| RN-ACR-IO-10 | La eficacia no se evalúa en el módulo ni condiciona el cierre; su aplicabilidad depende del origen funcional | Expediente ACR, Retorno al origen | Alta | CU-ACR-20 |
| RN-ACR-IO-11 | Espejo de solo lectura: versiones enviadas y decisiones asociadas por evidencia y número de versión para Calidad y Auditorías en expedientes propios, designación solo para Calidad, alcance básico para SSOMA y vista de controles sin evidencias para SHO | Expediente ACR, Acción, Evidencia, Control SHO | Baja | CU-ACR-22 |
| RN-ACR-IO-12 | SIGTASA SSOMA llega por SIGTASA Auditorías | Caso recibido, Expediente ACR | Alta | CU-ACR-01 |
| RN-ACR-IO-13 | El origen decide qué deriva; ACR no reevalúa la elegibilidad según la clasificación | Caso recibido | Media | CU-ACR-01 |
| RN-ACR-IO-14 | Cierre del ACR distinto del cierre del evento en SIGTASA SSOMA | Retorno al origen | Media | CU-ACR-20 |
| RN-ACR-IO-15 | No se homologan las reglas particulares de cada origen | Origen | Alta | CU-ACR-18, CU-ACR-20 |
| RN-ACR-IO-16 | Control de SHO vinculado y sin gestión independiente | Control SHO | Media | CU-ACR-20 |
| RN-ACR-IO-17 | UTC y hora de Lima con corte diario | Todas las entidades con fecha | Alta | CU-ACR-01, CU-ACR-19 |
| RN-ACR-IO-18 | Código del expediente consecutivo por año y común a los orígenes | Expediente ACR | Alta | CU-ACR-01 |
| RN-ACR-IO-19 | Clasificación de origen conservada y sin efecto sobre las secciones del análisis | Caso recibido, Expediente ACR | Media | CU-ACR-01 |
| RN-ACR-IO-20 | Entrada de Calidad; la primera asignación válida pasa a En elaboración y avisa al responsable | Caso recibido, Expediente ACR, Contexto del origen | Alta | CU-ACR-01 |
| RN-ACR-IO-21 | Contrato de salida hacia SIGTASA Calidad por hitos | Retorno al origen, Programación de eficacia | Alta | CU-ACR-09, CU-ACR-11, CU-ACR-20, CU-ACR-22 |
| RN-ACR-IO-22 | Enfoque transversal según contrato u origen y norma | Expediente ACR, Enfoque, Caso recibido | Alta | CU-ACR-01 |

### Reglas transversales

| ID | Descripción | Casos de uso |
|---|---|---|
| RT-01 | Todo expediente pertenece a un origen | CU-ACR-01 |
| RT-02 | El módulo no es réplica del origen | CU-ACR-01, CU-ACR-22 |
| RT-03 | UTC y hora de Lima | CU-ACR-19 |
| RT-04 | No se homologan reglas de origen | CU-ACR-18, CU-ACR-20 |
| RT-05 | Validación en el servidor | Todos |
| RT-06 | Historial inmutable | CU-ACR-21 |

### Pie de conteos

| Concepto | Cantidad |
|---|---|
| Reglas del dominio BC01 | 31 (28 Firme, 3 Nuevo NOVA) |
| Reglas del dominio BC02 | 27 (21 Firme, 6 Nuevo NOVA) |
| Reglas del dominio BC03 | 17 (13 Firme, 4 Nuevo NOVA) |
| Total de reglas de dominio | 75 (62 Firme, 13 Nuevo NOVA) |
| Por tipo | 12 Cálculo, 39 Política, 24 Validación |
| Reglas transversales | 6 |
| Casos de uso | 22 |
| Casos de uso entre dominios | 6 |
| Escenarios de aceptación | Ver la matriz del capítulo 5.3, un escenario como mínimo por cada regla de dominio |

## 7.2 Validaciones y constraints

### 7.2.1 Matriz de roles y permisos del módulo

#### Mapeo de roles

| Rol funcional en NOVA | Perfil del prototipo | Alcance | Perfil de Seguridad |
|---|---|---|---|
| Coordinador ACR de SIGTASA SSOMA | Coordinador ACR · SIGTASA SSOMA | Origen SIGTASA SSOMA | Se homologa con Seguridad NOVA |
| Coordinador ACR de SIGTASA Calidad | Coordinador ACR · SIGTASA Calidad | Origen SIGTASA Calidad | Se homologa con Seguridad NOVA |
| Coordinador ACR de SIGTASA Auditorías | Coordinador ACR · SIGTASA Auditorías | Origen SIGTASA Auditorías | Se homologa con Seguridad NOVA |
| Coordinador ACR de SHO | Coordinador ACR · SHO | Origen SHO | Se homologa con Seguridad NOVA |
| Coordinador ACR global | Coordinador ACR global | Todos los orígenes, solo consulta y exportación | Se homologa con Seguridad NOVA |
| Responsable del ACR | Responsable del ACR; Líder de planta · SHO | Expedientes asignados | Se homologa con Seguridad NOVA |
| Responsable de acción | Responsable de acción · Almacén | Acciones asignadas | Se homologa con Seguridad NOVA |
| Coordinador evaluador de Higiene Ocupacional | Coordinador ACR · SHO (el prototipo lo une al perfil de coordinación) | Nivel Higiene Ocupacional de SHO | Se homologa con Seguridad NOVA |
| Coordinador evaluador Local | Coordinador evaluador · Local | Nivel Local de Calidad, Auditorías y SIGTASA SSOMA | Se homologa con Seguridad NOVA |
| Coordinador evaluador Corporativa | Coordinador evaluador · Corporativa | Nivel Corporativa de Calidad, Auditorías y SIGTASA SSOMA | Se homologa con Seguridad NOVA |

Un usuario puede tener más de un perfil de esta tabla. Por ejemplo, el Responsable Local de SIGTASA Calidad o de SIGTASA Auditorías es una persona con los perfiles Coordinador ACR del origen y Coordinador evaluador Local; un administrador de Seguridad con alcance sobre el módulo define esa combinación como asignaciones de perfil en Seguridad NOVA, y el acceso efectivo lo resuelve Seguridad (RN-ACR-31).

[HTML V14] Los perfiles de prueba del prototipo son ilustrativos; la homologación con los perfiles corporativos de Seguridad se realiza al conectar Seguridad NOVA y no se define en este documento. [ESTÁNDAR FUNCIONAL NOVA §8]

#### Matriz pantalla y permiso por rol

Cada permiso se expresa como par pantalla y acción. Sí significa permitido, No significa no permitido, Propio significa solo sobre los registros del actor, Origen significa solo sobre los expedientes del origen que coordina, Nivel significa solo sobre las evidencias del nivel que evalúa.

| Pantalla y acción | Coordinador ACR de origen | Coordinador ACR global | Responsable del ACR | Responsable de acción | Coordinador evaluador |
|---|---|---|---|---|---|
| P01 Consultar la bandeja | Origen | Sí | Propio | Propio | Nivel |
| P01 Exportar a Excel | Origen | Sí | Propio | Propio | Nivel |
| P03 Asignar o reasignar responsable | Origen | No | No | No | No |
| P03 Editar el Formato ACR | No | No | Propio | No | No |
| P03 Enviar propuesta | No | No | Propio | No | No |
| P03 Revisar propuesta (aprobar o devolver) | Origen, según RN-ACR-24 | No | No | No | No |
| P04 Agregar, editar o retirar acción | No | No | Propio | No | No |
| P04 Modificar designación de eficacia en ejecución (Calidad) | Origen, solo Calidad | No | No | No | No |
| P03 Aprobar con designación del verificador (Calidad) | Origen, solo Calidad, según RN-ACR-24 | No | No | No | No |
| P04 Solicitar reprogramación | No | No | Propio, si es responsable de la acción | Propio | No |
| P04 Evaluar reprogramación | Origen | No | No | No | No |
| P05 Cargar, enviar y subsanar evidencia | No | No | Propio, si es responsable de la acción | Propio | No |
| P05 Revisar evidencia (aprobar u observar) | No | No | No | No | Nivel |
| P05 Consultar evidencias y detalle | Origen | Sí | Propio | Propio | Nivel |
| P02 Consultar Mis pendientes | No | No | Propio | Propio | No |
| P02 Consultar Evidencias por revisar | No | No | No | No | Nivel |
| P06 Consultar historial e imprimir | Origen | Sí | Propio | Propio | Nivel |
| M13 Consultar notificaciones | Sí | Sí | Sí | Sí | Sí |

#### Designación del verificador de eficacia por estado (SIGTASA Calidad)

| Estado del expediente | Responsable del ACR asignado | Coordinador ACR de Calidad |
|---|---|---|
| Pendiente de asignación | No | No |
| En elaboración | No | No |
| Pendiente de aprobación | No | Sí, como parte de la aprobación |
| Observado | No | No |
| En ejecución | No | Sí, modifica con motivo |
| Cerrado | No | No, solo consulta |

El Coordinador ACR global y los coordinadores de otros orígenes no designan en ningún estado. [RN-ACR-25]


[HTML V14] [RN-ACR-28]

### 7.2.2 Visibilidad de datos por rol

| Dato | Coordinador ACR de origen | Coordinador ACR global | Responsable del ACR | Responsable de acción | Coordinador evaluador |
|---|---|---|---|---|---|
| Datos comunes del expediente | Sí (su origen) | Sí | Sí (asignados) | Sí (con plan aprobado) | Sí (con plan aprobado, su nivel) |
| Formato ACR completo | Sí | Sí | Sí | Sí, en solo lectura | Sí, en solo lectura |
| Plan de acción | Sí | Sí | Sí | Sí, todas las acciones del plan y sus indicadores, en solo lectura salvo sus propias acciones | Sí |
| Evidencias y sus versiones | Sí | Sí | Sí | Solo de sus acciones | Sí, las de su nivel |
| Historial | Sí | Sí | Sí | Sí | Sí |
| Indicadores de avance y adherencia | Sí | Sí | Sí | Sí | Sí |

El Responsable de acción ve todas las acciones del plan, con sus responsables y fechas, y los cuatro indicadores del plan completo, pero solo opera las acciones que tiene asignadas: "Ver evidencias" y "Solicitar reprogramación" aparecen solo en esas filas. No ve las evidencias de acciones de otras personas: el sistema filtra las evidencias de la pestaña Evidencias y las acciones de Mis pendientes a las asignadas. [HTML V14] [DEF. ANALISTA 04/12/2026]

### 7.2.3 Auditoría y convención de claves

- Toda tabla propia registra quién y cuándo creó y modificó cada registro, con las columnas del bloque de auditoría común (capítulo 6.3). [ESTÁNDAR DATOS NOVA §6.1]
- El historial del expediente conserva los hechos de negocio visibles al usuario; la auditoría técnica conserva el actor y la marca de tiempo.
- Las claves foráneas de negocio usan el nombre completo de la tabla referenciada más `_id`; las referencias a personas usan `int` con el nombre `*_id`, `*_por` según su función. [ESTÁNDAR DATOS NOVA §4.2]

### 7.2.4 Validaciones y constraints por nivel

#### A nivel de entidad

| Entidad | Validación | Regla |
|---|---|---|
| Expediente ACR | La pareja origen y referencia es única; la fecha límite no es anterior al gatillado; aprobador y fecha de aprobación se informan juntos | RN-ACR-IO-01, RN-ACR-IO-07, RN-ACR-22 |
| Análisis del problema | Las seis preguntas del 5W + 1H están completas para guardar; el fin de avería no es anterior al inicio | RN-ACR-05 |
| Relación de causa | No hay conexiones repetidas, consigo mismo ni cíclicas | RN-ACR-07 |
| Causa raíz | Una causa Verificada tiene sustento o evidencia | RN-ACR-12 |
| Acción | Al crear o editar, el compromiso es igual o posterior al inicio informado y no se limita por el expediente ni por la fecha actual. El inicio automático puede ser posterior; en SHO se exige inicio y tipo de control | RN-ACR-16, RN-ACR-SA-26 |
| Evidencia | La descripción no excede 1000 caracteres y tiene al menos un archivo | RN-ACR-SA-05 |
| Decisión sobre la evidencia | El comentario es obligatorio si se observa | RN-ACR-SA-10 |
| Reprogramación | La fecha propuesta es posterior a la vigente; una pendiente por acción | RN-ACR-SA-13 |
| Programación de eficacia | Un verificador y una fecha por expediente | RN-ACR-25 |

#### A nivel de dominio

| Dominio | Validación | Regla |
|---|---|---|
| BC01 | Solo se envía una propuesta completa y guardada; solo se aprueba una propuesta Pendiente de aprobación y por quien no es el responsable | RN-ACR-17, RN-ACR-18, RN-ACR-21 |
| BC02 | Una acción se completa solo con todas sus evidencias aprobadas; el evaluador no revisa sus propias acciones | RN-ACR-SA-02, RN-ACR-SA-09 |
| BC03 | Un caso derivado nunca duplica un expediente | RN-ACR-IO-01 |

#### A nivel de sistema

| Validación | Regla |
|---|---|
| El servidor valida perfil, origen y estado en cada operación | RT-05, RN-ACR-28 |
| Las fechas se guardan en UTC y se muestran en la hora de Lima | RN-ACR-IO-17 |
| Un expediente Cerrado no admite cambios | RN-ACR-26 |
| El historial no se modifica | RN-ACR-27 |
