## 6.3 Diccionario de datos

### Introducción

- **Bloque de auditoría común.** Cada tabla propia incluye, además de las columnas listadas, estas cuatro columnas, que no se repiten en cada tabla: [ESTÁNDAR DATOS NOVA §6.1]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| creado_por | int | No | No | No | Referencia lógica a `ms_usuarios.id` | Persona o proceso que creó el registro |
| creado_el | datetime2(3) | No | No | No | Default `SYSDATETIME()` | Fecha y hora de creación en UTC |
| actualizado_por | int | No | No | Sí | Nulo hasta la primera modificación. Se informa junto con `actualizado_el` | Persona que modificó el registro |
| actualizado_el | datetime2(3) | No | No | Sí | Nulo hasta la primera modificación. Se informa junto con `actualizado_por` | Fecha y hora de la modificación en UTC |

Restricción de consistencia del par de actualización, repetida en cada tabla con su nombre `CK_<tabla>_actualizacion`: `(actualizado_por IS NULL AND actualizado_el IS NULL) OR (actualizado_por IS NOT NULL AND actualizado_el IS NOT NULL)`. [ESTÁNDAR DATOS NOVA §6.2]

- **Equivalente AS-IS.** Todas las tablas son nuevas en NOVA: el módulo reemplaza la gestión dispersa del ACR en cada sistema de origen y no tiene un equivalente único en el sistema actual.
- **Longitudes.** Códigos y referencias cortas, 30; referencia de origen, 60 (máximo del contrato); nombres, títulos y archivos, 200; motivos y comentarios, 600; descripciones de evidencia, 1000; acción, 220; texto libre sin límite funcional, `nvarchar(max)`. [HTML V14] [DEF. ANALISTA 03/12/2026]
- **Nulabilidad.** Una columna es `NOT NULL` si el dato existe desde la creación del registro. Los datos que solo se exigen al enviar, aprobar o cerrar admiten nulo y la transición los valida. [ESTÁNDAR DATOS NOVA §5]
- **Enumeraciones.** Los estados de flujo viven en catálogos `cat_`. Los valores de texto fijos del módulo, como las decisiones Aprobada y Devuelta, son catálogos o restricciones `CK` nombradas.

### 6.3.1 BC01 · Expediente ACR

#### ms_acr_expedientes

- **Propósito:** expediente ACR, unidad de gestión de un caso derivado. Equivalente AS-IS: nueva en NOVA.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| codigo | nvarchar(30) | No | Sí | No | Formato `ACR-AAAA-NNN` | Código de negocio |
| cat_acr_origenes_id | smallint | No | UK1 | No | FK a `cat_acr_origenes` | Sistema de origen |
| referencia_origen | nvarchar(60) | No | UK1 | No | No vacío | Referencia del caso en el origen |
| titulo | nvarchar(200) | No | No | No | No vacío | Título del problema |
| descripcion_origen | nvarchar(max) | No | No | No | No vacío | Descripción informada por el origen |
| clasificacion_origen | nvarchar(100) | No | No | No | | Clasificación del origen, por ejemplo No conformidad Mayor |
| forma_registro | nvarchar(100) | No | No | Sí | | Forma de registro en el origen |
| unidad_operativa | nvarchar(100) | No | No | No | | Unidad operativa |
| area_responsable | nvarchar(100) | No | No | No | | Área responsable |
| reportante | nvarchar(100) | No | No | No | | Reportante en el origen |
| fecha_gatillado | date | No | No | No | Fecha de Lima | Fecha de gatillado |
| plazo_elaboracion_dias | smallint | No | No | No | Mayor que 0 | Plazo con el que nació el expediente |
| fecha_limite | date | No | No | No | Igual a `fecha_gatillado` más `plazo_elaboracion_dias` | Fecha límite del ACR |
| cat_acr_estados_expediente_id | smallint | No | No | No | FK a `cat_acr_estados_expediente` | Estado del expediente |
| responsable_id | int | No | No | Sí | Obligatorio desde En elaboración | Responsable del ACR (referencia lógica a `ms_usuarios.id`) |
| fecha_primera_asignacion | date | No | No | Sí | | Primera asignación |
| fecha_ultima_asignacion | date | No | No | Sí | | Última asignación |
| fecha_primer_envio | date | No | No | Sí | | Primer envío de propuesta |
| fecha_ultimo_envio | date | No | No | Sí | | Último envío de propuesta |
| motivo_devolucion | nvarchar(600) | No | No | Sí | Obligatorio al devolver | Motivo vigente de devolución |
| aprobado_por | int | No | No | Sí | Obligatorio desde En ejecución | Aprobador del plan |
| fecha_aprobacion | date | No | No | Sí | Obligatorio desde En ejecución | Fecha de aprobación |
| fecha_cierre | date | No | No | Sí | Obligatorio si Cerrado | Fecha de cierre |

- **Restricciones:** `PK_ms_acr_expedientes (id)`; `UQ_ms_acr_expedientes_codigo (codigo)`; `UQ_ms_acr_expedientes_cat_acr_origenes_id_referencia_origen (cat_acr_origenes_id, referencia_origen)`; `FK_ms_acr_expedientes_cat_acr_origenes`; `FK_ms_acr_expedientes_cat_acr_estados_expediente`; `CK_ms_acr_expedientes_fecha_limite (fecha_limite >= fecha_gatillado)`; `CK_ms_acr_expedientes_aprobacion` (aprobado_por y fecha_aprobacion se informan juntos); `CK_ms_acr_expedientes_actualizacion`.
- **Índices:** `IX_ms_acr_expedientes_cat_acr_estados_expediente_id (cat_acr_estados_expediente_id, cat_acr_origenes_id)` para la bandeja; `IX_ms_acr_expedientes_responsable_id (responsable_id)`; `IX_ms_acr_expedientes_fecha_limite (fecha_limite)`.

#### ms_acr_analisis

- **Propósito:** contenido del Formato ACR (FTO-117). Equivalente AS-IS: formato ACR en hoja de cálculo del origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | Sí | No | FK a `ms_acr_expedientes` | Expediente |
| tema | nvarchar(200) | No | No | No | Por defecto el título | Tema |
| zona | nvarchar(100) | No | No | No | Por defecto el área | Zona |
| fecha_inicio_analisis | date | No | No | Sí | Obligatorio al enviar | Fecha de inicio del análisis |
| equipo_maquina | nvarchar(200) | No | No | Sí | | Equipo o máquina |
| codigo_sap_equipo | nvarchar(30) | No | No | Sí | | Código SAP del equipo |
| otra_perdida | nvarchar(200) | No | No | Sí | | Otra pérdida, ¿cuál? |
| es_cero_defectos | bit | No | No | No | Default 0 | Marca Cero defectos |
| es_cero_accidentes | bit | No | No | No | Default 0 | Marca Cero accidentes |
| es_cero_averias | bit | No | No | No | Default 0 | Marca Cero averías |
| que_what | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Qué? |
| donde_where | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Dónde? |
| cuando_when | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Cuándo? |
| como_how | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Cómo? |
| cual_which | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Cuál? (frecuencia) |
| quien_who | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Quién? |
| fenomeno | nvarchar(max) | No | No | Sí | Obligatorio al enviar | Descripción del problema |
| acciones_inmediatas | nvarchar(max) | No | No | Sí | | Acciones inmediatas |
| efecto | nvarchar(max) | No | No | Sí | Solo SHO | Efecto |
| averia_inicio | datetime2(3) | No | No | Sí | | Inicio de avería |
| averia_fin | datetime2(3) | No | No | Sí | Posterior al inicio | Fin de avería |
| averia_persona_repara | nvarchar(200) | No | No | Sí | | Persona que repara |
| averia_area_reparacion | nvarchar(200) | No | No | Sí | | Área de reparación |
| averia_numero_aviso | nvarchar(30) | No | No | Sí | | Número de aviso |
| averia_numero_orden | nvarchar(30) | No | No | Sí | | Número de orden |
| es_validacion_habilitada | bit | No | No | Sí | | Validación de causas habilitada; nulo significa que se deduce de los datos |
| es_documentacion_habilitada | bit | No | No | Sí | | Documentación complementaria habilitada; nulo significa que se deduce de los datos |
| referencias_documentos | nvarchar(max) | No | No | Sí | | Referencias de documentos o enlaces |
| anexo_incidente | nvarchar(max) | No | No | Sí | Formato JSON; solo Incidente o accidente | Campos del Anexo de incidentes y accidentes |

- **Restricciones:** `PK_ms_acr_analisis (id)`; `UQ_ms_acr_analisis_ms_acr_expedientes_id`; `FK_ms_acr_analisis_ms_acr_expedientes`; `CK_ms_acr_analisis_averia_fechas (averia_fin IS NULL OR averia_inicio IS NULL OR averia_fin >= averia_inicio)`; `CK_ms_acr_analisis_actualizacion`.
- **Índices:** ninguno adicional; la clave única cubre la consulta por expediente.

#### ms_acr_contextos_origen

- **Propósito:** datos comunes de contexto del origen. Equivalente AS-IS: nueva en NOVA.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | Sí | No | FK a `ms_acr_expedientes` | Expediente |
| norma_nombre | nvarchar(100) | No | No | Sí | Solo Calidad y Auditorías | Norma, por ejemplo ISO 9001 |
| norma_version | nvarchar(30) | No | No | Sí | | Versión de la norma |
| norma_clausula | nvarchar(30) | No | No | Sí | | Cláusula |
| norma_proceso | nvarchar(200) | No | No | Sí | | Proceso |
| auditoria_codigo | nvarchar(60) | No | No | Sí | Solo Auditorías | Identificador de auditoría |
| auditoria_tipo | nvarchar(100) | No | No | Sí | | Tipo de auditoría |
| monitoreo_agente | nvarchar(100) | No | No | Sí | Solo SHO | Agente del monitoreo |
| monitoreo_ges | nvarchar(200) | No | No | Sí | | Grupo de exposición similar |
| monitoreo_riesgo | nvarchar(30) | No | No | Sí | | Nivel de riesgo |
| monitoreo_fecha | date | No | No | Sí | | Fecha del monitoreo |
| monitoreo_fecha_recepcion | date | No | No | Sí | | Fecha de recepción del monitoreo |

- **Restricciones:** `PK_ms_acr_contextos_origen (id)`; `UQ_ms_acr_contextos_origen_ms_acr_expedientes_id`; `FK_ms_acr_contextos_origen_ms_acr_expedientes`; `CK_ms_acr_contextos_origen_actualizacion`.
- **Índices:** ninguno adicional.

#### h_acr_asignaciones

- **Propósito:** historial de asignaciones del responsable. Equivalente AS-IS: nueva en NOVA.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | No | No | FK a `ms_acr_expedientes` | Expediente |
| responsable_id | int | No | No | No | Referencia lógica a `ms_usuarios.id` | Responsable asignado |
| responsable_anterior_id | int | No | No | Sí | Distinto de `responsable_id` | Responsable anterior |
| asignado_por | int | No | No | Sí | Nulo si lo entrega el origen | Quién asigna |
| ind_via_asignacion | nvarchar(30) | No | No | No | `CK`: Recibido del origen, Asignado en el módulo, Predeterminado por área | Vía de asignación |
| fecha_asignacion | date | No | No | No | | Fecha de asignación |

- **Restricciones:** `PK_h_acr_asignaciones (id)`; `FK_h_acr_asignaciones_ms_acr_expedientes`; `CK_h_acr_asignaciones_via`; `CK_h_acr_asignaciones_distinto (responsable_anterior_id IS NULL OR responsable_anterior_id <> responsable_id)`; `CK_h_acr_asignaciones_actualizacion`.
- **Índices:** `IX_h_acr_asignaciones_ms_acr_expedientes_id (ms_acr_expedientes_id, fecha_asignacion)`.

#### config_acr_analisis_integrantes

- **Propósito:** integrantes del análisis. Equivalente AS-IS: lista de participantes del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_analisis_id | bigint | No | UK1 | No | FK a `ms_acr_analisis` | Análisis |
| usuario_id | int | No | UK1 | No | Referencia lógica a `ms_usuarios.id` | Integrante |

- **Restricciones:** `PK_config_acr_analisis_integrantes (id)`; `UQ_config_acr_analisis_integrantes_ms_acr_analisis_id_usuario_id`; `FK_config_acr_analisis_integrantes_ms_acr_analisis`; `CK_config_acr_analisis_integrantes_actualizacion`.
- **Índices:** ninguno adicional.

#### ms_acr_causas_nodos

- **Propósito:** cajas del mapa de causas. Equivalente AS-IS: tabla lineal de cinco porqués del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | No | No | FK a `ms_acr_expedientes` | Expediente |
| nivel | smallint | No | No | No | Mayor o igual a 1 | Nivel del porqué |
| texto | nvarchar(max) | No | No | Sí | Obligatorio al guardar el análisis | Texto del porqué |
| es_raiz_mapa | bit | No | No | No | Default 0 | Conectado al problema |
| etiqueta_nivel | nvarchar(10) | No | No | No | Formato `nivel.orden` | Etiqueta, por ejemplo 2.1 |

- **Restricciones:** `PK_ms_acr_causas_nodos (id)`; `FK_ms_acr_causas_nodos_ms_acr_expedientes`; `CK_ms_acr_causas_nodos_nivel (nivel >= 1)`; `CK_ms_acr_causas_nodos_actualizacion`.
- **Índices:** `IX_ms_acr_causas_nodos_ms_acr_expedientes_id (ms_acr_expedientes_id, nivel)`.

#### config_acr_causas_relaciones

- **Propósito:** conexiones efecto a explicación entre porqués. Equivalente AS-IS: nueva en NOVA.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_causas_nodos_efecto_id | bigint | No | UK1 | No | FK a `ms_acr_causas_nodos` | Nodo efecto |
| ms_acr_causas_nodos_explicacion_id | bigint | No | UK1 | No | FK a `ms_acr_causas_nodos`; distinto del efecto | Nodo explicación |

- **Restricciones:** `PK_config_acr_causas_relaciones (id)`; `UQ_config_acr_causas_relaciones_efecto_explicacion`; `FK_config_acr_causas_relaciones_efecto`; `FK_config_acr_causas_relaciones_explicacion`; `CK_config_acr_causas_relaciones_distintos (ms_acr_causas_nodos_efecto_id <> ms_acr_causas_nodos_explicacion_id)`; `CK_config_acr_causas_relaciones_actualizacion`. La ausencia de ciclos se valida en la aplicación (RN-ACR-07).
- **Índices:** `IX_config_acr_causas_relaciones_explicacion (ms_acr_causas_nodos_explicacion_id)`.

#### ms_acr_causas_raiz

- **Propósito:** causas raíz terminales con sus medidas y validación. Equivalente AS-IS: columnas de causas del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | UK1 | No | FK a `ms_acr_expedientes` | Expediente |
| numero_causa | smallint | No | UK1 | No | Mayor o igual a 1 | Número de causa dentro del expediente |
| ms_acr_causas_nodos_id | bigint | No | No | Sí | FK a `ms_acr_causas_nodos`; nulo en causas de registro previo | Nodo del mapa |
| texto | nvarchar(max) | No | No | No | No vacío | Texto de la causa |
| es_validacion_habilitada | bit | No | No | No | Default 0 | Validación habilitada |
| cat_acr_estados_validacion_causa_id | smallint | No | No | No | FK a `cat_acr_estados_validacion_causa`; default Por verificar | Estado de validación |
| sustento_validacion | nvarchar(max) | No | No | Sí | Obligatorio si Verificada | Sustento |
| evidencia_diagnostico | nvarchar(max) | No | No | Sí | | Referencia de evidencia de diagnóstico |

- **Restricciones:** `PK_ms_acr_causas_raiz (id)`; `UQ_ms_acr_causas_raiz_ms_acr_expedientes_id_numero_causa`; `FK_ms_acr_causas_raiz_ms_acr_expedientes`; `FK_ms_acr_causas_raiz_ms_acr_causas_nodos`; `FK_ms_acr_causas_raiz_cat_acr_estados_validacion_causa`; `CK_ms_acr_causas_raiz_actualizacion`.
- **Índices:** `IX_ms_acr_causas_raiz_ms_acr_causas_nodos_id (ms_acr_causas_nodos_id)`.

#### cat_acr_medidas_cero_fallas

- **Propósito:** catálogo de las cinco medidas. Equivalente AS-IS: columnas de medidas del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |
| orden | smallint | No | No | No | | Posición |

- **Datos iniciales:** 1 Establecer condiciones básicas; 2 Restauración de deterioro; 3 Operación correcta; 4 Mejora puntos de diseño; 5 Entrenamiento. [HTML V14]
- **Restricciones:** `PK_cat_acr_medidas_cero_fallas (id)`; `UQ_cat_acr_medidas_cero_fallas_codigo`; `CK_cat_acr_medidas_cero_fallas_actualizacion`.

#### config_acr_causas_medidas

- **Propósito:** medidas marcadas por causa.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_causas_raiz_id | bigint | No | UK1 | No | FK a `ms_acr_causas_raiz` | Causa |
| cat_acr_medidas_cero_fallas_id | smallint | No | UK1 | No | FK a `cat_acr_medidas_cero_fallas` | Medida |

- **Restricciones:** `PK_config_acr_causas_medidas (id)`; `UQ_config_acr_causas_medidas_ms_acr_causas_raiz_id_cat_acr_medidas_cero_fallas_id`; `FK_config_acr_causas_medidas_ms_acr_causas_raiz`; `FK_config_acr_causas_medidas_cat_acr_medidas_cero_fallas`; `CK_config_acr_causas_medidas_actualizacion`.

#### cat_acr_estados_validacion_causa

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Propósito y datos iniciales:** estados de validación de la causa: 1 Por verificar; 2 Verificada; 3 Descartada. [HTML V14]
- **Restricciones:** `PK_cat_acr_estados_validacion_causa (id)`; `UQ_cat_acr_estados_validacion_causa_codigo`; `CK_cat_acr_estados_validacion_causa_actualizacion`.

#### ms_acr_documentos

- **Propósito:** archivos que respaldan la validación de una causa o la documentación complementaria. El prototipo guarda solo el nombre; la capacidad de almacenamiento se define en el capítulo 8.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | No | No | FK a `ms_acr_expedientes` | Expediente |
| ms_acr_causas_raiz_id | bigint | No | No | Sí | FK a `ms_acr_causas_raiz`; solo para validación de causa | Causa respaldada |
| ind_tipo | nvarchar(30) | No | No | No | `CK`: Documentación complementaria, Validación de causa | Tipo |
| nombre_archivo | nvarchar(200) | No | No | No | No vacío | Nombre del archivo |

- **Restricciones:** `PK_ms_acr_documentos (id)`; `FK_ms_acr_documentos_ms_acr_expedientes`; `FK_ms_acr_documentos_ms_acr_causas_raiz`; `CK_ms_acr_documentos_tipo`; `CK_ms_acr_documentos_causa (ind_tipo <> 'Validación de causa' OR ms_acr_causas_raiz_id IS NOT NULL)`; `CK_ms_acr_documentos_actualizacion`.
- **Índices:** `IX_ms_acr_documentos_ms_acr_expedientes_id (ms_acr_expedientes_id)`.

#### h_acr_envios_propuestas

- **Propósito:** cada envío o reenvío de la propuesta.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | UK1 | No | FK a `ms_acr_expedientes` | Expediente |
| numero_envio | smallint | No | UK1 | No | Consecutivo desde 1 | Número de envío |
| enviado_por | int | No | No | No | Referencia lógica a `ms_usuarios.id` | Responsable que envía |
| fecha_envio | date | No | No | No | | Fecha de envío |

- **Restricciones:** `PK_h_acr_envios_propuestas (id)`; `UQ_h_acr_envios_propuestas_ms_acr_expedientes_id_numero_envio`; `FK_h_acr_envios_propuestas_ms_acr_expedientes`; `CK_h_acr_envios_propuestas_actualizacion`.

#### h_acr_decisiones_propuestas

- **Propósito:** decisión sobre un envío.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| h_acr_envios_propuestas_id | bigint | No | Sí | No | FK a `h_acr_envios_propuestas` | Envío decidido |
| ind_decision | nvarchar(20) | No | No | No | `CK`: Aprobada, Devuelta | Decisión |
| decidido_por | int | No | No | No | Distinto del responsable del expediente | Quién decide |
| fecha_decision | date | No | No | No | | Fecha |
| motivo_devolucion | nvarchar(600) | No | No | Sí | Obligatorio si Devuelta | Motivo |

- **Restricciones:** `PK_h_acr_decisiones_propuestas (id)`; `UQ_h_acr_decisiones_propuestas_h_acr_envios_propuestas_id`; `FK_h_acr_decisiones_propuestas_h_acr_envios_propuestas`; `CK_h_acr_decisiones_propuestas_decision`; `CK_h_acr_decisiones_propuestas_motivo (ind_decision <> 'Devuelta' OR motivo_devolucion IS NOT NULL)`; `CK_h_acr_decisiones_propuestas_actualizacion`.

#### ms_acr_programaciones_eficacia

- **Propósito:** verificador y fecha de eficacia del plan, solo SIGTASA Calidad.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | Sí | No | FK a `ms_acr_expedientes`; solo origen Calidad | Expediente |
| verificador_id | int | No | No | No | Distinto de todos los responsables de acción | Verificador |
| fecha_eficacia | date | No | No | No | Igual o posterior al último compromiso | Fecha de eficacia |
| designado_por | int | No | No | No | | Quién designó |
| fecha_designacion | date | No | No | No | | Fecha de designación |
| verificador_original_id | int | No | No | Sí | | Verificador de la primera designación |
| fecha_eficacia_original | date | No | No | Sí | | Fecha de la primera designación |

- **Restricciones:** `PK_ms_acr_programaciones_eficacia (id)`; `UQ_ms_acr_programaciones_eficacia_ms_acr_expedientes_id`; `FK_ms_acr_programaciones_eficacia_ms_acr_expedientes`; `CK_ms_acr_programaciones_eficacia_actualizacion`. Las reglas entre filas (verificador distinto de los ejecutores, fecha posterior al último compromiso) se validan en la aplicación en una transacción (RN-ACR-25).

#### h_acr_programaciones_eficacia_cambios

- **Propósito:** cambios de la designación con su motivo.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_programaciones_eficacia_id | bigint | No | No | No | FK a `ms_acr_programaciones_eficacia` | Programación |
| verificador_anterior_id | int | No | No | No | | Verificador antes del cambio |
| fecha_eficacia_anterior | date | No | No | No | | Fecha antes del cambio |
| cambiado_por | int | No | No | No | | Quién cambió |
| fecha_cambio | date | No | No | No | | Fecha del cambio |
| motivo | nvarchar(600) | No | No | No | No vacío | Motivo del cambio |

- **Restricciones:** `PK_h_acr_programaciones_eficacia_cambios (id)`; `FK_h_acr_programaciones_eficacia_cambios_ms_acr_programaciones_eficacia`; `CK_h_acr_programaciones_eficacia_cambios_actualizacion`.

#### h_acr_eventos_expediente

- **Propósito:** historial del expediente. Equivalente AS-IS: historial de cada origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| ms_acr_expedientes_id | bigint | No | No | No | FK a `ms_acr_expedientes` | Expediente |
| etiqueta | nvarchar(200) | No | No | No | | Etiqueta del hecho |
| actor_nombre | nvarchar(200) | No | No | No | Persona, origen o Módulo ACR | Quién lo ejecuta |
| fecha | date | No | No | No | Fecha de Lima | Fecha del hecho |
| comentario | nvarchar(max) | No | No | Sí | | Comentario |

- **Restricciones:** `PK_h_acr_eventos_expediente (id)`; `FK_h_acr_eventos_expediente_ms_acr_expedientes`; `CK_h_acr_eventos_expediente_actualizacion`. La inmutabilidad se implementa sin operaciones de modificación ni eliminación en el servicio (RN-ACR-27).
- **Índices:** `IX_h_acr_eventos_expediente_ms_acr_expedientes_id (ms_acr_expedientes_id, id)`.
