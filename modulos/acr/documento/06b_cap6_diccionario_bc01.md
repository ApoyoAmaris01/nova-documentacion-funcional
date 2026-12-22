## 6.3 Diccionario de datos

### Introducción

- **Bloque de auditoría común.** Cada tabla propia incluye, además de las columnas listadas, estas cuatro columnas, que no se repiten en cada tabla. Las tablas `h_` de solo inserción (`h_asignaciones`, `h_envios_propuestas`, `h_decisiones_propuestas`, `h_programaciones_eficacia_cambios`, `h_eventos_expediente`, `h_casos_recibidos` y `h_evidencias_decisiones`) llevan únicamente `creado_por` y `creado_el`. [ESTÁNDAR DATOS NOVA §6.1, §13] [DEF. ANALISTA 04/12/2026]

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| creado_por | bigint | No | No | No | Referencia lógica a `seguridad.ms_usuario.id` | Persona o cuenta de servicio que creó el registro |
| creado_el | datetime2(3) | No | No | No | Default `SYSUTCDATETIME()` | Fecha y hora de creación en UTC |
| actualizado_por | bigint | No | No | Sí | Nulo hasta la primera modificación. Se informa junto con `actualizado_el` | Persona que modificó el registro |
| actualizado_el | datetime2(3) | No | No | Sí | Nulo hasta la primera modificación. Se informa junto con `actualizado_por` | Fecha y hora de la modificación en UTC |

Restricción de consistencia del par de actualización, repetida en cada tabla que lleva ese par con su nombre `CK_<tabla>_actualizacion`: `(actualizado_por IS NULL AND actualizado_el IS NULL) OR (actualizado_por IS NOT NULL AND actualizado_el IS NOT NULL)`. [ESTÁNDAR DATOS NOVA §6.2]

- **Equivalente AS-IS.** Todas las tablas son nuevas en NOVA: el módulo reemplaza la gestión dispersa del ACR en cada sistema de origen y no tiene un equivalente único en el sistema actual.
- **Longitudes.** Códigos y referencias cortas, 30; referencia de origen, 60 (máximo del contrato); nombres, títulos y archivos, 200; motivos y comentarios, 600; descripciones de evidencia, 1000; acción, 220; texto libre sin límite funcional, `nvarchar(max)`, solo en el texto que escribe el usuario en el análisis, en la descripción del origen y en el contrato recibido (B-34). [HTML V14] [DEF. ANALISTA 03/12/2026]
- **Actor de procesos automáticos.** La recepción de casos y el retorno al origen usan una cuenta de servicio de Seguridad por proceso en `creado_por`, `asignado_por` y `actor_id`; no se usa nulo, cero ni un texto. Mientras Seguridad no las publique, el `comment` de cada tabla indica qué proceso la escribe (B-31). [ESTÁNDAR DATOS NOVA §13.5]
- **Datos personales o sensibles.** Se marcan en cada tabla. El cifrado o enmascarado lo define el administrador de base de datos con Seguridad (B-33). [ESTÁNDAR DATOS NOVA §13.6]
- **Nulabilidad.** Una columna es `NOT NULL` si el dato existe desde la creación del registro. Los datos que solo se exigen al enviar, aprobar o cerrar admiten nulo y la transición los valida. [ESTÁNDAR DATOS NOVA §5]
- **Enumeraciones.** Los estados de flujo y las listas con atributos o que se muestran en pantalla viven en catálogos `cat_` con `id` fijo y sin `IDENTITY`. Las listas cerradas y cortas, como las decisiones Aprobada y Devuelta, son restricciones `CK` nombradas con códigos en mayúsculas, sin tildes ni espacios; el literal que ve el usuario va entre paréntesis. [ESTÁNDAR DATOS NOVA §13.2]

### Volumen estimado y tipo de clave

El tipo de la clave primaria se elige por las filas que tendrá la tabla en toda su vida, con el volumen de referencia P-10 (5.000 expedientes al 03/12/2026) y un margen de diez veces. Las filas por expediente son una referencia de diseño [DEF. ANALISTA 04/12/2026] que ajusta el administrador de base de datos (B-30). [ESTÁNDAR DATOS NOVA §13.3]

| Tabla | Filas por expediente | Filas con P-10 | Filas con diez veces P-10 | Clave |
|---|---|---|---|---|
| ms_expedientes | 1 | 5.000 | 50.000 | `int` |
| ms_analisis | 1 | 5.000 | 50.000 | `int` |
| ms_contextos_origen | 1 | 5.000 | 50.000 | `int` |
| h_asignaciones | 2 | 10.000 | 100.000 | `int` |
| config_analisis_integrantes | 4 | 20.000 | 200.000 | `int` |
| ms_causas_nodos | 12 | 60.000 | 600.000 | `int` |
| config_causas_relaciones | 12 | 60.000 | 600.000 | `int` |
| ms_causas_raiz | 3 | 15.000 | 150.000 | `int` |
| config_causas_medidas | 6 | 30.000 | 300.000 | `int` |
| ms_documentos | 4 | 20.000 | 200.000 | `int` |
| h_envios_propuestas | 2 | 10.000 | 100.000 | `int` |
| h_decisiones_propuestas | 2 | 10.000 | 100.000 | `int` |
| ms_programaciones_eficacia | 1 | 5.000 | 50.000 | `int` |
| h_programaciones_eficacia_cambios | 1 | 5.000 | 50.000 | `int` |
| h_eventos_expediente | 30 | 150.000 | 1.500.000 | `bigint` |
| ms_acciones | 8 | 40.000 | 400.000 | `int` |
| ms_controles_sho | 8 | 40.000 | 400.000 | `int` |
| ms_evidencias | 12 | 60.000 | 600.000 | `int` |
| h_evidencias_versiones | 20 | 100.000 | 1.000.000 | `bigint` |
| h_evidencias_decisiones | 30 | 150.000 | 1.500.000 | `bigint` |
| h_reprogramaciones | 3 | 15.000 | 150.000 | `int` |
| h_casos_recibidos | 2 | 10.000 | 100.000 | `bigint` |
| h_retornos_origen | 2 | 10.000 | 100.000 | `bigint` |
| config_origenes_niveles_revision | Fija | 6 | 6 | `int` |
| Los 11 catálogos `cat_` | Fija | Entre 3 y 6 por catálogo, según sus datos iniciales; 4 en `cat_origenes` | Igual | `smallint` |

`int` admite 2.147.483.647 filas, muy por encima de cualquier tabla del módulo. Se usa `bigint` en los históricos de eventos, de integración y de evidencias (`h_eventos_expediente`, `h_casos_recibidos`, `h_retornos_origen`, `h_evidencias_versiones`, `h_evidencias_decisiones`) porque son los que más crecen y cambiar después una clave `int` a `bigint` obliga a recrear claves foráneas e índices. Las claves foráneas llevan el mismo tipo que la clave que referencian.

### 6.3.1 BC01 · Expediente ACR

#### ms_expedientes

- **Propósito:** expediente ACR, unidad de gestión de un caso derivado. Equivalente AS-IS: nueva en NOVA. La fecha límite no se almacena: `vw_bandeja` la calcula como `fecha_gatillado` más `plazo_elaboracion_dias`, en días calendario o hábiles según `es_plazo_habil` (RN-ACR-IO-07). [ESTÁNDAR DATOS NOVA §3] [DEF. ANALISTA 04/12/2026]
- **Unidad operativa y área:** la unidad operativa referencia el maestro y conserva su nombre al registrar el expediente. El área sigue siendo texto informado por el origen; ACR no replica maestros (D-100, B-32).
- **Datos personales:** `reportante`. Cifrado o enmascarado por definir con el administrador de base de datos y Seguridad (B-33).
- **Actor de creación:** persona o cuenta de servicio del proceso de recepción de casos (B-31).

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| codigo | nvarchar(30) | No | Sí | No | Formato `ACR-AAAA-NNN`, con NNN de tres o más dígitos (RN-ACR-IO-18) | Código de negocio |
| origen_id | smallint | No | UK1 | No | FK a `cat_origenes` | Sistema de origen |
| enfoque_id | smallint | No | No | Sí | FK a `cat_enfoques`; nulo si no se determina según RN-ACR-IO-22 | Enfoque transversal |
| referencia_origen | nvarchar(60) | No | UK1 | No | No vacío | Referencia del caso en el origen |
| titulo | nvarchar(200) | No | No | No | No vacío | Título del problema |
| descripcion_origen | nvarchar(max) | No | No | No | No vacío | Descripción informada por el origen |
| clasificacion_origen | nvarchar(100) | No | No | No | | Clasificación del origen, por ejemplo No conformidad Mayor |
| forma_registro | nvarchar(100) | No | No | Sí | Opcional; máximo 100 caracteres, sin truncamiento (RN-ACR-IO-02) | Forma de registro en el origen |
| unidad_operativa_id | bigint | No | No | No | Debe existir en `ms_unidades_operativas.id`; referencia lógica, sin clave foránea física | Identidad de la unidad operativa |
| unidad_operativa | nvarchar(100) | No | No | No | Nombre resuelto desde el maestro al registrar el expediente | Instantánea para consulta y exportación; no cambia si se renombra el maestro |
| area_responsable | nvarchar(100) | No | No | No | Nombre enviado por el origen | Área responsable, instantánea del origen |
| reportante | nvarchar(100) | No | No | No | Dato personal | Reportante en el origen |
| fecha_gatillado | date | No | No | No | Fecha de Lima | Fecha de gatillado |
| plazo_elaboracion_dias | smallint | No | No | No | Mayor que 0 | Plazo con el que nació el expediente |
| es_plazo_habil | bit | No | No | No | Default 0 | Unidad del plazo con el que nació el expediente: días hábiles si es 1, calendario si es 0 |
| estado_expediente_id | smallint | No | No | No | FK a `cat_estados_expediente` | Estado del expediente |
| responsable_id | bigint | No | No | Sí | Obligatorio desde En elaboración; al recibir o asignar se valida usuario habilitado; si el identificador de alta es inválido queda nulo (RN-ACR-IO-03) | Responsable del ACR (referencia lógica a `seguridad.ms_usuario.id`) |
| fecha_primera_asignacion | date | No | No | Sí | RN-ACR-03 | Fecha de Lima en que ACR registra la primera asignación válida; nula antes de esa asignación |
| fecha_ultima_asignacion | date | No | No | Sí | RN-ACR-03 | Fecha de Lima en que ACR registra la primera asignación válida o el último cambio de responsable; nula antes de la primera asignación |
| fecha_primer_envio | date | No | No | Sí | | Primer envío de propuesta |
| fecha_ultimo_envio | date | No | No | Sí | | Último envío de propuesta |
| motivo_devolucion | nvarchar(600) | No | No | Sí | Obligatorio al devolver | Motivo vigente de devolución |
| aprobado_por | bigint | No | No | Sí | Obligatorio desde En ejecución | Aprobador del plan |
| fecha_aprobacion | date | No | No | Sí | Obligatorio desde En ejecución | Fecha de aprobación |
| fecha_cierre | date | No | No | Sí | Obligatorio si Cerrado | Fecha de cierre |

- **Restricciones:** `PK_ms_expedientes (id)`; `UQ_ms_expedientes_codigo (codigo)`; `UQ_ms_expedientes_origen_id_referencia_origen (origen_id, referencia_origen)`; `FK_ms_expedientes_cat_origenes`; `FK_ms_expedientes_cat_enfoques`; `FK_ms_expedientes_cat_estados_expediente`; `CK_ms_expedientes_plazo_elaboracion_dias (plazo_elaboracion_dias > 0)`; `CK_ms_expedientes_responsable (estado_expediente_id = 1 OR responsable_id IS NOT NULL)`; `CK_ms_expedientes_aprobacion` (aprobado_por y fecha_aprobacion se informan juntos); `CK_ms_expedientes_aprobacion_estado (estado_expediente_id NOT IN (5, 6) OR aprobado_por IS NOT NULL)`; `CK_ms_expedientes_cierre (estado_expediente_id <> 6 OR fecha_cierre IS NOT NULL)`; `CK_ms_expedientes_actualizacion`.
- **Índices:** `IX_ms_expedientes_estado_expediente_id (estado_expediente_id, origen_id)` para la bandeja; `IX_ms_expedientes_responsable_id (responsable_id)`; `IX_ms_expedientes_enfoque_id (enfoque_id)`.

- **Validaciones adicionales del expediente:** `CK_ms_expedientes_motivo_observado`, `CK_ms_expedientes_orden_asignaciones` y `CK_ms_expedientes_orden_envios` exigen motivo no vacío en Observado y que, si existen ambas fechas de un par, la última no preceda a la primera (RN-ACR-03, RN-ACR-23; D-107).
- **Fuente oficial:** `h_envios_propuestas` conserva los envíos y `h_decisiones_propuestas` sus decisiones. Los campos de primer y último envío, motivo vigente, aprobador y fecha de aprobación del expediente son proyecciones para consulta y se actualizan en la misma transacción que el hecho correspondiente. Limpiar el motivo vigente al reenviar no altera el histórico (D-107).

#### ms_analisis

- **Propósito:** contenido del Formato ACR (FTO-117). Equivalente AS-IS: formato ACR en hoja de cálculo del origen.
- **Datos personales o sensibles:** `averia_persona_repara` es un dato personal. Cifrado o enmascarado por definir con el administrador de base de datos y Seguridad (B-33).
- **Equipo:** `equipo_maquina` y `codigo_sap_equipo` se guardan como texto, instantánea del origen (B-32).

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | Sí | No | FK a `ms_expedientes` | Expediente |
| tema | nvarchar(200) | No | No | No | Por defecto el título | Tema |
| zona | nvarchar(100) | No | No | No | Por defecto el área | Zona |
| fecha_inicio_analisis | date | No | No | Sí | Obligatorio al enviar | Fecha de inicio del análisis |
| equipo_maquina | nvarchar(200) | No | No | Sí | Nombre informado | Equipo o máquina, instantánea del origen |
| codigo_sap_equipo | nvarchar(30) | No | No | Sí | | Código SAP del equipo |
| otra_perdida | nvarchar(200) | No | No | Sí | | Otra pérdida, ¿cuál? |
| es_cero_defectos | bit | No | No | No | Default 0 | Marca Cero defectos |
| es_cero_accidentes | bit | No | No | No | Default 0 | Marca Cero accidentes |
| es_cero_averias | bit | No | No | No | Default 0 | Marca Cero averías |
| que | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Qué? |
| donde | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Dónde? |
| cuando | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Cuándo? |
| como | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Cómo? |
| cual_frecuencia | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Cuál? (frecuencia) |
| quien | nvarchar(max) | No | No | Sí | Obligatorio para guardar | ¿Quién? |
| fenomeno | nvarchar(max) | No | No | Sí | Obligatorio al enviar | Descripción del problema |
| acciones_inmediatas | nvarchar(max) | No | No | Sí | | Acciones inmediatas |
| efecto | nvarchar(max) | No | No | Sí | Solo SHO | Efecto |
| averia_inicio | datetime2(3) | No | No | Sí | UTC; se muestra en hora de Lima | Inicio de avería |
| averia_fin | datetime2(3) | No | No | Sí | UTC; se muestra en hora de Lima. Si ambas marcas existen, el fin puede ser igual al inicio, pero no anterior (RN-ACR-05, capítulo 7) | Fin de avería |
| averia_persona_repara | nvarchar(200) | No | No | Sí | Dato personal | Persona que repara |
| averia_area_reparacion | nvarchar(200) | No | No | Sí | | Área de reparación |
| averia_numero_aviso | nvarchar(30) | No | No | Sí | | Número de aviso |
| averia_numero_orden | nvarchar(30) | No | No | Sí | | Número de orden |
| es_validacion_habilitada | bit | No | No | Sí | | Validación de causas habilitada; nulo significa que se deduce de los datos |
| es_documentacion_habilitada | bit | No | No | Sí | | Documentación complementaria habilitada; nulo significa que se deduce de los datos |
| referencias_documentos | nvarchar(max) | No | No | Sí | | Referencias de documentos o enlaces |

- **Restricciones:** `PK_ms_analisis (id)`; `UQ_ms_analisis_expediente_id`; `FK_ms_analisis_ms_expedientes`; `CK_ms_analisis_averia_fechas (averia_fin IS NULL OR averia_inicio IS NULL OR averia_fin >= averia_inicio)`; `CK_ms_analisis_actualizacion`.
- **Índices:** ninguno adicional; la clave única cubre la consulta por expediente.

#### ms_contextos_origen

- **Propósito:** datos comunes de contexto del origen. Equivalente AS-IS: nueva en NOVA.
- **Datos sensibles:** `monitoreo_agente`, `monitoreo_ges` y `monitoreo_riesgo` son datos de higiene ocupacional por grupo de exposición; se marcan por precaución como sensibles (B-33).

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | Sí | No | FK a `ms_expedientes` | Expediente |
| norma_nombre | nvarchar(100) | No | No | Sí | Solo Calidad y Auditorías, incluidos los casos de SIGTASA SSOMA que llegan por Auditorías | Norma, por ejemplo ISO 9001, ISO 45001 o ISO 14001 |
| norma_version | nvarchar(30) | No | No | Sí | | Versión de la norma |
| norma_clausula | nvarchar(30) | No | No | Sí | | Cláusula o requisito |
| norma_proceso | nvarchar(200) | No | No | Sí | | Proceso |
| auditoria_codigo | nvarchar(60) | No | No | Sí | Auditorías y, cuando corresponda, Calidad | Identificador o referencia de auditoría |
| auditoria_tipo | nvarchar(100) | No | No | Sí | | Tipo de auditoría |
| unidad_negocio | nvarchar(100) | No | No | Sí | Solo Calidad; nombre enviado por el origen | Unidad de negocio, instantánea del origen |
| fuente_hallazgo | nvarchar(100) | No | No | Sí | Solo Calidad | Fuente del hallazgo en el origen |
| referencia_antecedente | nvarchar(60) | No | No | Sí | Solo Calidad, cuando es un nuevo tratamiento | Referencia del hallazgo o expediente antecedente |
| monitoreo_agente | nvarchar(100) | No | No | Sí | Solo SHO | Agente del monitoreo |
| monitoreo_ges | nvarchar(200) | No | No | Sí | | Grupo de exposición similar |
| monitoreo_riesgo | nvarchar(30) | No | No | Sí | | Nivel de riesgo |
| monitoreo_fecha | date | No | No | Sí | | Fecha del monitoreo |
| monitoreo_fecha_recepcion | date | No | No | Sí | | Fecha de recepción del monitoreo |

- **Restricciones:** `PK_ms_contextos_origen (id)`; `UQ_ms_contextos_origen_expediente_id`; `FK_ms_contextos_origen_ms_expedientes`; `CK_ms_contextos_origen_actualizacion`.
- **Índices:** ninguno adicional.

#### h_asignaciones

- **Propósito:** historial de asignaciones del responsable. No incluye una columna de motivo de asignación. Equivalente AS-IS: nueva en NOVA.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | No | No | FK a `ms_expedientes` | Expediente |
| responsable_id | bigint | No | No | No | Referencia lógica a `seguridad.ms_usuario.id` | Responsable asignado |
| responsable_anterior_id | bigint | No | No | Sí | Distinto de `responsable_id` | Responsable anterior |
| asignado_por | bigint | No | No | No | Cuenta de servicio del proceso de recepción si lo entrega el origen; para asignaciones en el módulo identifica al coordinador que asignó | Quién asigna |
| via_asignacion | nvarchar(30) | No | No | No | `CK`: `RECIBIDO_DEL_ORIGEN` (Recibido del origen), `ASIGNADO_EN_EL_MODULO` (Asignado en el módulo), `PREDETERMINADO_POR_AREA` (Predeterminado por área) | Vía de asignación |
| fecha_asignacion | date | No | No | No | El último registro creado determina la asignación vigente si coinciden las fechas (RN-ACR-24) | Fecha de asignación |

- **Restricciones:** `PK_h_asignaciones (id)`; `FK_h_asignaciones_ms_expedientes`; `CK_h_asignaciones_via_asignacion`; `CK_h_asignaciones_distinto (responsable_anterior_id IS NULL OR responsable_anterior_id <> responsable_id)`.
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.
- **Índices:** `IX_h_asignaciones_expediente_id (expediente_id, fecha_asignacion)`.

#### config_analisis_integrantes

- **Propósito:** integrantes del análisis. Equivalente AS-IS: lista de participantes del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| analisis_id | int | No | UK1 | No | FK a `ms_analisis` | Análisis |
| usuario_id | bigint | No | UK1 | No | Referencia lógica a `seguridad.ms_usuario.id` | Integrante |

- **Restricciones:** `PK_config_analisis_integrantes (id)`; `UQ_config_analisis_integrantes_analisis_id_usuario_id`; `FK_config_analisis_integrantes_ms_analisis`; `CK_config_analisis_integrantes_actualizacion`.
- **Índices:** ninguno adicional.

#### ms_causas_nodos

- **Propósito:** cajas del mapa de causas. El orden se representa en `etiqueta_nivel` con formato `nivel.orden`; no hay una columna independiente de orden. Equivalente AS-IS: tabla lineal de cinco porqués del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | No | No | FK a `ms_expedientes` | Expediente |
| nivel | smallint | No | No | No | Mayor o igual a 1 | Nivel del porqué |
| descripcion_porque | nvarchar(max) | No | No | Sí | Obligatorio al guardar el análisis | Texto del porqué |
| es_raiz_mapa | bit | No | No | No | Default 0 | Conectado al problema |
| etiqueta_nivel | nvarchar(10) | No | No | No | Formato `nivel.orden` | Etiqueta, por ejemplo 2.1 |

- **Restricciones:** `PK_ms_causas_nodos (id)`; `UQ_ms_causas_nodos_id_expediente_id (id, expediente_id)`; `FK_ms_causas_nodos_ms_expedientes`; `CK_ms_causas_nodos_nivel (nivel >= 1)`; `CK_ms_causas_nodos_actualizacion`.
- **Índices:** `IX_ms_causas_nodos_expediente_id (expediente_id, nivel)`.

#### config_causas_relaciones

- **Propósito:** conexiones efecto a explicación entre porqués. Equivalente AS-IS: nueva en NOVA.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | No | No | Debe coincidir con el expediente de ambos nodos | Expediente de la conexión |
| causa_nodo_efecto_id | int | No | UK1 | No | FK a `ms_causas_nodos` | Nodo efecto |
| causa_nodo_explicacion_id | int | No | UK1 | No | FK a `ms_causas_nodos`; distinto del efecto | Nodo explicación |

- **Restricciones:** `PK_config_causas_relaciones (id)`; `UQ_config_causas_relaciones_efecto_explicacion`; `FK_config_causas_relaciones_efecto (causa_nodo_efecto_id, expediente_id)`; `FK_config_causas_relaciones_explicacion (causa_nodo_explicacion_id, expediente_id)`; ambas referencian `ms_causas_nodos (id, expediente_id)`; `CK_config_causas_relaciones_distintos (causa_nodo_efecto_id <> causa_nodo_explicacion_id)`; `CK_config_causas_relaciones_actualizacion`. La ausencia de ciclos se valida en la aplicación (RN-ACR-07).
- **Índices:** `IX_config_causas_relaciones_efecto (causa_nodo_efecto_id, expediente_id)`; `IX_config_causas_relaciones_explicacion (causa_nodo_explicacion_id, expediente_id)`.

#### ms_causas_raiz

- **Propósito:** causas raíz terminales con sus medidas y validación. Equivalente AS-IS: columnas de causas del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | UK1 | No | FK a `ms_expedientes` | Expediente |
| numero_causa | smallint | No | UK1 | No | Mayor o igual a 1 | Número de causa dentro del expediente |
| causa_nodo_id | int | No | No | Sí | FK a `ms_causas_nodos`; nulo en causas de registro previo | Nodo del mapa |
| descripcion_causa | nvarchar(max) | No | No | No | No vacío | Texto de la causa |
| es_validacion_habilitada | bit | No | No | No | Default 0 | Validación habilitada |
| estado_validacion_causa_id | smallint | No | No | No | FK a `cat_estados_validacion_causa`; default Por verificar | Estado de validación |
| sustento_validacion | nvarchar(max) | No | No | Sí | Verificada o Descartada exige al menos uno de sustento, referencia de evidencia o documento; se valida en la aplicación porque los documentos están en otra tabla (RN-ACR-12) | Sustento escrito; queda nulo al desactivar la validación |
| evidencia_diagnostico | nvarchar(max) | No | No | Sí | Ver `sustento_validacion` | Referencia de evidencia de diagnóstico; queda nula al desactivar la validación (RN-ACR-12) |

- **Restricciones:** `PK_ms_causas_raiz (id)`; `UQ_ms_causas_raiz_id_expediente_id (id, expediente_id)`; `UQ_ms_causas_raiz_expediente_id_numero_causa`; `FK_ms_causas_raiz_ms_expedientes`; `FK_ms_causas_raiz_ms_causas_nodos (causa_nodo_id, expediente_id)` a `ms_causas_nodos (id, expediente_id)`; `FK_ms_causas_raiz_cat_estados_validacion_causa`; `CK_ms_causas_raiz_numero_causa (numero_causa >= 1)`; `CK_ms_causas_raiz_actualizacion`.
- **Índices:** `IX_ms_causas_raiz_causa_nodo_id (causa_nodo_id, expediente_id)`; `IX_ms_causas_raiz_estado_validacion_causa_id (estado_validacion_causa_id)`. En SQL Server se exige el índice único filtrado `UQ_ms_causas_raiz_causa_nodo_id (causa_nodo_id) WHERE causa_nodo_id IS NOT NULL` (D-106).

#### cat_medidas_cero_fallas

- **Propósito:** catálogo de las cinco medidas. Equivalente AS-IS: columnas de medidas del formato ACR.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |
| orden | smallint | No | No | No | | Posición |

- **Datos iniciales:** 1 Establecer condiciones básicas; 2 Restauración de deterioro; 3 Operación correcta; 4 Mejora puntos de diseño; 5 Entrenamiento. [HTML V14]
- **Restricciones:** `PK_cat_medidas_cero_fallas (id)`; `UQ_cat_medidas_cero_fallas_codigo`; `CK_cat_medidas_cero_fallas_actualizacion`.

#### config_causas_medidas

- **Propósito:** medidas marcadas por causa.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| causa_raiz_id | int | No | UK1 | No | FK a `ms_causas_raiz` | Causa |
| medida_cero_fallas_id | smallint | No | UK1 | No | FK a `cat_medidas_cero_fallas` | Medida |

- **Restricciones:** `PK_config_causas_medidas (id)`; `UQ_config_causas_medidas_causa_raiz_id_medida_cero_fallas_id`; `FK_config_causas_medidas_ms_causas_raiz`; `FK_config_causas_medidas_cat_medidas_cero_fallas`; `CK_config_causas_medidas_actualizacion`.
- **Índices:** `IX_config_causas_medidas_medida_cero_fallas_id (medida_cero_fallas_id)`.

#### cat_estados_validacion_causa

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | smallint | Sí | No | No | | Identificador |
| codigo | nvarchar(30) | No | Sí | No | | Código |
| nombre | nvarchar(100) | No | No | No | | Nombre |

- **Propósito y datos iniciales:** estados de validación de la causa: 1 Por verificar; 2 Verificada; 3 Descartada. [HTML V14]
- **Restricciones:** `PK_cat_estados_validacion_causa (id)`; `UQ_cat_estados_validacion_causa_codigo`; `CK_cat_estados_validacion_causa_actualizacion`.

#### ms_documentos

- **Propósito:** archivos que respaldan la validación de una causa o la documentación complementaria. El prototipo guarda solo el nombre; la capacidad de almacenamiento se define en el capítulo 8.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | No | No | FK a `ms_expedientes` | Expediente |
| causa_raiz_id | int | No | No | Sí | FK a `ms_causas_raiz`; solo para validación de causa | Causa respaldada |
| tipo_documento | nvarchar(30) | No | No | No | `CK`: `DOCUMENTACION_COMPLEMENTARIA` (Documentación complementaria), `VALIDACION_DE_CAUSA` (Validación de causa) | Al desactivar la validación se retiran solo los adjuntos `VALIDACION_DE_CAUSA` vinculados a esa causa (RN-ACR-12) |
| nombre_archivo | nvarchar(200) | No | No | No | No vacío | Nombre del archivo |

- **Restricciones:** `PK_ms_documentos (id)`; `FK_ms_documentos_ms_expedientes`; `FK_ms_documentos_ms_causas_raiz (causa_raiz_id, expediente_id)` a `ms_causas_raiz (id, expediente_id)`; `CK_ms_documentos_tipo_documento`; `CK_ms_documentos_causa (tipo_documento <> 'VALIDACION_DE_CAUSA' OR causa_raiz_id IS NOT NULL)`; `CK_ms_documentos_actualizacion`.
- **Índices:** `IX_ms_documentos_expediente_id (expediente_id)`; `IX_ms_documentos_causa_raiz_id (causa_raiz_id, expediente_id)`.

#### h_envios_propuestas

- **Propósito:** cada envío o reenvío de la propuesta.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | UK1 | No | FK a `ms_expedientes` | Expediente |
| numero_envio | smallint | No | UK1 | No | Consecutivo desde 1 | Número de envío |
| enviado_por | bigint | No | No | No | Referencia lógica a `seguridad.ms_usuario.id` | Responsable que envía |
| fecha_envio | date | No | No | No | | Fecha de envío |

- **Restricciones:** `PK_h_envios_propuestas (id)`; `UQ_h_envios_propuestas_expediente_id_numero_envio`; `CK_h_envios_propuestas_numero_envio (numero_envio >= 1)`; `FK_h_envios_propuestas_ms_expedientes`.
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.

#### h_decisiones_propuestas

- **Propósito:** decisión sobre un envío.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| envio_propuesta_id | int | No | Sí | No | FK a `h_envios_propuestas` | Envío decidido |
| decision_propuesta | nvarchar(20) | No | No | No | `CK`: `APROBADA` (Aprobada), `DEVUELTA` (Devuelta) | Decisión |
| decidido_por | bigint | No | No | No | Distinto del responsable del expediente | Quién decide |
| fecha_decision | date | No | No | No | | Fecha |
| motivo_devolucion | nvarchar(600) | No | No | Sí | Obligatorio si Devuelta | Motivo |

- **Restricciones:** `PK_h_decisiones_propuestas (id)`; `UQ_h_decisiones_propuestas_envio_propuesta_id`; `FK_h_decisiones_propuestas_h_envios_propuestas`; `CK_h_decisiones_propuestas_decision_propuesta`; `CK_h_decisiones_propuestas_motivo (decision_propuesta <> 'DEVUELTA' OR motivo_devolucion IS NOT NULL)`.
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.

#### ms_programaciones_eficacia

- **Propósito:** verificador y fecha de eficacia del plan, solo SIGTASA Calidad. La crea el Coordinador ACR al aprobar el plan y la modifica en ejecución (RN-ACR-25). El estado mostrado en el panel se calcula al consultar y no tiene columna.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| expediente_id | int | No | Sí | No | FK a `ms_expedientes`; solo origen Calidad | Expediente |
| verificador_id | bigint | No | No | No | Usuario habilitado del directorio; no necesita integrar el análisis; distinto de todos los responsables de acción | Verificador |
| fecha_eficacia | date | No | No | No | Igual o posterior al último compromiso vigente | Fecha de eficacia |
| designado_por | bigint | No | No | No | Coordinador ACR de Calidad | Quién designó |
| fecha_designacion | date | No | No | No | | Fecha de designación |
| verificador_original_id | bigint | No | No | Sí | | Verificador de la primera designación |
| fecha_eficacia_original | date | No | No | Sí | | Fecha de la primera designación |

- **Restricciones:** `PK_ms_programaciones_eficacia (id)`; `UQ_ms_programaciones_eficacia_expediente_id`; `FK_ms_programaciones_eficacia_ms_expedientes`; `CK_ms_programaciones_eficacia_actualizacion`. Las reglas entre filas (verificador distinto de los ejecutores, fecha posterior al último compromiso) se validan en la aplicación en una transacción (RN-ACR-25).

#### h_programaciones_eficacia_cambios

- **Propósito:** cambios de la designación con su motivo. Los valores nuevos de cada cambio son los anteriores del cambio siguiente o, en el último, la designación vigente.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | int | Sí | No | No | | Identificador interno |
| programacion_eficacia_id | int | No | No | No | FK a `ms_programaciones_eficacia` | Programación |
| verificador_anterior_id | bigint | No | No | No | | Verificador antes del cambio |
| fecha_eficacia_anterior | date | No | No | No | | Fecha antes del cambio |
| cambiado_por | bigint | No | No | No | | Quién cambió |
| fecha_cambio | date | No | No | No | | Fecha del cambio |
| motivo | nvarchar(600) | No | No | No | No vacío | Motivo del cambio |

- **Restricciones:** `PK_h_programaciones_eficacia_cambios (id)`; `FK_h_programaciones_eficacia_cambios_ms_programaciones_eficacia`.
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.
- **Índices:** `IX_h_programaciones_eficacia_cambios_programacion_eficacia_id (programacion_eficacia_id)`.

#### h_eventos_expediente

- **Propósito:** historial del expediente. El hecho se describe en `etiqueta`; el modelo aprobado no incluye un tipo codificado. Equivalente AS-IS: historial de cada origen.

| Campo | Tipo | PK | UK | NULL | Validaciones | Descripción |
|---|---|---|---|---|---|---|
| id | bigint | Sí | No | No | | Identificador interno |
| expediente_id | int | No | No | No | FK a `ms_expedientes` | Expediente |
| etiqueta | nvarchar(200) | No | No | No | | Etiqueta del hecho |
| actor_id | bigint | No | No | No | Referencia lógica a `seguridad.ms_usuario.id`; persona o cuenta de servicio | Quién lo ejecuta: persona, proceso de recepción o proceso de retorno |
| fecha_evento | date | No | No | No | Fecha de Lima | Fecha del hecho |
| comentario | nvarchar(max) | No | No | Sí | | Comentario |

- **Restricciones:** `PK_h_eventos_expediente (id)`; `FK_h_eventos_expediente_ms_expedientes`. La inmutabilidad se implementa sin operaciones de modificación ni eliminación en el servicio (RN-ACR-27).
- **Auditoría:** tabla de solo inserción; lleva únicamente `creado_por` y `creado_el`.
- **Índices:** `IX_h_eventos_expediente_expediente_id (expediente_id, id)`.
