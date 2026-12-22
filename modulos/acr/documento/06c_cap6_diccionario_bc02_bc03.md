#### cat_enfoques

- **Propósito:** dimensión transversal de consulta. Datos iniciales: 1 CALIDAD (Calidad); 2 MEDIO_AMBIENTE (Medio Ambiente); 3 SEGURIDAD_Y_SALUD (Seguridad y Salud). El valor nulo del expediente se muestra como Sin enfoque informado y no constituye una categoría. [DECISIÓN D-47]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | Identificadores fijos | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código contractual |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |
| es_activo | bit | No | No | No | Default 1 | Estado técnico |

- **Restricciones:** `PK_cat_enfoques (id)`; `UQ_cat_enfoques_codigo`; `CK_cat_enfoques_actualizacion`.

#### cat_estados_expediente

- **Propósito:** estados de flujo del expediente, separados del estado técnico. Datos iniciales: 1 assign Pendiente de asignación; 2 draft En elaboración; 3 review Pendiente de aprobación; 4 observed Observado; 5 running En ejecución; 6 closed Cerrado. [HTML V14] [ESTÁNDAR DATOS NOVA §8]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código técnico (assign, draft, review, observed, running, closed) |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |
| es_terminal | bit | No | No | No | Default 0 | Indica estado sin transiciones de salida |

- **Restricciones:** `PK_cat_estados_expediente (id)`; `UQ_cat_estados_expediente_codigo`; `CK_cat_estados_expediente_actualizacion`.

### 6.3.2 BC02 · Seguimiento de acciones

#### cat_tipos_accion

- **Propósito:** tipos de acción. Datos iniciales: 1 Correctiva; 2 Preventiva; 3 Mejoramiento. [HTML V14]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_tipos_accion (id)`; `UQ_cat_tipos_accion_codigo`; `CK_cat_tipos_accion_actualizacion`.

#### cat_plazos_accion

- **Propósito:** clasificación manual del plazo de la acción. Datos iniciales: 1 Corto; 2 Mediano; 3 Largo. No se calcula. [BITÁCORA TR-06]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_plazos_accion (id)`; `UQ_cat_plazos_accion_codigo`; `CK_cat_plazos_accion_actualizacion`.

#### cat_tipos_control_sho

- **Propósito:** tipos de control de SHO. Datos iniciales: 1 EPP; 2 Administrativo; 3 Ingeniería; 4 Sustitución; 5 Eliminación. [HTML V14]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_tipos_control_sho (id)`; `UQ_cat_tipos_control_sho_codigo`; `CK_cat_tipos_control_sho_actualizacion`.

#### cat_estados_evidencia

- **Propósito:** estados de la evidencia. Datos iniciales: 1 draft En preparación; 2 review Pendiente de revisión; 3 observed Observada; 4 approved Aprobada. [HTML V14] [DEF. ANALISTA 04/12/2026]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código técnico |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |

- **Restricciones:** `PK_cat_estados_evidencia (id)`; `UQ_cat_estados_evidencia_codigo`; `CK_cat_estados_evidencia_actualizacion`.

#### cat_estados_reprogramacion

- **Propósito:** estados de la solicitud de reprogramación. Datos iniciales: 1 pending; 2 approved; 3 rejected; 4 cancelled.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código técnico |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |

- **Restricciones:** `PK_cat_estados_reprogramacion (id)`; `UQ_cat_estados_reprogramacion_codigo`; `CK_cat_estados_reprogramacion_actualizacion`.

#### ms_acciones

- **Propósito:** acciones del plan. Equivalente AS-IS: tabla del plan de acción del formato ACR y acciones de cada origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | UK1 | No | FK a `ms_expedientes` | Expediente |
| numero_accion | smallint | No | UK1 | No | Consecutivo desde 1 | Número de acción en el expediente |
| causa_raiz_id | int | No | No | No | FK a `ms_causas_raiz` | Causa que trata |
| nombre | nvarchar(220) | No | No | No | No vacío | Descripción de la acción |
| plazo_accion_id | smallint | No | No | No | FK | Plazo de acción |
| tipo_accion_id | smallint | No | No | No | FK | Tipo de acción |
| tipo_control_sho_id | smallint | No | No | Sí | FK; obligatorio si el origen es SHO | Tipo de control |
| responsable_id | bigint | No | No | No | Referencia lógica a `seguridad.ms_usuario.id` | Responsable de la acción |
| fecha_inicio | date | No | No | Sí | Obligatoria en SHO; en el alta o edición de la acción, el inicio informado no supera el compromiso. El inicio automático usa la fecha de recepción en ACR, en hora de Lima, de la primera carga guardada íntegramente puede superarlo (RN-ACR-SA-26) | Fecha de inicio |
| fecha_compromiso | date | No | No | No | RN-ACR-16 al crear o editar; RN-ACR-SA-14 al aprobar una reprogramación | Fecha compromiso vigente |
| fecha_compromiso_original | date | No | No | Sí | Obligatorio desde la aprobación; no cambia después | Fecha compromiso original |
| es_finalizada | bit | No | No | No | Default 0 | Estado Finalizado; En proceso si es 0 |

- **Restricciones:** `PK_ms_acciones (id)`; `UQ_ms_acciones_expediente_id_numero_accion`; `FK_ms_acciones_ms_expedientes`; `FK_ms_acciones_ms_causas_raiz (causa_raiz_id, expediente_id)` a `ms_causas_raiz (id, expediente_id)`; `FK_ms_acciones_cat_plazos_accion`; `FK_ms_acciones_cat_tipos_accion`; `FK_ms_acciones_cat_tipos_control_sho`; `CK_ms_acciones_numero_accion (numero_accion >= 1)`; `CK_ms_acciones_actualizacion`. La comparación entre inicio y compromiso se valida al crear o editar el plan, no con una restricción de fila, porque no aplica al inicio automático (RN-ACR-16 y RN-ACR-SA-26).
- **Índices:** `IX_ms_acciones_responsable_id (responsable_id, es_finalizada)` para Mis pendientes; `IX_ms_acciones_causa_raiz_id (causa_raiz_id, expediente_id)`; `IX_ms_acciones_plazo_accion_id (plazo_accion_id)`; `IX_ms_acciones_tipo_accion_id (tipo_accion_id)`; `IX_ms_acciones_tipo_control_sho_id (tipo_control_sho_id)`.

#### ms_controles_sho

- **Propósito:** control vinculado al Registro de Controles de SHO.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| accion_id | int | No | Sí | No | FK a `ms_acciones`; solo origen SHO | Acción |
| codigo_control | nvarchar(60) | No | Sí | No | Formato `CTRL-<código ACR>-<n>` | Identificador del control |
| tipo_control_sho_id | smallint | No | No | No | FK | Tipo de control copiado de la acción |

- **Restricciones:** `PK_ms_controles_sho (id)`; `UQ_ms_controles_sho_accion_id`; `UQ_ms_controles_sho_codigo_control`; `FK_ms_controles_sho_ms_acciones`; `FK_ms_controles_sho_cat_tipos_control_sho`; `CK_ms_controles_sho_actualizacion`.
- **Índices:** `IX_ms_controles_sho_tipo_control_sho_id (tipo_control_sho_id)`.

#### ms_evidencias

- **Propósito:** evidencia de una acción. Equivalente AS-IS: evidencias del origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| accion_id | int | No | No | No | FK a `ms_acciones` | Acción |
| titulo | nvarchar(1004) | No | No | No | No vacío; generado según RN-ACR-SA-05 | Descripción inicial completa; en cargas múltiples agrega un espacio y el sufijo (n) |
| estado_evidencia_id | smallint | No | No | No | FK | Estado |
| nivel_actual | smallint | No | No | Sí | Solo si está Pendiente de revisión; posición del nivel | Nivel actual de revisión |

- **Restricciones:** `PK_ms_evidencias (id)`; `FK_ms_evidencias_ms_acciones`; `FK_ms_evidencias_cat_estados_evidencia`; `CK_ms_evidencias_nivel (nivel_actual IS NULL OR nivel_actual >= 1)`; `CK_ms_evidencias_nivel_estado (nivel_actual IS NULL OR estado_evidencia_id = 2)`; `CK_ms_evidencias_actualizacion`.
- **Índices:** `IX_ms_evidencias_accion_id (accion_id, estado_evidencia_id)`; `IX_ms_evidencias_estado_evidencia_id (estado_evidencia_id)`.

#### h_evidencias_versiones

- **Propósito:** versiones de una evidencia. Después del envío el servicio no permite modificar el archivo ni la descripción; solo actualiza el estado de la versión vigente conforme a la revisión. Las versiones anteriores conservan su último estado y sus decisiones. Conserva los cuatro campos de auditoría porque el estado puede cambiar durante el envío y la revisión (B-35, RN-ACR-SA-12).

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| evidencia_id | int | No | UK1 | No | FK a `ms_evidencias` | Evidencia |
| numero_version | smallint | No | UK1 | No | Consecutivo desde 1 | Número de versión |
| nombre_archivo | nvarchar(200) | No | No | No | No vacío | Archivo |
| descripcion | nvarchar(1000) | No | No | No | No vacío | Descripción |
| fecha_carga | date | No | No | No | Fecha de recepción en ACR en hora de Lima, registrada al confirmarse íntegramente la carga | Fecha de carga |
| fecha_envio | date | No | No | Sí | Nulo en preparación | Fecha de envío |
| estado_evidencia_id | smallint | No | No | No | FK | Estado de revisión de la versión; para una versión anterior, último estado registrado |

- **Restricciones:** `PK_h_evidencias_versiones (id)`; `UQ_h_evidencias_versiones_evidencia_id_numero_version`; `FK_h_evidencias_versiones_ms_evidencias`; `FK_h_evidencias_versiones_cat_estados_evidencia`; `CK_h_evidencias_versiones_numero_version (numero_version >= 1)`; `CK_h_evidencias_versiones_actualizacion`.
- **Índices:** `IX_h_evidencias_versiones_estado_evidencia_id (estado_evidencia_id)`.

#### cat_niveles_revision

- **Propósito:** nombres de los niveles de revisión. Datos iniciales: 1 Local; 2 Corporativa; 3 Higiene Ocupacional. [HTML V14] [DEF. ANALISTA 04/12/2026]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_niveles_revision (id)`; `UQ_cat_niveles_revision_codigo`; `CK_cat_niveles_revision_actualizacion`.

#### h_evidencias_decisiones

- **Propósito:** decisiones de los evaluadores sobre una versión.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| evidencia_version_id | bigint | No | No | No | FK a `h_evidencias_versiones` | Versión |
| nivel_revision_id | smallint | No | No | No | FK | Nivel en que se decide |
| decision_evidencia | nvarchar(20) | No | No | No | `CK`: `APROBADA` (Aprobada), `OBSERVADA` (Observada) | Decisión |
| evaluador_id | bigint | No | No | No | Distinto del responsable de la acción | Evaluador |
| fecha_decision | date | No | No | No | | Fecha |
| comentario | nvarchar(600) | No | No | Sí | Obligatorio si Observada | Comentario |

- **Restricciones:** `PK_h_evidencias_decisiones (id)`; `FK_h_evidencias_decisiones_h_evidencias_versiones`; `FK_h_evidencias_decisiones_cat_niveles_revision`; `CK_h_evidencias_decisiones_decision_evidencia`; `CK_h_evidencias_decisiones_comentario (decision_evidencia <> 'OBSERVADA' OR comentario IS NOT NULL)`.
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.
- **Índices:** `UQ_h_evidencias_decisiones_version_nivel (evidencia_version_id, nivel_revision_id)`; `IX_h_evidencias_decisiones_evidencia_version_id (evidencia_version_id, id)`; `IX_h_evidencias_decisiones_nivel_revision_id (nivel_revision_id)`.

#### h_reprogramaciones

- **Propósito:** solicitudes de reprogramación y sus decisiones. Conserva los cuatro campos de auditoría porque la solicitud pendiente cambia de estado al decidirse (B-35).

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| accion_id | int | No | No | No | FK a `ms_acciones` | Acción |
| estado_reprogramacion_id | smallint | No | No | No | FK | Estado |
| fecha_vigente_previa | date | No | No | No | | Fecha vigente al solicitar |
| fecha_propuesta | date | No | No | No | Posterior a la fecha vigente previa | Fecha propuesta |
| motivo | nvarchar(600) | No | No | No | No vacío | Motivo y sustento |
| nombre_archivo_sustento | nvarchar(200) | No | No | Sí | | Nombre visible del adjunto; no sustituye la referencia recuperable vinculada a la solicitud, cuya persistencia y tipo se homologan en B-71 |
| solicitante_id | bigint | No | No | No | Referencia lógica a `seguridad.ms_usuario.id` | Solicitante |
| fecha_solicitud | date | No | No | No | | Fecha de solicitud |
| evaluador_id | bigint | No | No | Sí | Obligatorio al aprobar o rechazar; distinto del solicitante | Evaluador |
| fecha_decision | date | No | No | Sí | Obligatoria al aprobar o rechazar | Fecha de decisión |
| fecha_aprobada | date | No | No | Sí | Obligatoria solo si se aprueba, posterior a la vigente previa; nula en otros estados | Fecha aprobada |
| comentario_decision | nvarchar(600) | No | No | Sí | Obligatorio al decidir | Comentario |

- **Restricciones:** `PK_h_reprogramaciones (id)`; `FK_h_reprogramaciones_ms_acciones`; `FK_h_reprogramaciones_cat_estados_reprogramacion`; `CK_h_reprogramaciones_fechas (fecha_propuesta > fecha_vigente_previa)`; `CK_h_reprogramaciones_fecha_aprobada (fecha_aprobada IS NULL OR fecha_aprobada > fecha_vigente_previa)`; `CK_h_reprogramaciones_comentario (estado_reprogramacion_id NOT IN (2, 3) OR comentario_decision IS NOT NULL)`; `CK_h_reprogramaciones_actualizacion`. La unicidad de una solicitud pendiente por acción se declara como índice único filtrado: `UQ_h_reprogramaciones_accion_id_pendiente (accion_id) WHERE estado_reprogramacion_id = 1`.
- **Índices:** `IX_h_reprogramaciones_accion_id (accion_id)`; `IX_h_reprogramaciones_estado_reprogramacion_id (estado_reprogramacion_id)`.
- **Validaciones de fila adicionales (D-107):** `CK_h_reprogramaciones_datos_decision`, `CK_h_reprogramaciones_fecha_segun_estado` y `CK_h_reprogramaciones_evaluador_distinto` aplican las condiciones de la tabla. El servidor conserva los controles de autorización y estado del expediente.

### 6.3.3 BC03 · Integración con orígenes

#### cat_origenes

- **Propósito:** sistemas de origen y sus parámetros. Datos iniciales: 1 SIGTASA SSOMA, plazo de 5 días hábiles; 2 SIGTASA Calidad, 15 días calendario con corte a las 17:00; 3 SIGTASA Auditorías, 15 días calendario; 4 SHO, 7 días calendario; solo SIGTASA Calidad con eficacia designada desde el módulo; solo SHO genera control. [HTML V14] [DEF. ANALISTA 04/12/2026]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | Sí | No | | Nombre del sistema de origen |
| plazo_elaboracion_dias | smallint | No | No | No | Mayor que 0 | Plazo de elaboración |
| es_plazo_habil | bit | No | No | No | Default 0 | Días hábiles si es 1, calendario si es 0 |
| hora_corte_plazo | time(0) | No | No | Sí | Nulo si el origen no tiene corte; 17:00 en SIGTASA Calidad | Hora de corte del plazo en la hora de Lima |
| es_eficacia_designada_en_modulo | bit | No | No | No | Default 0 | Designa verificador desde el módulo |
| es_genera_control_origen | bit | No | No | No | Default 0 | Genera control al aprobar |
| es_activo | bit | No | No | No | Default 1 | Estado técnico |

- **Restricciones:** `PK_cat_origenes (id)`; `UQ_cat_origenes_codigo`; `UQ_cat_origenes_nombre`; `CK_cat_origenes_plazo (plazo_elaboracion_dias > 0)`; `CK_cat_origenes_actualizacion`.

#### config_origenes_niveles_revision

- **Propósito:** niveles de revisión por origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| origen_id | smallint | No | UK1 | No | FK a `cat_origenes` | Origen |
| nivel_revision_id | smallint | No | No | No | FK a `cat_niveles_revision` | Nivel |
| orden | smallint | No | UK1 | No | Consecutivo desde 1 | Posición |

- **Invariante:** todo origen activo tiene al menos un nivel; se valida en la aplicación porque cruza dos tablas (RN-ACR-SA-07).
- **Datos iniciales:** SIGTASA SSOMA, 1 Local y 2 Corporativa; SIGTASA Calidad, 1 Local y 2 Corporativa; SIGTASA Auditorías, 1 Local y 2 Corporativa; SHO, 1 Higiene Ocupacional.
- **Restricciones:** `PK_config_origenes_niveles_revision (id)`; `UQ_config_origenes_niveles_revision_origen_id_orden`; `UQ_config_origenes_niveles_revision_origen_nivel (origen_id, nivel_revision_id)`; `FK_config_origenes_niveles_revision_cat_origenes`; `FK_config_origenes_niveles_revision_cat_niveles_revision`; `CK_config_origenes_niveles_revision_orden (orden >= 1)`; `CK_config_origenes_niveles_revision_actualizacion`.
- **Índices:** `IX_config_origenes_niveles_revision_nivel_revision_id (nivel_revision_id)`.

#### h_casos_recibidos

- **Propósito:** registrar recepciones que crean un expediente o se vinculan con uno existente. `expediente_id` es obligatorio; un rechazo que no crea ni vincula un expediente no se persiste en esta tabla. El proceso de recepción escribe con su cuenta de servicio (B-31).
- **Datos personales:** `contenido_recibido` incluye el reportante (B-33).

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| origen_id | smallint | No | No | No | FK a `cat_origenes` | Origen |
| referencia_origen | nvarchar(60) | No | No | No | | Referencia recibida |
| expediente_id | int | No | No | No | FK a `ms_expedientes` | Expediente creado o vinculado |
| resultado_recepcion | nvarchar(30) | No | No | No | `CK`: `EXPEDIENTE_CREADO` (Expediente creado), `YA_VINCULADO` (Ya vinculado) | Resultado de la recepción |
| contenido_recibido | nvarchar(max) | No | No | No | JSON válido, `CK_h_casos_recibidos_contenido_json`; el servidor comprueba la estructura del contrato | Contrato recibido |
| recibido_el | datetime2(3) | No | No | No | UTC | Fecha y hora de recepción |

- **Restricciones:** `PK_h_casos_recibidos (id)`; `FK_h_casos_recibidos_cat_origenes`; `FK_h_casos_recibidos_ms_expedientes`; `CK_h_casos_recibidos_resultado_recepcion`.
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.
- **Índices:** `IX_h_casos_recibidos_origen_id_referencia_origen (origen_id, referencia_origen)`; `IX_h_casos_recibidos_expediente_id (expediente_id)`.

#### h_retornos_origen

- **Propósito:** retorno del resultado al origen: uno por tipo, al cerrar el expediente y, en SIGTASA Calidad, también al aprobar el plan.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| expediente_id | int | No | UK1 | No | FK a `ms_expedientes` | Expediente |
| tipo_retorno | nvarchar(60) | No | UK1 | No | `CK`: `PAC_COMPLETADO` (PAC completado), `PLAN_APROBADO_CON_VERIFICADOR` (Plan aprobado con verificador), `PLAN_COMPLETADO_CON_VERIFICADOR` (Plan completado con verificador), `RESULTADO_DE_CIERRE_DISPONIBLE` (Resultado de cierre disponible), `RESULTADO_VINCULADO_AL_EVENTO` (Resultado vinculado al evento) | Tipo de retorno |
| verificador_id | bigint | No | No | Sí | Obligatorio en los dos tipos de retorno con verificador, exclusivos de Calidad | Verificador comunicado |
| fecha_eficacia | date | No | No | Sí | Obligatoria en los dos tipos de retorno con verificador, exclusivos de Calidad | Fecha de eficacia comunicada |
| resultado_envio | nvarchar(30) | No | No | No | `CK`: `SIMULADO` (Simulado) | Resultado del envío; otros valores se definen al conectar el origen |
| retornado_el | datetime2(3) | No | No | No | UTC | Fecha y hora del retorno |

- **Restricciones:** `PK_h_retornos_origen (id)`; `UQ_h_retornos_origen_expediente_id_tipo_retorno`; `FK_h_retornos_origen_ms_expedientes`; `CK_h_retornos_origen_tipo_retorno`; `CK_h_retornos_origen_resultado_envio`; `CK_h_retornos_origen_actualizacion`.
- **Origen funcional:** se obtiene del expediente. La ruta de SIGTASA SSOMA sigue pasando por SIGTASA Auditorías (RN-ACR-IO-12, D-105).
- **Datos de eficacia:** `CK_h_retornos_origen_datos_eficacia` exige verificador y fecha de eficacia en ambos tipos de retorno con verificador (RN-ACR-IO-09 y RN-ACR-IO-21; D-107).
- **Auditoría:** conserva los cuatro campos porque el resultado del envío cambia cuando se conecta el origen (B-35). El proceso de retorno escribe con su cuenta de servicio (B-31).

### 6.3.4 Vistas de consulta propuestas

Para calcular el vencimiento se usan la fecha de gatillado y los parámetros de plazo conservados en el expediente. En Calidad la hora de corte del origen interviene al fijar esa fecha base, no al recalcular el vencimiento de expedientes existentes (RN-ACR-IO-07). En esta entrega el calendario hábil cuenta de lunes a viernes sin descontar feriados (B-38).

Las vistas calculan los indicadores y no almacenan datos derivados. [ESTÁNDAR DATOS NOVA §3]

| Vista | Qué devuelve | Reglas |
|---|---|---|
| vw_progreso_acciones | Por acción: progreso (Plan por aprobar, Pendiente de evidencia, Pendiente de envío, En revisión, Evidencia observada, Completada), fecha de cumplimiento, estado de plazo y días de retraso | RN-ACR-SA-01, RN-ACR-SA-17, RN-ACR-SA-18, RN-ACR-SA-20 |
| vw_indicadores_plan | Por expediente: avance, adherencia al corte para abiertos o final para Cerrados, total de acciones del plan aprobado, acciones completadas, acciones exigibles al corte, acciones exigibles cumplidas en plazo al corte, pendientes vencidas, pendientes dentro del plazo, completadas fuera de plazo y retraso acumulado | RN-ACR-SA-16, RN-ACR-SA-19, RN-ACR-SA-20 |
| vw_bandeja | Por expediente: datos de la bandeja, enfoque, unidad, área, fecha de gatillado, fecha límite (fecha de gatillado más plazo de elaboración, en días calendario o hábiles), estado del plazo de presentación, avance y adherencia por expediente según su estado, tomada de `vw_indicadores_plan` | RN-ACR-20, RN-ACR-28, RN-ACR-SA-19 |
| vw_indicadores_origen | Por origen, enfoque y período de gatillado, aplicando el ámbito y filtros de consulta: presentados en plazo, avance consolidado, adherencia consolidada sobre las acciones exigibles al corte sin distinguir el estado del expediente, tiempo promedio hasta el cierre y porcentaje de acciones con evidencia aprobada. Para la adherencia consolidada se considera también el recuento de acciones exigibles completadas sin fecha efectiva de cumplimiento | RN-ACR-SA-27 |
| vw_pendientes_responsable | Por acción asignada: datos de Mis pendientes | RN-ACR-SA-23 |
| vw_evidencias_por_revisar | Por evidencia Pendiente de revisión: nivel actual y evaluadores habilitados | RN-ACR-SA-09 |

Las vistas usan la fecha de corte de la hora de Lima: la fecha UTC del servidor se convierte con la zona `SA Pacific Standard Time`. [DEF. ANALISTA 03/12/2026]

### 6.3.5 Referencias externas (REF)

| Referencia | Propietario | Tipo | Uso | Estado del contrato |
|---|---|---|---|---|
| seguridad.ms_usuario.id | Seguridad NOVA | bigint | Responsables, evaluadores, verificadores, integrantes, auditoría y actor de los procesos automáticos (cuenta de servicio) | Referencia lógica; no se despliega la tabla ni se crea FK física. Las cuentas de servicio las publica Seguridad (B-31) |
| `ms_unidades_operativas.id` | Maestro compartido de tablas generales | bigint | Identificador de la unidad operativa y nombre histórico del expediente | Referencia lógica; se valida en la recepción y no se crea clave foránea física (D-100, B-91) |
| Área, equipo y código SAP del equipo | Configuraciones y MDM | Texto | Valores informados por el origen | Sin referencia por identificador; por homologar con MDM (B-32) |
| Directorio de personas (nombre y cargo) | Directorio corporativo | Texto | Búsqueda de responsables e integrantes | Consumo por contrato; sin tabla propia |
| Hallazgo, SAC y PAC | SIGTASA Auditorías y SIGTASA Calidad | Texto | Referencia de origen | Referencia lógica por identificador |
| Evento de incidente o accidente | SIGTASA SSOMA | Texto | Vínculo del resultado | Referencia lógica por identificador |
| Monitoreo y registro de controles | SHO | Texto | Contexto y control vinculado | Referencia lógica por identificador |

[ESTÁNDAR DATOS NOVA §9]

### 6.3.6 Conteo del modelo

| Naturaleza | Tablas |
|---|---|
| Catálogos (`cat_`) | 11: origenes, enfoques, estados_expediente, estados_validacion_causa, medidas_cero_fallas, tipos_accion, plazos_accion, tipos_control_sho, estados_evidencia, estados_reprogramacion, niveles_revision |
| Maestras y registros (`ms_`) | 10: expedientes, analisis, contextos_origen, causas_nodos, causas_raiz, documentos, programaciones_eficacia, acciones, controles_sho, evidencias |
| Configuración (`config_`) | 4: analisis_integrantes, causas_relaciones, causas_medidas, origenes_niveles_revision |
| Históricos (`h_`) | 10: asignaciones, envios_propuestas, decisiones_propuestas, programaciones_eficacia_cambios, eventos_expediente, casos_recibidos, retornos_origen, evidencias_versiones, evidencias_decisiones, reprogramaciones |
| Total | 35 tablas |
