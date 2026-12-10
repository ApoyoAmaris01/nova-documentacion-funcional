# Anexo A. Contratos de integración con los sistemas de origen

Este anexo define a nivel funcional qué datos intercambian el módulo y los sistemas de origen. No fija protocolos ni formatos de mensaje. En esta versión el intercambio es simulado; los contratos quedan definidos para conectarlos después. [ACR-IC Q9] [ACR-FE Q5]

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
| sistema_origen | Texto: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías, SHO | Sí | Sistema que deriva el caso | Expediente.Sistema de origen |
| referencia_origen | Texto, máximo 60 caracteres | Sí | Identificador del caso en el origen | Expediente.Referencia de origen |
| titulo | Texto | Sí | Título del problema | Expediente.Título |
| descripcion | Texto largo | Sí | Descripción del problema | Expediente.Descripción informada por el origen |
| clasificacion | Texto | Sí | Clasificación en el origen, por ejemplo No conformidad Mayor | Expediente.Clasificación de origen |
| enfoque | Texto (CALIDAD, MEDIO_AMBIENTE, SEGURIDAD_Y_SALUD) | No | Enfoque informado por el origen; si falta se resuelve por RN-ACR-IO-22 | Expediente.enfoque_id |
| forma_registro | Texto | No | Ejecución de auditoría, Registro manual, Carga masiva u otra | Expediente.Forma de registro |
| fecha_registro | Fecha y hora | No | Solo SIGTASA Calidad: fecha y hora de Lima del registro, base del plazo de elaboración; si falta, el módulo usa el instante de recepción (B-41) | Plazo del expediente |
| unidad_operativa | Texto | Sí | Unidad operativa del caso | Expediente.Unidad operativa |
| area_responsable | Texto | Sí | Área responsable | Expediente.Área responsable |
| reportante | Texto | Sí | Quien reporta en el origen | Expediente.Reportante |
| responsable | Entero de 64 bits (`seguridad.ms_usuario.id`) | No | Identificador del usuario habilitado recibido del origen; en SHO es el responsable que SHO resolvió por área | Expediente.responsable_id y Asignación |
| contexto | Objeto con los campos del contexto del origen | No | Norma, auditoría o monitoreo según el origen | Contexto del origen |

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
| Unidad operativa y área | unidad_operativa, area_responsable | Expediente |
| Descripción | descripcion | Expediente.Descripción informada por el origen |
| Responsable del ACR | responsable (identificador de Seguridad NOVA) | Expediente.responsable_id y Asignación |
| Reportante | reportante | Expediente.Reportante |
| Fecha de registro | fecha_registro | Base de la fecha de gatillado y del plazo (RN-ACR-IO-07) |
| Fecha de vencimiento | No se guarda | La fecha límite la calcula el módulo (B-41) |
| Referencia de auditoría | contexto.auditoria_codigo | Contexto del origen |
| Referencia del antecedente | contexto.referencia_antecedente | Contexto del origen |
## A.3 Contrato de consulta del ACR vinculado (vista en espejo)

| Elemento | Tipo | Descripción |
|---|---|---|
| Entrada: sistema_origen y referencia_origen | Texto | Identifican el caso; para SSOMA, Auditorías consulta con SIGTASA SSOMA y el código del evento |
| Salida: codigo_acr | Texto | Código del expediente |
| Salida: responsable | Texto | Nombre visible del Responsable del ACR | 
| Salida: responsable_id | Entero de 64 bits | Identificador de Seguridad NOVA del responsable vigente; nulo sin asignación |
| Salida: estado | Texto | Uno de los seis estados |
| Salida: causas | Lista | Causas raíz del análisis aprobado; vacía mientras el expediente no tiene el plan aprobado |
| Salida: plan | Lista | Acciones con responsable, fecha compromiso vigente y original, y progreso |
| Salida: evidencias | Lista | Evidencias con versión, estado y nivel |
| Salida: resultados | Objeto | Avance, adherencia y fecha de cierre si el expediente está Cerrado |
| Salida: fecha_presentacion y cumplimiento_plazo | Fecha y Texto | Fecha del primer envío y estado del plazo de elaboración |
| Salida: reprogramaciones | Lista | Reprogramaciones aprobadas por acción, con la fecha original y la vigente |
| Salida: evaluaciones | Lista | Decisiones de las evaluaciones local y corporativa por evidencia |
| Salida: fechas_cumplimiento | Lista | Fecha efectiva de cumplimiento de cada acción Completada |
| Salida: verificador y fecha_eficacia | Texto y Fecha | Vigentes; solo SIGTASA Calidad |
| Salida si no existe | Texto | Indicación de que no hay un ACR para esa referencia |

Para SIGTASA SSOMA, el consumo de la consulta es indirecto mediante SIGTASA Auditorías. En Medio Ambiente, la funcionalidad de verificación de eficacia de Auditorías puede consultar el hallazgo y los datos del expediente vinculado (causas, plan y resultados); la interfaz definitiva corresponde a la adecuación funcional de Auditorías.

## A.4 Contrato de comunicación del resultado

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| codigo_acr | Texto | Sí | Código del expediente cerrado |
| sistema_origen y referencia_origen | Texto | Sí | Caso del origen |
| estado | Texto | Sí | Cerrado |
| fecha_cierre | Fecha | Sí | Fecha de cierre |
| tipo_retorno | Texto | Sí | PAC completado, Plan aprobado con verificador, Plan completado con verificador, Resultado de cierre disponible o Resultado vinculado al evento |
| acciones | Lista | Sí | Acciones con su estado Completada y su fecha de cumplimiento |
| verificador y fecha_eficacia | Texto y Fecha | Solo SIGTASA Calidad | Designación vigente al cierre |
| evidencias | Lista | Solo SIGTASA Calidad | Evidencias de las acciones con su versión, estado y nivel |
| resultados | Objeto | Solo SIGTASA Calidad | Avance, adherencia, fecha de cierre y resultados de las evaluaciones local y corporativa |
| controles | Lista de identificadores `CTRL-<código ACR>-<n>` | Solo SHO | Controles vinculados |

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
