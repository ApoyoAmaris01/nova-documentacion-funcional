# Anexo A. Contratos de integración con los sistemas de origen

El Repositorio Digital es un servicio de ACR, no un sistema de origen. Su ficha funcional está en la sección 8.4. Los intercambios de este anexo no incorporan archivos, identificadores del repositorio ni acceso a este servicio por esa integración.

Este anexo es el contrato funcional de referencia para implementar ACR: define qué recibe, qué devuelve y cómo valida cada intercambio. No fija protocolos ni formatos de mensaje. En esta versión el intercambio es simulado; el cierre del contrato de ACR no indica que las conexiones con los orígenes estén activas ni que sus adaptaciones estén homologadas. [ACR-IC Q9] [ACR-FE Q5] D-90 [DEF. ANALISTA 16/12/2026]

## A.0 Plantilla de ficha de contrato funcional por origen

Se completa una ficha por origen funcional. Se reutilizan los campos comunes de A.2 y se documenta cómo los aporta cada origen, sin copiar el contrato común. Si interviene otro sistema, se distingue el origen funcional del sistema que efectivamente envía o recibe. Los métodos entre paréntesis indican la intención del intercambio; Arquitectura define el protocolo, las rutas, el formato y la autenticación.

| Dato de cabecera | Qué registrar |
|---|---|
| Origen funcional e interlocutor | Dueño del caso y sistema con el que ACR intercambia datos, si son distintos |
| Fuentes y validación | Documento, diccionario o estructura de ejemplo anonimizada que acredite los datos de ambos lados; rol que valida la ficha |
| Versión y estado | Versión funcional vigente acordada entre ambas partes, fecha de entrada en vigor y alcance real, simulado o por construir |

La versión es un dato de la ficha, no un campo obligatorio del mensaje. La derivación, la consulta y la comunicación de hitos se procesan con el contrato vigente. ACR y la contraparte acuerdan el alcance y la entrada en vigor de cualquier cambio antes de aplicarlo; un cambio incompatible requiere una versión nueva. Si el intercambio no es compatible con el contrato admitido, el receptor informa el motivo sin crear ni modificar registros de negocio. En las comunicaciones iniciadas por ACR no se reintenta automáticamente ese rechazo (RNF-ACR-14 y RNF-ACR-15). [DEF. ANALISTA 14/12/2026]

| Operación | Qué debe quedar definido |
|---|---|
| **Derivación (POST del origen a ACR)** | Hecho que genera el envío; campos que ACR requiere y campo real del origen que aporta cada dato; clave del caso y comportamiento ante reenvíos; respuesta por creación, vinculación existente o rechazo y qué hace el origen con ella |
| **Consulta para el espejo (GET del origen a ACR)** | Identificadores de consulta, alcance permitido, datos visibles por estado y respuesta ante un expediente no vinculado; el origen consulta sin modificar el expediente ni disparar su flujo |
| **Comunicación de hitos (POST de ACR al receptor)** | Una ficha de operación por hito que el receptor deba procesar: condición de emisión, datos que necesita, registro que vincula o actualiza, acción que ejecuta y qué permanece bajo gestión de ACR. El contrato de cada receptor define la identificación del hito, la forma de confirmación y los códigos de respuesta. Los reenvíos conservan la identificación y no duplican el efecto; los fallos y reintentos siguen RNF-ACR-14 |

**Mapa de datos por operación.** Se usa una fila por campo de la solicitud, respuesta o notificación, según corresponda. Si el mismo dato cambia de nombre, representación funcional o catálogo entre sistemas, se registra la correspondencia explícita.

| Mensaje | Campo real del emisor | Campo del receptor y uso o destino | Tipo, límites y valores | Obligatorio, opcional o condicional | Transformación o comportamiento si falta o es inválido | Fuente |
|---|---|---|---|---|---|---|
| Solicitud, respuesta o notificación | Nombre en el sistema que aporta el dato | Nombre y dato que se guarda, se muestra o se usa en una regla | Tipo funcional, unidad, longitud, catálogo o zona horaria, según corresponda | Condición de obligatoriedad y tratamiento de nulos | Correspondencia entre valores, rechazo, advertencia u otro tratamiento documentado | Referencia verificable de ambos lados |

**Resultados por operación.** Registrar por cada resultado la condición que lo produce, los datos de respuesta, el efecto en cada sistema y qué hace el emisor a continuación. Cuando corresponda, incluir rechazo con su motivo y literal, reenvío del mismo caso o hito, ausencia de expediente, versión incompatible y fallos transitorios o permanentes. Los mensajes visibles al usuario se referencian en el Anexo D.

**Cierre del contrato de ACR.** Para implementar el módulo, rigen las operaciones y reglas de A.1 a A.4. Las solicitudes incompletas o incompatibles se tratan según A.2 y RNF-ACR-15. Los campos obligatorios, límites y resultados de un reenvío no cambian porque un origen todavía no pueda aportarlos. Las propuestas de los orígenes que no están aprobadas no amplían este contrato.

**Homologación antes de conectar cada origen.** Después de implementar ACR y antes de activar la integración real, el dueño de cada origen valida la ficha correspondiente. Se contrasta el mapeo con ejemplos ficticios de éxito, rechazo y reenvío, y se comprueba qué hace el receptor con cada hito. Los puntos pendientes se siguen en PA-01 a PA-03 y en el Anexo B; no se consideran acuerdos ya confirmados. Cualquier cambio al contrato de ACR se acuerda entre ambas partes según D-71. D-90 [DEF. ANALISTA 16/12/2026]

## A.1 Operaciones

| Operación | Quién la inicia | Quién responde | Reglas |
|---|---|---|---|
| Derivar caso | Sistema de origen | Módulo ACR | RN-ACR-IO-01, RN-ACR-IO-02, RN-ACR-IO-03 |
| Consultar ACR vinculado | Sistema de origen; Auditorías en nombre de SSOMA | Módulo ACR | RN-ACR-IO-11, RN-ACR-IO-12 |
| Comunicar resultado | Módulo ACR | Sistema de origen; Auditorías si el origen funcional es SSOMA | RN-ACR-IO-08, RN-ACR-IO-09 |
| Comunicar aprobación del plan | Módulo ACR | SIGTASA Calidad | RN-ACR-IO-21 |
| Actualizar responsable | SIGTASA Calidad | Módulo ACR | RN-ACR-IO-20 |
| Resolver usuario y perfil | Módulo ACR | Seguridad NOVA | RN-ACR-29 |
| Buscar personas por nombre o cargo | Módulo ACR | Directorio de personas | RN-ACR-14 |

## A.2 Contrato común de derivación

| Campo | Tipo | Obligatorio | Descripción | Origen del dato en el módulo |
|---|---|---|---|---|
| sistema_origen | Texto: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías, SHO | Sí | Origen funcional del caso; para SSOMA el emisor es SIGTASA Auditorías | Expediente.Sistema de origen |
| referencia_origen | Texto, máximo 60 caracteres | Sí | Identificador del caso en el origen | Expediente.Referencia de origen |
| titulo | Texto, máximo 200 caracteres | Sí | Título del problema | Expediente.Título |
| descripcion | Texto largo | Sí | Descripción del problema | Expediente.Descripción informada por el origen |
| clasificacion | Texto, máximo 100 caracteres | Sí | Clasificación en el origen, por ejemplo No conformidad Mayor | Expediente.Clasificación de origen |
| enfoque | Texto (CALIDAD, MEDIO_AMBIENTE, SEGURIDAD_Y_SALUD) | No | Enfoque informado por el origen; si falta se resuelve por RN-ACR-IO-22 | Expediente.enfoque_id |
| forma_registro | Texto de hasta 100 caracteres | No | Ejecución de auditoría, Registro manual, Carga masiva u otra | Expediente.Forma de registro |
| fecha_registro | Fecha y hora | No | Solo SIGTASA Calidad: fecha y hora de Lima del registro, base del plazo de elaboración; si falta, el módulo usa el instante de recepción (B-41) | Plazo del expediente |
| unidad_operativa_id | Entero de 64 bits (`bigint`) | Sí | Identificador existente en `ms_unidades_operativas.id`; no se recibe el nombre en su lugar | Expediente.Identificador de unidad operativa; ACR resuelve y conserva el nombre al registrar |
| area_responsable | Texto, máximo 100 caracteres | Sí | Área responsable | Expediente.Área responsable |
| reportante | Texto, máximo 100 caracteres | Sí | Quien reporta en el origen | Expediente.Reportante |
| responsable | Entero de 64 bits (`seguridad.ms_usuario.id`) | No | Identificador del usuario habilitado recibido del origen; en SHO es el responsable que SHO resolvió por área | Expediente.responsable_id y Asignación |
| contexto | Objeto con los campos del contexto del origen | No | Norma, auditoría o monitoreo según el origen | Contexto del origen |

La decisión de derivar pertenece al origen. El módulo exige que se informe la clasificación, la conserva tal como se recibe y no la compara con una lista de casos elegibles (RN-ACR-IO-13). Si llega un responsable válido, las fechas de asignación se registran según RN-ACR-03; el origen no envía esas fechas.

El enfoque se determina por RN-ACR-IO-22: Calidad y SHO tienen correspondencia fija; SSOMA y Auditorías informan el enfoque o su norma permite resolverlo conforme a la correspondencia conocida. Si no se puede determinar, el expediente se conserva con enfoque nulo.

Campos del objeto contexto:

| Origen | Campos |
|---|---|
| SIGTASA Calidad | norma_nombre, norma_version, norma_clausula (requisito), norma_proceso (proceso), unidad_negocio, fuente_hallazgo, auditoria_codigo (referencia de auditoría, cuando corresponda), referencia_antecedente (cuando es un nuevo tratamiento) |
| SIGTASA Auditorías | norma_nombre, norma_version, norma_clausula, norma_proceso, auditoria_codigo, auditoria_tipo |
| SHO | monitoreo_agente, monitoreo_ges, monitoreo_riesgo, monitoreo_fecha, monitoreo_fecha_recepcion |
| SIGTASA SSOMA | Sin campos de contexto propios confirmados: el código del evento viaja como `referencia_origen` y la norma del hallazgo (ISO 45001 o ISO 14001), como contexto del contrato de Auditorías (B-37). El módulo no recibe el anexo de incidentes y accidentes |

El responsable es opcional. Si falta o el identificador no corresponde a un usuario habilitado, se crea el expediente Pendiente de asignación, sin responsable vinculado, y se avisa al Coordinador ACR del origen. Si el identificador informado es inválido y el resto del contrato es válido, se acepta la recepción y se devuelve el código y estado del expediente con el motivo "Responsable no válido: expediente pendiente de asignación." (RN-ACR-IO-03, DECISIÓN D-45).

Un contrato sin alguno de los ocho campos obligatorios se rechaza con "Contrato incompleto: falta <campo>." y no crea expediente. [RN-ACR-IO-02]

Si `unidad_operativa_id` no es un entero válido del contrato o no existe en el maestro, ACR devuelve «Identificador de unidad operativa no válido.» y no crea expediente. Esta versión del contrato se acuerda con cada origen antes de activar su conexión (D-71, D-90 y D-100).

Si el origen informado no está registrado o está inactivo, o si un campo supera su máximo, el módulo devuelve al emisor el motivo específico del Anexo D y no crea expediente ni trunca datos. El emisor debe corregir el envío o coordinar la habilitación del origen, según corresponda, antes de reenviar. [RN-ACR-IO-02] [DEF. ANALISTA 14/12/2026]

Respuesta del módulo: código ACR, resultado (Expediente creado o Ya vinculado), estado y fecha de gatillado. [BITÁCORA TR-02]

Ejemplos con datos ficticios:

| Origen | referencia_origen | clasificacion | Responsable | Contexto |
|---|---|---|---|---|
| SIGTASA Auditorías | HAL-2026-049 | No conformidad Mayor | Sin responsable | Auditoría AUD-2026-033, tipo Interna, ISO 9001 versión 2015, cláusula 8.5.2 |
| SIGTASA Calidad | CAL-2026-040 | No Conformidad Menor | Con responsable | Auditoría interna, ISO 9001 versión 2015, requisito 8.6, proceso Control y liberación de producto terminado |
| SHO | MON-2026-109 | Monitoreo ocupacional | Predeterminado por área | Agente Polvo, GES Operarios de Almacén, riesgo Alto |
| SIGTASA SSOMA | SSO-2026-042 | Incidente/Accidente, sujeta a la confirmación del contrato (B-39) | Sin responsable | Evento SSO-2026-042; hallazgo en SIGTASA Auditorías bajo ISO 45001 |

[HTML V14]

### A.2.1 Información de entrada de SIGTASA Calidad
Calidad envía las clasificaciones No Conformidad Menor, Mayor, Crítica y Seria; la Oportunidad de Mejora y las observaciones que no requieren ACR no se envían. La denominación técnica, el tipo y la obligatoriedad se homologan con el contrato vigente de Calidad (B-41).
| Información de Calidad | Campo del contrato | Dónde se guarda en el módulo |
|---|---|---|
| Identificador del hallazgo | referencia_origen | Expediente.Referencia de origen |
| Clasificación | clasificacion | Expediente.Clasificación de origen |
| Fuente del hallazgo | contexto.fuente_hallazgo | Contexto del origen |
| Método de registro | forma_registro | Expediente.Forma de registro |
| Norma, requisito y proceso | contexto.norma_nombre, norma_version, norma_clausula, norma_proceso | Contexto del origen |
| Unidad de negocio | contexto.unidad_negocio | Contexto del origen, como texto |
| Unidad operativa y área | unidad_operativa, area_responsable | Expediente; `unidad_operativa` conserva el nombre guardado al registrar, no la descripción vigente del maestro |
| Descripción | descripcion | Expediente.Descripción informada por el origen |
| Responsable del ACR | responsable (identificador de Seguridad NOVA) | Expediente.responsable_id y Asignación |
| Reportante | reportante | Expediente.Reportante |
| Fecha de registro | fecha_registro | Base de la fecha de gatillado y del plazo (RN-ACR-IO-07) |
| Fecha de vencimiento | No se guarda | La fecha límite la calcula el módulo (B-41) |
| Referencia de auditoría | contexto.auditoria_codigo | Contexto del origen |
| Referencia del antecedente | contexto.referencia_antecedente | Contexto del origen |
## A.3 Contrato de consulta del ACR vinculado (vista en espejo)

La tabla define la consulta de Calidad, Auditorías y SSOMA. El alcance se determina por el origen funcional del expediente, no por el sistema que hace la consulta. Para SHO, aplica exclusivamente el alcance descrito después de la tabla. La consulta no reemplaza la comunicación de hitos del Anexo A.4.

| Elemento | Tipo | Descripción |
|---|---|---|
| Entrada: sistema_origen y referencia_origen | Texto | Identifican el caso; para SSOMA, Auditorías consulta con SIGTASA SSOMA y el código del evento |
| Salida: codigo_acr | Texto | Código del expediente |
| Salida: responsable | Texto | Nombre visible del Responsable del ACR | 
| Salida: responsable_id | Entero de 64 bits | Identificador de Seguridad NOVA del responsable vigente; nulo sin asignación |
| Salida: estado | Texto | Uno de los seis estados |
| Salida: causas | Lista | Causas raíz del análisis aprobado; vacía mientras el expediente no tiene el plan aprobado |
| Salida: plan | Lista | Desde la aprobación: acciones con responsable, fechas compromiso vigente y original, y progreso |
| Salida: evidencias | Lista | Desde la aprobación: resumen con versión, estado y nivel; no incluye archivos |
| Salida: resultados | Objeto | Desde la aprobación: avance y cumplimiento de acciones, incluida la adherencia según RN-ACR-SA-19 (al corte en abiertos y final en Cerrado). Si el expediente está Cerrado, también incluye el resultado y la fecha de cierre |
| Salida: fecha_presentacion y cumplimiento_plazo | Fecha y Texto | Fecha del primer envío y estado del plazo de elaboración; SIGTASA Calidad (RN-ACR-IO-21) |
| Salida: reprogramaciones | Lista | Solo Calidad y Auditorías: reprogramaciones aprobadas por acción, con la fecha original y la vigente |
| Salida: evaluaciones | Lista | Solo Calidad y Auditorías en expedientes de su propio origen: decisiones local y corporativa asociadas a la evidencia y al número de su versión enviada, incluidas las versiones anteriores. No se incluyen versiones En preparación |
| Salida: fechas_cumplimiento | Lista | Solo Calidad y Auditorías: fecha efectiva de cumplimiento de cada acción Completada |
| Salida: verificador y fecha_eficacia | Texto y Fecha | Vigentes; solo SIGTASA Calidad |
| Salida si no existe | Texto | Indicación de que no hay un ACR para esa referencia |

Para Calidad y Auditorías, la salida de evidencias incluye el número, el estado y, si está en revisión, el nivel de cada versión enviada. Las decisiones se vinculan a la versión que se revisó. La ampliación no aplica cuando Auditorías consulta en nombre de SSOMA. No se devuelven archivos, enlaces ni identificadores del Repositorio Digital. D-83 [DEF. ANALISTA 16/12/2026]

**Alcance de SHO · Higiene Ocupacional (D-69).** SHO consulta directamente por el origen funcional SHO y la referencia de origen. El código ACR recibido identifica el vínculo en SHO. [DEF. ANALISTA 14/12/2026]

| Disponible desde | Datos de consulta |
|---|---|
| Creación del expediente | Código ACR, estado y fecha límite de presentación calculada por ACR (RN-ACR-IO-07) |
| Asignación | Responsable vigente; sin valor mientras no esté asignado |
| Plan aprobado | Código de cada control vinculado a una acción, compromiso vigente y progreso. Las causas raíz aprobadas son opcionales |
| Cierre | Resultado y fecha de cierre |

No se devuelven evidencias ni archivos. Consultar el expediente no crea controles ni inicia la reprogramación del monitoreo; la comunicación de hitos se define por separado.

Para SIGTASA SSOMA, el consumo de la consulta es indirecto mediante SIGTASA Auditorías. En Medio Ambiente, la funcionalidad de verificación de eficacia de Auditorías puede consultar el hallazgo y los datos del expediente vinculado (causas, plan y resultados); la interfaz definitiva corresponde a la adecuación funcional de Auditorías.

## A.4 Contrato de comunicación del resultado

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| codigo_acr | Texto | Sí | Código del expediente cerrado |
| sistema_origen y referencia_origen | Texto | Sí | Caso del origen |
| estado | Texto | Sí | Cerrado |
| fecha_cierre | Fecha | Sí | Fecha de cierre |
| tipo_retorno | Texto | Sí | PAC completado, Plan completado con verificador, Resultado de cierre disponible o Resultado vinculado al evento. La comunicación de aprobación de Calidad se define aparte en A.4.1 |
| acciones | Lista | Sí | Acciones con su estado Completada y su fecha de cumplimiento |
| verificador y fecha_eficacia | Texto y Fecha | Solo SIGTASA Calidad | Designación vigente al cierre |
| evidencias | Lista | Solo SIGTASA Calidad | Última versión aprobada de cada evidencia de las acciones, con su número y estado |
| resultados | Objeto | Solo SIGTASA Calidad | Avance, adherencia final según RN-ACR-SA-19, fecha de cierre y decisiones local y corporativa correspondientes solo a las versiones informadas |
| controles | Lista de identificadores `CTRL-<código ACR>-<n>` | Solo SHO | Controles vinculados |

El cierre para Auditorías conserva el retorno PAC completado, sin detalle de evidencias ni evaluaciones. Ese detalle se consulta en el espejo del Anexo A.3. El retorno a Calidad no incluye versiones anteriores y ningún retorno incluye archivos, enlaces ni identificadores del Repositorio Digital. En el retorno a Calidad, cada decisión se asocia a la evidencia y al número de su última versión aprobada. La representación de la identidad de la evidencia en espejo y cierre se homologa según B-85. D-83 y D-94 [DEF. ANALISTA 16/12/2026]

### A.4.1 Comunicación de la aprobación del plan (SIGTASA Calidad)
| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| codigo_acr | Texto | Sí | Código del expediente |
| sistema_origen y referencia_origen | Texto | Sí | Hallazgo de Calidad |
| tipo_retorno | Texto | Sí | Plan aprobado con verificador |
| aprobado_por y fecha_aprobacion | Texto y Fecha | Sí | Quién aprobó y cuándo |
| causas | Lista | Sí | Causas raíz identificadas |
| acciones | Lista | Sí | Acciones con su causa, descripción, tipo, responsable de ejecución y fecha compromiso |
| verificador y fecha_eficacia | Texto y Fecha | Sí | Designación del plan |
Un expediente devuelto no genera esta comunicación. Calidad genera una única SAC vinculada al plan aprobado y no una por acción. Reiterar la misma aprobación no crea otro registro en el módulo ni otra SAC. [DEF. ANALISTA 04/12/2026]
### A.4.2 Actualización del responsable (SIGTASA Calidad)
Calidad comunica el nuevo responsable mediante el campo `responsable` (identificador de Seguridad NOVA) de un hallazgo vinculado. El módulo acepta el cambio si el expediente está Pendiente de asignación, En elaboración u Observado y el identificador corresponde a un usuario habilitado. Si falta o es inválido, devuelve "Responsable no válido: actualización rechazada." y conserva el responsable vigente, si existe. Rechaza el cambio con un error de contrato en los demás estados. Si el Coordinador ACR reasigna en el módulo, el responsable vigente queda disponible para Calidad en la consulta (A.3). El cambio no reinicia el plazo. [RN-ACR-IO-20]
Si el expediente estaba Pendiente de asignación y la actualización es válida, queda En elaboración. El módulo registra ambas fechas según RN-ACR-03 y muestra al nuevo responsable el aviso «ACR asignado para elaborar». La actualización no cambia el gatillado ni el plazo. [RN-ACR-IO-20] [DEF. ANALISTA 10/12/2026]

Qué hace el origen con el resultado: [BITÁCORA AUD-05, CAL-04, SHO-05, SSO-04]

| Origen | Acción del origen |
|---|---|
| SIGTASA Auditorías | Habilita la designación del verificador y la fecha y el envío de la evaluación en su funcionalidad de verificación de eficacia; la conclusión es única por PAC |
| SIGTASA Calidad | Con la aprobación genera una única SAC vinculada al plan; consulta el seguimiento; al cierre continúa con la verificación de eficacia por acción, registra los resultados, concluye y gestiona el tratamiento posterior, incluido un nuevo hallazgo con la referencia del antecedente |
| SHO | Gestiona la reprogramación del monitoreo en su propio sistema |
| SIGTASA SSOMA | Auditorías recibe Resultado vinculado al evento con el origen funcional SIGTASA SSOMA y el código del evento; lo pone a disposición de SSOMA para el informe y, en Medio Ambiente, para su propia verificación de eficacia. SSOMA conserva la gestión y cierre del evento |

## A.5 Contrato de usuario y perfil (Seguridad NOVA)

| Elemento | Descripción | Estado |
|---|---|---|
| Identificador de usuario | Entero que identifica a la persona; es la referencia lógica `seguridad.ms_usuario.id` | Simulado |
| Nombre visible | Nombre que se muestra junto al perfil | Simulado |
| Perfiles efectivos | Uno o más perfiles del usuario en el módulo, que determinan visibilidad y operaciones; los permisos son la unión de los perfiles | Simulado con el selector "Simular perfil", que activa un perfil a la vez |
| Alcance organizacional | Origen o nivel de revisión que el perfil puede ver | Simulado |

Seguridad NOVA resuelve el acceso con el usuario, el perfil vigente, el rol vigente, el permiso vigente, la interfaz y la acción, con exclusiones y excepciones, y permite varias asignaciones de perfil por usuario. Se diferencia acceso general, alcance organizacional y asignación específica sobre el registro: el módulo valida las tres según la operación. [ESTÁNDAR FUNCIONAL NOVA §8] [ESTÁNDAR DATOS NOVA §9]
