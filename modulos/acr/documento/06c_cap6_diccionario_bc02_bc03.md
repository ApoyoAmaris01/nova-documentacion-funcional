#### cat_acr_estados_expediente

- **Propósito:** estados de flujo del expediente, separados del estado técnico. Datos iniciales: 1 assign Pendiente de asignación; 2 draft En elaboración; 3 review Pendiente de aprobación; 4 observed Observado; 5 running En ejecución; 6 closed Cerrado. [HTML V14] [ESTÁNDAR DATOS NOVA §8]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código técnico (assign, draft, review, observed, running, closed) |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |
| es_terminal | bit | No | No | No | Default 0 | Indica estado sin transiciones de salida |

- **Restricciones:** `PK_cat_acr_estados_expediente (id)`; `UQ_cat_acr_estados_expediente_codigo`; `CK_cat_acr_estados_expediente_actualizacion`.

### 6.3.2 BC02 · Seguimiento de acciones

#### cat_acr_tipos_accion

- **Propósito:** tipos de acción. Datos iniciales: 1 Correctiva; 2 Preventiva; 3 Mejoramiento. [HTML V14]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_acr_tipos_accion (id)`; `UQ_cat_acr_tipos_accion_codigo`; `CK_cat_acr_tipos_accion_actualizacion`.

#### cat_acr_plazos_accion

- **Propósito:** clasificación manual del plazo de la acción. Datos iniciales: 1 Corto; 2 Mediano; 3 Largo. No se calcula. [BITÁCORA TR-06]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_acr_plazos_accion (id)`; `UQ_cat_acr_plazos_accion_codigo`; `CK_cat_acr_plazos_accion_actualizacion`.

#### cat_acr_tipos_control_sho

- **Propósito:** tipos de control de SHO. Datos iniciales: 1 EPP; 2 Administrativo; 3 Ingeniería; 4 Sustitución; 5 Eliminación. [HTML V14]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_acr_tipos_control_sho (id)`; `UQ_cat_acr_tipos_control_sho_codigo`; `CK_cat_acr_tipos_control_sho_actualizacion`.

#### cat_acr_estados_evidencia

- **Propósito:** estados de la evidencia. Datos iniciales: 1 draft En preparación; 2 review Pendiente de revisión; 3 observed Observada; 4 approved Aprobada; 5 presented Presentada. [HTML V14]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código técnico |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |

- **Restricciones:** `PK_cat_acr_estados_evidencia (id)`; `UQ_cat_acr_estados_evidencia_codigo`; `CK_cat_acr_estados_evidencia_actualizacion`.

#### cat_acr_estados_reprogramacion

- **Propósito:** estados de la solicitud de reprogramación. Datos iniciales: 1 pending; 2 approved; 3 rejected; 4 cancelled.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código técnico |
| nombre | nvarchar(100) | No | No | No | | Nombre visible |

- **Restricciones:** `PK_cat_acr_estados_reprogramacion (id)`; `UQ_cat_acr_estados_reprogramacion_codigo`; `CK_cat_acr_estados_reprogramacion_actualizacion`.

#### ms_acr_acciones

- **Propósito:** acciones del plan. Equivalente AS-IS: tabla del plan de acción del formato ACR y acciones de cada origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | UK1 | No | FK a `ms_acr_expedientes` | Expediente |
| numero_accion | smallint | No | UK1 | No | Consecutivo desde 1 | Número de acción en el expediente |
| ms_acr_causas_raiz_id | bigint | No | No | No | FK a `ms_acr_causas_raiz` | Causa que trata |
| nombre | nvarchar(220) | No | No | No | No vacío | Descripción de la acción |
| cat_acr_plazos_accion_id | smallint | No | No | No | FK | Plazo de acción |
| cat_acr_tipos_accion_id | smallint | No | No | No | FK | Tipo de acción |
| cat_acr_tipos_control_sho_id | smallint | No | No | Sí | FK; obligatorio si el origen es SHO | Tipo de control |
| responsable_id | int | No | No | No | Referencia lógica a `ms_usuarios.id` | Responsable de la acción |
| fecha_inicio | date | No | No | Sí | Obligatoria si el origen es SHO; menor o igual a la fecha compromiso cuando existe; se completa con la fecha de la primera carga de evidencia | Fecha de inicio |
| fecha_compromiso | date | No | No | No | | Fecha compromiso vigente |
| fecha_compromiso_original | date | No | No | Sí | Obligatorio desde la aprobación; no cambia después | Fecha compromiso original |
| es_finalizada | bit | No | No | No | Default 0 | Estado Finalizado; En proceso si es 0 |

- **Restricciones:** `PK_ms_acr_acciones (id)`; `UQ_ms_acr_acciones_ms_acr_expedientes_id_numero_accion`; `FK_ms_acr_acciones_ms_acr_expedientes`; `FK_ms_acr_acciones_ms_acr_causas_raiz`; `FK_ms_acr_acciones_cat_acr_plazos_accion`; `FK_ms_acr_acciones_cat_acr_tipos_accion`; `FK_ms_acr_acciones_cat_acr_tipos_control_sho`; `CK_ms_acr_acciones_fechas (fecha_inicio IS NULL OR fecha_inicio <= fecha_compromiso)`; `CK_ms_acr_acciones_actualizacion`.
- **Índices:** `IX_ms_acr_acciones_responsable_id (responsable_id, es_finalizada)` para Mis pendientes; `IX_ms_acr_acciones_ms_acr_causas_raiz_id (ms_acr_causas_raiz_id)`.

#### ms_acr_controles_sho

- **Propósito:** control vinculado al Registro de Controles de SHO.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_acciones_id | bigint | No | Sí | No | FK a `ms_acr_acciones`; solo origen SHO | Acción |
| codigo_control | nvarchar(60) | No | Sí | No | Formato `CTRL-<código ACR>-<n>` | Identificador del control |
| cat_acr_tipos_control_sho_id | smallint | No | No | No | FK | Tipo de control copiado de la acción |

- **Restricciones:** `PK_ms_acr_controles_sho (id)`; `UQ_ms_acr_controles_sho_ms_acr_acciones_id`; `UQ_ms_acr_controles_sho_codigo_control`; `FK_ms_acr_controles_sho_ms_acr_acciones`; `FK_ms_acr_controles_sho_cat_acr_tipos_control_sho`; `CK_ms_acr_controles_sho_actualizacion`.

#### ms_acr_evidencias

- **Propósito:** evidencia de una acción. Equivalente AS-IS: evidencias del origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_acciones_id | bigint | No | No | No | FK a `ms_acr_acciones` | Acción |
| titulo | nvarchar(1000) | No | No | No | No vacío | Descripción de la evidencia |
| cat_acr_estados_evidencia_id | smallint | No | No | No | FK | Estado |
| nivel_actual | smallint | No | No | Sí | Solo si está Pendiente de revisión; posición del nivel | Nivel actual de revisión |

- **Restricciones:** `PK_ms_acr_evidencias (id)`; `FK_ms_acr_evidencias_ms_acr_acciones`; `FK_ms_acr_evidencias_cat_acr_estados_evidencia`; `CK_ms_acr_evidencias_nivel (nivel_actual IS NULL OR nivel_actual >= 1)`; `CK_ms_acr_evidencias_actualizacion`.
- **Índices:** `IX_ms_acr_evidencias_ms_acr_acciones_id (ms_acr_acciones_id, cat_acr_estados_evidencia_id)`.

#### h_acr_evidencias_versiones

- **Propósito:** versiones de una evidencia. Inmutable una vez enviada.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_evidencias_id | bigint | No | UK1 | No | FK a `ms_acr_evidencias` | Evidencia |
| numero_version | smallint | No | UK1 | No | Consecutivo desde 1 | Número de versión |
| nombre_archivo | nvarchar(200) | No | No | No | No vacío | Archivo |
| descripcion | nvarchar(1000) | No | No | No | No vacío | Descripción |
| fecha_carga | date | No | No | No | | Fecha de carga |
| fecha_envio | date | No | No | Sí | Nulo en preparación | Fecha de envío |
| cat_acr_estados_evidencia_id | smallint | No | No | No | FK | Estado de la versión |

- **Restricciones:** `PK_h_acr_evidencias_versiones (id)`; `UQ_h_acr_evidencias_versiones_ms_acr_evidencias_id_numero_version`; `FK_h_acr_evidencias_versiones_ms_acr_evidencias`; `FK_h_acr_evidencias_versiones_cat_acr_estados_evidencia`; `CK_h_acr_evidencias_versiones_actualizacion`.

#### cat_acr_niveles_revision

- **Propósito:** nombres de los niveles de revisión. Datos iniciales: 1 Local; 2 Corporativa; 3 Revisión SSOMA; 4 Higiene Ocupacional. [HTML V14]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Restricciones:** `PK_cat_acr_niveles_revision (id)`; `UQ_cat_acr_niveles_revision_codigo`; `CK_cat_acr_niveles_revision_actualizacion`.

#### h_acr_evidencias_decisiones

- **Propósito:** decisiones de los evaluadores sobre una versión.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| h_acr_evidencias_versiones_id | bigint | No | No | No | FK a `h_acr_evidencias_versiones` | Versión |
| cat_acr_niveles_revision_id | smallint | No | No | No | FK | Nivel en que se decide |
| ind_decision | nvarchar(20) | No | No | No | `CK`: Aprobada, Observada | Decisión |
| evaluador_id | int | No | No | No | Distinto del responsable de la acción | Evaluador |
| fecha | date | No | No | No | | Fecha |
| comentario | nvarchar(600) | No | No | Sí | Obligatorio si Observada | Comentario |

- **Restricciones:** `PK_h_acr_evidencias_decisiones (id)`; `FK_h_acr_evidencias_decisiones_h_acr_evidencias_versiones`; `FK_h_acr_evidencias_decisiones_cat_acr_niveles_revision`; `CK_h_acr_evidencias_decisiones_decision`; `CK_h_acr_evidencias_decisiones_comentario (ind_decision <> 'Observada' OR comentario IS NOT NULL)`; `CK_h_acr_evidencias_decisiones_actualizacion`.
- **Índices:** `IX_h_acr_evidencias_decisiones_h_acr_evidencias_versiones_id (h_acr_evidencias_versiones_id, id)`.

#### h_acr_reprogramaciones

- **Propósito:** solicitudes de reprogramación y sus decisiones.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_acciones_id | bigint | No | No | No | FK a `ms_acr_acciones` | Acción |
| cat_acr_estados_reprogramacion_id | smallint | No | No | No | FK | Estado |
| fecha_vigente_previa | date | No | No | No | | Fecha vigente al solicitar |
| fecha_propuesta | date | No | No | No | Posterior a la fecha vigente previa | Fecha propuesta |
| motivo | nvarchar(600) | No | No | No | No vacío | Motivo y sustento |
| nombre_archivo_sustento | nvarchar(200) | No | No | Sí | | Archivo de sustento |
| solicitante_id | int | No | No | No | Referencia lógica a `ms_usuarios.id` | Solicitante |
| fecha_solicitud | date | No | No | No | | Fecha de solicitud |
| evaluador_id | int | No | No | Sí | Distinto del solicitante | Evaluador |
| fecha_decision | date | No | No | Sí | | Fecha de decisión |
| fecha_aprobada | date | No | No | Sí | Posterior a la vigente previa si se aprueba | Fecha aprobada |
| comentario_decision | nvarchar(600) | No | No | Sí | Obligatorio al decidir | Comentario |

- **Restricciones:** `PK_h_acr_reprogramaciones (id)`; `FK_h_acr_reprogramaciones_ms_acr_acciones`; `FK_h_acr_reprogramaciones_cat_acr_estados_reprogramacion`; `CK_h_acr_reprogramaciones_fechas (fecha_propuesta > fecha_vigente_previa)`; `CK_h_acr_reprogramaciones_actualizacion`. La unicidad de una solicitud pendiente por acción se declara como índice único filtrado: `UQ_h_acr_reprogramaciones_ms_acr_acciones_id_pendiente (ms_acr_acciones_id) WHERE cat_acr_estados_reprogramacion_id = 1`.

### 6.3.3 BC03 · Integración con orígenes

#### cat_acr_origenes

- **Propósito:** sistemas de origen y sus parámetros. Datos iniciales: 1 SIGTASA SSOMA; 2 SIGTASA Calidad; 3 SIGTASA Auditorías; 4 SHO, cada uno con plazo de 7 días; solo SIGTASA Calidad con eficacia designada desde el módulo; solo SHO genera control. [HTML V14] [DEF. ANALISTA 03/12/2026]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | Sí | No | | Nombre del sistema de origen |
| plazo_elaboracion_dias | smallint | No | No | No | Mayor que 0 | Plazo de elaboración |
| es_eficacia_designada_en_modulo | bit | No | No | No | Default 0 | Designa verificador desde el módulo |
| es_genera_control_origen | bit | No | No | No | Default 0 | Genera control al aprobar |
| es_activo | bit | No | No | No | Default 1 | Estado técnico |

- **Restricciones:** `PK_cat_acr_origenes (id)`; `UQ_cat_acr_origenes_codigo`; `UQ_cat_acr_origenes_nombre`; `CK_cat_acr_origenes_plazo (plazo_elaboracion_dias > 0)`; `CK_cat_acr_origenes_actualizacion`.

#### config_acr_origenes_niveles_revision

- **Propósito:** niveles de revisión por origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| cat_acr_origenes_id | smallint | No | UK1 | No | FK a `cat_acr_origenes` | Origen |
| cat_acr_niveles_revision_id | smallint | No | No | No | FK a `cat_acr_niveles_revision` | Nivel |
| orden | smallint | No | UK1 | No | Consecutivo desde 1 | Posición |

- **Datos iniciales:** SIGTASA SSOMA, 1 Revisión SSOMA; SIGTASA Calidad, 1 Local y 2 Corporativa; SIGTASA Auditorías, 1 Local y 2 Corporativa; SHO, 1 Higiene Ocupacional.
- **Restricciones:** `PK_config_acr_origenes_niveles_revision (id)`; `UQ_config_acr_origenes_niveles_revision_cat_acr_origenes_id_orden`; `FK_config_acr_origenes_niveles_revision_cat_acr_origenes`; `FK_config_acr_origenes_niveles_revision_cat_acr_niveles_revision`; `CK_config_acr_origenes_niveles_revision_actualizacion`.

#### h_acr_casos_recibidos

- **Propósito:** cada recepción de un caso derivado.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| cat_acr_origenes_id | smallint | No | No | No | FK a `cat_acr_origenes` | Origen |
| referencia_origen | nvarchar(60) | No | No | No | | Referencia recibida |
| ms_acr_expedientes_id | bigint | No | No | No | FK a `ms_acr_expedientes` | Expediente creado o vinculado |
| ind_resultado | nvarchar(30) | No | No | No | `CK`: Expediente creado, Ya vinculado | Resultado |
| contenido_recibido | nvarchar(max) | No | No | No | Formato JSON del contrato | Contrato recibido |
| recibido_el | datetime2(3) | No | No | No | UTC | Fecha y hora de recepción |

- **Restricciones:** `PK_h_acr_casos_recibidos (id)`; `FK_h_acr_casos_recibidos_cat_acr_origenes`; `FK_h_acr_casos_recibidos_ms_acr_expedientes`; `CK_h_acr_casos_recibidos_resultado`; `CK_h_acr_casos_recibidos_actualizacion`.
- **Índices:** `IX_h_acr_casos_recibidos_cat_acr_origenes_id_referencia_origen (cat_acr_origenes_id, referencia_origen)`.

#### h_acr_retornos_origen

- **Propósito:** retorno del resultado al origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | Sí | No | FK a `ms_acr_expedientes` | Expediente |
| cat_acr_origenes_id | smallint | No | No | No | FK a `cat_acr_origenes` | Origen |
| ind_tipo_retorno | nvarchar(60) | No | No | No | `CK`: PAC completado, Plan completado con verificador, Resultado de cierre disponible, Resultado vinculado al evento | Tipo de retorno |
| verificador_id | int | No | No | Sí | Solo Calidad | Verificador comunicado |
| fecha_eficacia | date | No | No | Sí | Solo Calidad | Fecha de eficacia comunicada |
| ind_resultado_envio | nvarchar(30) | No | No | No | `CK`: Simulado | Resultado del envío; otros valores se definen al conectar el origen |
| retornado_el | datetime2(3) | No | No | No | UTC | Fecha y hora del retorno |

- **Restricciones:** `PK_h_acr_retornos_origen (id)`; `UQ_h_acr_retornos_origen_ms_acr_expedientes_id`; `FK_h_acr_retornos_origen_ms_acr_expedientes`; `FK_h_acr_retornos_origen_cat_acr_origenes`; `CK_h_acr_retornos_origen_tipo`; `CK_h_acr_retornos_origen_actualizacion`.

### 6.3.4 Vistas de consulta propuestas

Las vistas calculan los indicadores y no almacenan datos derivados. [ESTÁNDAR DATOS NOVA §3]

| Vista | Qué devuelve | Reglas |
|---|---|---|
| vw_acr_progreso_acciones | Por acción: progreso (Plan por aprobar, Pendiente de evidencia, Pendiente de envío, En revisión, Evidencia observada, Completada), fecha de cumplimiento, estado de plazo y días de retraso | RN-ACR-SA-01, RN-ACR-SA-17, RN-ACR-SA-18, RN-ACR-SA-20 |
| vw_acr_indicadores_plan | Por expediente: avance, adherencia, pendientes vencidas, pendientes dentro del plazo, completadas fuera de plazo y retraso acumulado | RN-ACR-SA-16, RN-ACR-SA-19, RN-ACR-SA-20 |
| vw_acr_bandeja | Por expediente: datos de la bandeja, estado del plazo de presentación, avance y adherencia | RN-ACR-20, RN-ACR-28 |
| vw_acr_indicadores_origen | Por origen y período de gatillado: presentados en plazo, avance consolidado, adherencia consolidada, tiempo promedio hasta el cierre y porcentaje de acciones con evidencia aprobada | RN-ACR-SA-27 |
| vw_acr_pendientes_responsable | Por acción asignada: datos de Mis pendientes | RN-ACR-SA-23 |
| vw_acr_evidencias_por_revisar | Por evidencia Pendiente de revisión: nivel actual y evaluadores habilitados | RN-ACR-SA-09 |

Las vistas usan la fecha de corte de la hora de Lima: la fecha UTC del servidor se convierte con la zona `SA Pacific Standard Time`. [DEF. ANALISTA 03/12/2026]

### 6.3.5 Referencias externas (REF)

| Referencia | Propietario | Tipo | Uso | Estado del contrato |
|---|---|---|---|---|
| ms_usuarios.id | Seguridad NOVA | int | Responsables, evaluadores, verificadores, integrantes y auditoría | Referencia lógica; no se despliega la tabla ni se crea FK física |
| Directorio de personas (nombre y cargo) | Directorio corporativo | Texto | Búsqueda de responsables e integrantes | Consumo por contrato; sin tabla propia |
| Hallazgo, SAC y PAC | SIGTASA Auditorías y SIGTASA Calidad | Texto | Referencia de origen | Referencia lógica por identificador |
| Evento de incidente o accidente | SIGTASA SSOMA | Texto | Vínculo del resultado | Referencia lógica por identificador |
| Monitoreo y registro de controles | SHO | Texto | Contexto y control vinculado | Referencia lógica por identificador |

[ESTÁNDAR DATOS NOVA §9]

### 6.3.6 Conteo del modelo

| Naturaleza | Tablas |
|---|---|
| Catálogos (`cat_`) | 10: origenes, estados_expediente, estados_validacion_causa, medidas_cero_fallas, tipos_accion, plazos_accion, tipos_control_sho, estados_evidencia, estados_reprogramacion, niveles_revision |
| Maestras y registros (`ms_`) | 10: expedientes, analisis, contextos_origen, causas_nodos, causas_raiz, documentos, programaciones_eficacia, acciones, controles_sho, evidencias |
| Configuración (`config_`) | 4: analisis_integrantes, causas_relaciones, causas_medidas, origenes_niveles_revision |
| Históricos (`h_`) | 10: asignaciones, envios_propuestas, decisiones_propuestas, programaciones_eficacia_cambios, eventos_expediente, casos_recibidos, retornos_origen, evidencias_versiones, evidencias_decisiones, reprogramaciones |
| Total | 34 tablas |
