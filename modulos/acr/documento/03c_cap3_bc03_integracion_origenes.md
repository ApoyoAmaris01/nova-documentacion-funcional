## 3.3 BC03 · Integración con orígenes

### 3.3.1 Descripción del dominio

- **Responsabilidad y propósito:** recibir los casos que derivan los sistemas de origen con un contrato común, evitar duplicados, parametrizar las reglas que cambian por origen y retornar el resultado cuando el expediente se cierra. [EVENTSTORMING #01, #10] [BITÁCORA TR-01, TR-02]
- **Límites del contexto:** BC03 no analiza ni da seguimiento. Tampoco modifica los sistemas de origen: todo cambio de pantallas, nuevos gatilladores, retornos o reglas particulares de un origen requiere una evaluación aparte. [BITÁCORA BK-07]
- **Reglas generales:** el origen decide qué situación requiere ACR; el módulo recibe, no decide. El módulo conserva solo los datos comunes de contexto; los datos especializados se consultan en el origen. En esta versión el intercambio es simulado, pero el contrato queda definido para conectarlo después. [ACR-IC Q9]

### 3.3.2 Entidades principales

#### Origen

**Definición:** sistema que deriva casos al módulo y parámetros que cambian de un origen a otro. [BITÁCORA TR-01]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Nombre del sistema de origen | Texto: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías, SHO | Sí | Catálogo | HTML V14 |
| Plazo de elaboración en días | Entero | Sí | Catálogo (parámetro) | DEF. ANALISTA 04/12/2026 |
| Plazo en días hábiles | Booleano | Sí | Catálogo (parámetro); falso significa días calendario | DEF. ANALISTA 04/12/2026 |
| Hora de corte del plazo | Hora | No | Catálogo (parámetro) | DEF. ANALISTA 04/12/2026 |
| Verificación de eficacia designada desde el módulo | Booleano | Sí | Catálogo (parámetro) | BITÁCORA CAL-03, AUD-05 |
| Genera control en el origen al aprobar | Booleano | Sí | Catálogo (parámetro) | BITÁCORA SHO-03 |
| Activo | Booleano | Sí | Catálogo | ESTÁNDAR DATOS NOVA §8 |

Valores iniciales de los parámetros: [DEF. ANALISTA 04/12/2026] [HTML V14]

| Origen | Plazo de elaboración | Eficacia designada desde el módulo | Genera control en el origen |
|---|---|---|---|
| SIGTASA SSOMA | 5 días hábiles | No | No |
| SIGTASA Calidad | 15 días calendario | Sí | No |
| SIGTASA Auditorías | 15 días calendario | No | No |
| SHO | 7 días calendario | No | Sí |

Hora de corte del plazo: solo SIGTASA Calidad, 17:00; los demás orígenes no tienen. [DEF. ANALISTA 04/12/2026]
**Identificadores:** clave primaria interna; clave única `Nombre del sistema de origen`.

**Relaciones:** 1:N con Nivel de revisión del origen; 1:N con Expediente ACR.

**Invariantes:** el plazo de elaboración es un entero mayor que cero; solo SIGTASA Calidad tiene la eficacia designada desde el módulo (RN-ACR-IO-09).

**Ciclo de vida:** catálogo con estados Activo e Inactivo; no se elimina un origen con expedientes.

**Operaciones clave:** consultar, parametrizar (por soporte).

#### Nivel de revisión del origen

**Definición:** etapa de evaluación de evidencias de un origen, con su orden. [BITÁCORA AUD-04, CAL-02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Origen | Referencia | Sí | Catálogo | HTML V14 |
| Nombre del nivel | Texto | Sí | Catálogo | HTML V14 |
| Orden | Entero desde 1 | Sí | Catálogo | HTML V14 |

Valores iniciales: SIGTASA SSOMA, 1 Local y 2 Corporativa; SIGTASA Calidad, 1 Local y 2 Corporativa; SIGTASA Auditorías, 1 Local y 2 Corporativa; SHO, 1 Higiene Ocupacional. [HTML V14]

**Identificadores:** clave primaria interna; clave única `Origen` más `Orden`.

**Relaciones:** N:1 con Origen.

**Invariantes:** el orden es consecutivo desde 1 dentro de cada origen y todo origen activo tiene al menos un nivel de revisión (RN-ACR-SA-07).

**Ciclo de vida:** catálogo.

**Operaciones clave:** consultar.

#### Caso recibido

**Definición:** mensaje de derivación que llegó al módulo, con su resultado de procesamiento. Permite auditar y evitar duplicados. [BITÁCORA TR-02] [HTML V14]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Origen | Referencia | Sí | Origen | HTML V14 |
| Referencia de origen | Texto (máximo 60 caracteres) | Sí | Origen | HTML V14 |
| Fecha y hora de recepción | Fecha y hora | Sí | Sistema | HTML V14 |
| Resultado | Texto: Expediente creado, Ya vinculado | Sí | Sistema | HTML V14 |
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Contenido del contrato recibido | Texto largo | Sí | Origen | Anexo A |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Expediente.

**Invariantes:** un reenvío de la misma pareja origen y referencia no crea otro expediente (RN-ACR-IO-01).

**Ciclo de vida:** se crea una vez por recepción; no cambia.

**Operaciones clave:** registrar, consultar.

#### Retorno al origen

**Definición:** comunicación del resultado y del estado del ACR al sistema de origen cuando el expediente se cierra y, en SIGTASA Calidad, también cuando se aprueba el plan. [EVENTSTORMING #10] [DEF. ANALISTA 04/12/2026]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Origen | Referencia | Sí | Sistema | HTML V14 |
| Fecha y hora del retorno | Fecha y hora | Sí | Sistema | HTML V14 |
| Tipo de retorno | Texto: PAC completado, Plan aprobado con verificador, Plan completado con verificador, Resultado de cierre disponible, Resultado vinculado al evento | Sí | Sistema | BITÁCORA AUD-05, CAL-04, SHO-05, SSO-04 |
| Verificador | Texto | No (solo Calidad) | Sistema | BITÁCORA CAL-03 |
| Fecha de eficacia | Fecha | No (solo Calidad) | Sistema | BITÁCORA CAL-03 |
| Resultado del envío | Texto: Simulado | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Expediente` más `Tipo de retorno`.

**Relaciones:** 1:N con Expediente: uno por tipo de retorno, y como máximo dos en SIGTASA Calidad (plan aprobado y plan completado).

**Invariantes:** se genera una vez por tipo: al cerrar el expediente y, en SIGTASA Calidad, también al aprobar el plan; reiterar la misma aprobación no genera otro registro (RN-ACR-IO-08, RN-ACR-IO-21).

**Ciclo de vida:** se crea al aprobar el plan (Calidad) o al cierre; en esta versión su resultado es Simulado.

**Operaciones clave:** generar, consultar.

### 3.3.3 Objetos de valor

| Objeto de valor | Atributos | Regla |
|---|---|---|
| Contrato común de derivación | Sistema de origen, referencia, título, descripción, clasificación, forma de registro, responsable opcional, contexto del origen | Ver Anexo A |
| Resultado de cierre | Código ACR, estado, fecha de cierre, acciones completadas, tipo de retorno | Se calcula al cerrar |

### 3.3.4 Reglas de negocio del dominio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-ACR-IO-01 | Un caso derivado se identifica por la pareja sistema de origen y referencia de origen. Un reenvío de la misma pareja no crea otro expediente: conserva el expediente y su fecha de gatillado e informa "Hallazgo ya vinculado: se conserva el expediente y su fecha de gatillado". | Validación | BITÁCORA TR-02; HTML V14 | Firme |
| RN-ACR-IO-02 | El contrato común exige ocho campos: sistema de origen, referencia de origen (máximo 60 caracteres), título, descripción, clasificación, unidad operativa, área responsable y reportante. La forma de registro, el contexto del origen, el responsable y el enfoque informado son opcionales (RN-ACR-IO-22). La forma de registro admite hasta 100 caracteres; si se supera, se rechaza la derivación sin crear expediente ni truncar el valor (Anexo A.2). Si falta la referencia, el módulo informa "Indica la referencia de origen."; si falta cualquier otro campo obligatorio, rechaza el contrato con "Contrato incompleto: falta <campo>." y no crea expediente. | Validación | HTML V14; DEF. ANALISTA 03/12/2026; [DEF. ANALISTA 16/12/2026]; D-95 | Firme |
| RN-ACR-IO-03 | El caso puede llegar con o sin responsable. El campo opcional `responsable` contiene el identificador entero de usuario de Seguridad NOVA (`seguridad.ms_usuario.id`). El módulo valida que corresponda a un usuario habilitado. Con identificador válido, el expediente nace En elaboración y se registra "Responsable recibido del hallazgo"; sin identificador o con identificador que no corresponde a un usuario habilitado, nace Pendiente de asignación, sin responsable vinculado, y se avisa al Coordinador ACR del origen. Si el identificador fue informado pero es inválido, la recepción se acepta cuando el resto del contrato es válido y se devuelve el motivo al origen. Una falla al consultar Seguridad se trata como error de procesamiento (CU-ACR-01 FE-04). | Política | BITÁCORA TR-03, AUD-02; HTML V14; DECISIÓN D-45 | Firme |
| RN-ACR-IO-04 | En SHO el contrato trae el responsable ya resuelto por área, que SHO determina; el módulo no guarda una tabla de áreas y responsables. El Coordinador ACR puede reasignarlo. Si SHO no envía un responsable válido según RN-ACR-IO-03, el expediente nace Pendiente de asignación y el Coordinador ACR de SHO asigna. | Política | EVENTSTORMING #02; HTML V14; DEF. ANALISTA 03/12/2026 | Firme |
| RN-ACR-IO-05 | El módulo conserva los datos comunes de contexto y no replica los datos propios del origen. Los datos de SHO sirven de contexto y no son campos obligatorios para los demás orígenes. | Política | BITÁCORA TR-02, SHO-02 | Firme |
| RN-ACR-IO-06 | No existe alta manual de observaciones sin ACR. El módulo solo recibe casos que el origen determina que requieren análisis. | Política | BITÁCORA TR-02, BK-01 | Firme |
| RN-ACR-IO-07 | El plazo de elaboración y presentación del ACR depende del origen funcional del expediente y se parametriza en el catálogo de orígenes: SIGTASA Auditorías, 15 días calendario; SIGTASA Calidad, 15 días calendario (RN-CAL-19 de su documento funcional); SIGTASA SSOMA, 5 días hábiles, tanto en eventos de Seguridad como de Medio Ambiente; SHO, 7 días calendario. Un expediente de SIGTASA SSOMA que llega por SIGTASA Auditorías usa el plazo de SIGTASA SSOMA y no el de Auditorías. El plazo corre desde la fecha de gatillado, sin contar ese día: el primer día del plazo es el siguiente. Los días hábiles son de lunes a viernes mientras no se defina un calendario hábil (B-38). La fecha límite es la fecha de gatillado más el plazo y vence al terminar ese día con el corte diario de la hora de Lima (RN-ACR-IO-17). En SIGTASA Calidad la fecha de gatillado es la fecha base: si el registro (fecha y hora de Lima que envía Calidad: la finalización de la ejecución de la auditoría en hallazgos internos, el registro en hallazgos manuales y la confirmación de la carga válida en cargas masivas) es hasta las 17:00 inclusive, la fecha base es ese día; si es posterior, es el día siguiente. El plazo vence a las 23:59 de la fecha base más quince días calendario. La asignación, la reasignación y la devolución no reinician el plazo, y la designación del verificador no modifica la fecha de presentación ni el cumplimiento del plazo. Todo origen tiene un plazo mayor que 0. El plazo de presentación vence en la fecha límite y no existe otra meta de plazo. Este plazo es independiente del tiempo de evaluación de la propuesta, del plazo de cada acción, de la revisión de evidencias y de la verificación de eficacia. | Cálculo | DEF. ANALISTA 03/12/2026 y 04/12/2026; BITÁCORA TR-04 | Nuevo NOVA |
| RN-ACR-IO-08 | Al cerrarse el expediente, el módulo retorna el resultado y el estado al origen, que continúa su flujo. En esta versión el retorno es simulado, queda registrado y no falla. Cuando se conecte el origen, una falla del retorno sigue la política de RNF-ACR-14: hasta P-13 reintentos automáticos con las esperas de P-14 ante un fallo transitorio; si el fallo es permanente o se agotan los reintentos, se genera un reporte para consulta de soporte (P-15) y queda pendiente de reencolado manual; el expediente sigue Cerrado y ningún perfil del módulo ve un mensaje de error, porque el actor es el sistema. En SIGTASA Calidad el módulo también pone a disposición el plan aprobado al confirmar la aprobación (RN-ACR-IO-21). | Política | EVENTSTORMING #10; HTML V14; DECISIÓN D-68 | Firme |
| RN-ACR-IO-09 | Contenido del retorno por origen: SIGTASA Auditorías, PAC completado, que habilita la designación del verificador y la fecha y la evaluación en la funcionalidad de verificación de eficacia de Auditorías, con conclusión única por PAC; SIGTASA Calidad, plan completado con el verificador y la fecha de eficacia vigentes, designados en el módulo, y la evaluación de eficacia por acción se hace en Calidad; SHO, resultado de cierre disponible, y SHO gestiona la reprogramación del monitoreo en su sistema; SIGTASA SSOMA, un único retorno de tipo Resultado vinculado al evento, enviado a SIGTASA Auditorías con el origen funcional SIGTASA SSOMA y el código del evento como referencia. Auditorías hace disponible el resultado para SSOMA; en Medio Ambiente también lo consume para su propia verificación de eficacia. | Política | BITÁCORA AUD-05, CAL-03, CAL-04, SHO-05, SSO-04; HTML V14; DECISIÓN D-48 | Firme |
| RN-ACR-IO-10 | La evaluación de la eficacia no se realiza en el módulo ni condiciona el cierre del ACR. Si el resultado no es eficaz, el origen conserva el antecedente y gestiona el reproceso según sus reglas, por ejemplo la versión sucesora vinculada de SIGTASA Auditorías. La verificación de eficacia depende del origen funcional: el Coordinador ACR de SIGTASA Calidad designa el verificador y la fecha en el módulo al aprobar el plan (RN-ACR-25) y Calidad ejecuta la verificación por acción, registra sus resultados, concluye y gestiona el tratamiento posterior, sin que el módulo modifique la designación tras el cierre; SIGTASA Auditorías designa y ejecuta en su funcionalidad de verificación de eficacia, cuando corresponde, consultando el hallazgo, las causas y el plan de acción completado; SIGTASA SSOMA con enfoque de Seguridad (ISO 45001) no tiene verificación de eficacia; SIGTASA SSOMA con enfoque de Medio Ambiente (ISO 14001) utiliza la funcionalidad de verificación de eficacia de SIGTASA Auditorías, que consume la información del hallazgo y los resultados del ACR; la interfaz propia del origen se define en su adecuación funcional; en SHO no está contemplada en el alcance vigente. El módulo no tiene interfaz propia de verificación de eficacia salvo la designación de Calidad. El verificador por acción es backlog. | Política | BITÁCORA FL-06, AUD-06; DEF. ANALISTA 03/12/2026; DECISIÓN D-48 | Nuevo NOVA |
| RN-ACR-IO-11 | Cada origen puede consultar en espejo los datos del ACR vinculado según el alcance del Anexo A.3, sin modificarlo ni duplicar su gestión. Calidad, Auditorías y SSOMA consultan los datos básicos del expediente y, desde la aprobación, las causas, el plan, el avance, el cumplimiento y el resumen de evidencias sin archivos; al cierre, el resultado y la fecha. Calidad y Auditorías consultan además las reprogramaciones aprobadas, los resultados de las evaluaciones local y corporativa y las fechas efectivas de cumplimiento por acción. Solo Calidad consulta la designación de eficacia que se registra en ACR. Para SHO, la consulta devuelve código, estado y fecha límite de presentación desde la creación, y responsable desde su asignación; con el plan aprobado devuelve el código, compromiso vigente y progreso de los controles vinculados, y opcionalmente las causas raíz aprobadas; al cierre devuelve resultado y fecha de cierre. No devuelve evidencias ni archivos a SHO. Para expedientes con origen funcional SIGTASA SSOMA, SIGTASA Auditorías realiza la consulta en su nombre con la pareja SIGTASA SSOMA y código del evento y solo obtiene el alcance básico de SSOMA. La autorización se limita al expediente vinculado y no otorga permisos de gestión a usuarios de Auditorías. En esta versión es conceptual y no tiene pantallas del origen. | Política | HTML V14; DEF. ANALISTA 04/12/2026; DECISIONES D-69 y D-70 | Firme |
| RN-ACR-IO-12 | Un caso de SIGTASA SSOMA por incidente o accidente llega al módulo por la ruta vigente: evento en SIGTASA SSOMA (INC/ACC), hallazgo vinculado en SIGTASA Auditorías y expediente en el módulo. El hallazgo se genera bajo la norma del enfoque del evento (ISO 45001 para Seguridad y Salud en el Trabajo, ISO 14001 para Medio Ambiente) y conserva el vínculo con el evento original; su clasificación contractual definitiva está pendiente (B-39). El origen funcional del expediente es SIGTASA SSOMA aunque SIGTASA Auditorías sea el gatillador inmediato: el módulo registra SIGTASA SSOMA como sistema de origen, con el código del evento como referencia de origen, y los roles de gestión, el plazo y los niveles de revisión son los de SIGTASA SSOMA; un Coordinador ACR de SIGTASA Auditorías no gestiona ese expediente. El módulo no administra el ciclo de vida del evento, no duplica su información ni elabora el Informe de Investigación, que es de SIGTASA SSOMA. La trazabilidad entre evento, hallazgo y expediente se conserva con las referencias existentes y no se agrega un atributo nuevo mientras el contrato (B-37) no lo exija. La consulta y retorno de resultados también se canalizan por SIGTASA Auditorías (RN-ACR-IO-09 y RN-ACR-IO-11). La integración directa de SIGTASA SSOMA con el módulo es backlog (BK-03) y no forma parte del alcance vigente. | Política | BITÁCORA SSO-02; DEF. ANALISTA 03/12/2026 y 04/12/2026; DECISIÓN D-48 | Nuevo NOVA |
| RN-ACR-IO-13 | Cada sistema de origen decide qué casos requieren ACR y los deriva. Para los hallazgos propios de SIGTASA Auditorías y SIGTASA Calidad, Menor, Mayor, Crítica y Seria son criterios de derivación del origen, no una lista de validación del módulo. El módulo valida el contrato común y conserva la clasificación enviada sin volver a evaluar si el caso requiere ACR. La oportunidad de mejora y las observaciones que el origen determina que no requieren ACR no se derivan. | Política | BITÁCORA AUD-01; ACR-FE Q9; DEF. ANALISTA 10/12/2026 | Firme |
| RN-ACR-IO-14 | El cierre del expediente ACR es distinto del cierre del evento de incidente o accidente en SIGTASA SSOMA. Para eventos de Seguridad el origen cierra el evento cuando están las acciones y el informe completos; esta condición no se generaliza a otros orígenes. La disponibilidad de los resultados del análisis aprobado para el Informe de Investigación no equivale a la finalización de las acciones ni a la verificación de eficacia. El cierre del expediente es independiente de la conclusión de eficacia, del cierre del hallazgo, del cierre del evento y de los documentos propios del origen. | Política | BITÁCORA SSO-05 | Firme |
| RN-ACR-IO-15 | Las reglas particulares de reprogramación, aprobación y eficacia de cada origen no se homologan: el módulo las parametriza por origen y no impone una regla transversal nueva. | Política | BITÁCORA FL-01, FL-04, CAL-05, AUD-07, SHO-05 | Firme |
| RN-ACR-IO-16 | El módulo vincula los controles de SHO al plan (un control por acción) y no gestiona de forma independiente los controles de SHO. | Política | BITÁCORA SHO-03, BK-04 | Firme |
| RN-ACR-IO-17 | Las fechas se guardan en UTC. Los plazos se calculan y se muestran en la hora de Lima (UTC-5), con corte diario. | Política | ACR-FE Q19 | Nuevo NOVA |
| RN-ACR-IO-18 | El código del expediente es `ACR-AAAA-NNN`. AAAA es el año de la fecha de gatillado en la hora de Lima. NNN es un número consecutivo por año, común a todos los orígenes, que empieza en 001 cada 1 de enero; tiene tres dígitos como mínimo y si supera 999 sigue con más dígitos (`ACR-2026-1000`) sin rechazar el caso. El código se asigna al crear el expediente, no cambia y no se repite aunque dos recepciones lleguen a la vez. Un reenvío de un caso ya vinculado no consume número. | Cálculo | HTML V14; DEF. ANALISTA 04/12/2026 | Nuevo NOVA |
| RN-ACR-IO-19 | La clasificación de origen es la tipificación del registro que desencadena el expediente y se conserva como la envía el origen: SIGTASA Auditorías, No Conformidad Menor, Mayor, Crítica y Seria; SIGTASA Calidad, No Conformidad Menor, Mayor, Crítica y Seria; SIGTASA SSOMA, la que fije el contrato del hallazgo generado por el evento (B-39); SHO, la información del diagnóstico de higiene ocupacional. El módulo no la homologa en un catálogo transversal, no incorpora gatilladores nuevos y la clasificación no determina qué secciones del análisis están disponibles. Las observaciones que no requieren ACR y su tratamiento directo permanecen en el backlog. | Política | DEF. ANALISTA 04/12/2026; BITÁCORA BK-01 | Nuevo NOVA |
| RN-ACR-IO-20 | Contrato de entrada de SIGTASA Calidad. Los hallazgos de Calidad con clasificación No Conformidad Menor, Mayor, Crítica o Seria generan un expediente; Calidad determina la clasificación y la necesidad de ACR, y el módulo conserva la clasificación recibida sin modificarla. Cualquiera sea la forma de registro (ejecución de auditoría interna, auditoría externa, registro manual, carga masiva o nuevo hallazgo por el tratamiento posterior en Calidad), el origen funcional es SIGTASA Calidad. Además de los campos de RN-ACR-IO-02, el contrato lleva la fuente del hallazgo, la norma, el requisito, el proceso, la unidad de negocio, la referencia de auditoría y la del antecedente cuando corresponden, y la fecha y hora de registro que es la base del plazo; su denominación técnica, tipo y obligatoriedad se homologan con el contrato vigente de Calidad (B-41). Con identificador válido del responsable del hallazgo, el expediente nace En elaboración sin asignación adicional; si falta o es inválido, aplica RN-ACR-IO-03. Un cambio de responsable autorizado antes de la aprobación usa el mismo identificador y se mantiene sincronizado entre ambos sistemas con trazabilidad y sin reiniciar el plazo. Si el nuevo identificador falta o no corresponde a un usuario habilitado, se rechaza la actualización con error de contrato y se conserva el responsable vigente, si existe. La aprobación bloquea la reasignación. Un nuevo tratamiento por falta de eficacia llega como un expediente nuevo con la referencia del antecedente y no reabre el cerrado. El módulo no duplica los maestros corporativos ni la gestión del hallazgo. | Política | DEF. ANALISTA 04/12/2026 | Nuevo NOVA |
| RN-ACR-IO-21 | Contrato de salida hacia SIGTASA Calidad. Calidad dispone de la vinculación para consultar el expediente de cada hallazgo y el módulo pone la información a su disposición en cuatro hitos. Recepción: identificador del expediente y del hallazgo, responsable vigente, estado, fecha de presentación (la del primer envío) y cumplimiento del plazo de elaboración (RN-ACR-20). Aprobación: al confirmar la aprobación con la designación válida, identificador del expediente y del hallazgo, fecha y responsable de la aprobación, causas raíz, acciones con su descripción, tipo, responsable de ejecución y fecha compromiso, y verificador y fecha de eficacia; este hito permite a Calidad generar una única SAC vinculada al plan aprobado, un ACR devuelto no la genera y reiterar la misma aprobación no duplica registros. Seguimiento: estado, causas y acciones aprobadas, responsables, fechas compromiso originales y vigentes, reprogramaciones aprobadas, estado de las acciones, evidencias, resultados de las evaluaciones local y corporativa, fechas efectivas de cumplimiento, avance, adherencia, y verificador y fecha de eficacia vigentes. Cierre: identificador del expediente y del hallazgo, estado final, fecha de cierre, plan completado, resultados y evidencias, y verificador y fecha de eficacia vigentes. La gestión del plan, de las evidencias, de las revisiones local y corporativa y de las reprogramaciones se hace solo en el módulo; la SAC es informativa y de consulta respecto del ACR, no duplica esas funciones y conserva las propias de Calidad, y el módulo no crea una interfaz Espejo ni duplica la información. El cierre permite a Calidad continuar con la verificación de eficacia por acción y no es por sí mismo una conclusión de eficacia ni el cierre del hallazgo. El mecanismo técnico se define en el diseño de integración. | Política | DEF. ANALISTA 04/12/2026 | Nuevo NOVA |
| RN-ACR-IO-22 | El enfoque del expediente es una dimensión de consulta transversal, independiente de su sistema de origen y clasificación. El catálogo tiene tres valores: Calidad, Medio Ambiente y Seguridad y Salud. SIGTASA Calidad se identifica como Calidad y SHO como Seguridad y Salud. SIGTASA SSOMA se identifica por el enfoque del evento recibido (Medio Ambiente o Seguridad y Salud); SIGTASA Auditorías por el enfoque del hallazgo. El origen puede informar el código del enfoque en el contrato. Si falta, se utiliza la correspondencia confirmada de la norma: ISO 9001 con Calidad, ISO 14001 con Medio Ambiente e ISO 45001 con Seguridad y Salud. Para Calidad y SHO prevalece la correspondencia fija del origen. Para SSOMA y Auditorías, si no hay enfoque determinable o si los datos recibidos son contradictorios, se conserva el valor nulo (Sin enfoque informado en consulta), se registra la información de origen y se incluye el expediente en las consultas sin filtro de enfoque. No se rechaza un contrato válido solo por falta de enfoque. Se confirma con cada origen la correspondencia de las demás normas y el campo contractual (B-46). El enfoque no altera gatilladores, plazos, autorizaciones ni las reglas de eficacia vigentes; se conserva en el expediente al recibir el caso. | Política | DECISIÓN D-47 | Nuevo NOVA |

**Validación de origen, unidad operativa y longitud (RN-ACR-IO-02).** El módulo rechaza la derivación sin crear expediente si el origen informado no está registrado o está inactivo, si `unidad_operativa_id` no es un entero válido del contrato o no existe en el maestro compartido, o si un campo excede su longitud máxima (Anexo A.2). Devuelve al emisor el motivo específico del Anexo D y no trunca datos. Para una unidad existente, conserva el identificador y el nombre del maestro al crear el expediente. Un cambio posterior del nombre no modifica el expediente. [DEF. ANALISTA 14/12/2026] [DEF. ANALISTA 17/12/2026 · D-100]

**Primera asignación comunicada por SIGTASA Calidad (RN-ACR-IO-20).** Si el expediente está Pendiente de asignación y el identificador recibido es válido, el módulo cambia el estado a En elaboración, registra las fechas según RN-ACR-03 y muestra al nuevo responsable el aviso «ACR asignado para elaborar» (RN-ACR-30). La fecha de gatillado y el plazo no cambian. [DEF. ANALISTA 10/12/2026]

**Alcance de versiones por contrato (RN-ACR-IO-09 y RN-ACR-IO-11).** Calidad y Auditorías consultan, para sus propios expedientes, todas las versiones enviadas y las decisiones por versión, sin incluir las versiones En preparación. Al cierre, Calidad recibe solo la última versión aprobada de cada evidencia y sus decisiones, mientras que Auditorías recibe PAC completado sin ese detalle. Los alcances de SSOMA y SHO no cambian. Cada decisión se asocia a su evidencia y al número de versión dentro de esa evidencia, no al número por sí solo. D-83 y D-94 [DEF. ANALISTA 16/12/2026]

### 3.3.5 Eventos del dominio

| Evento | Qué lo dispara | Consumidores | Consecuencia | Payload conceptual |
|---|---|---|---|---|
| Caso derivado recibido | El origen envía el contrato común | BC03, BC01 | Se crea el expediente o se informa que ya está vinculado | Contrato común (Anexo A) |
| Resultado comunicado al origen | Cierre del expediente | BC03, EXT02 | El origen retorna su flujo y realiza la evaluación que corresponda | Resultado de cierre (Anexo A) |
| Parámetro de origen modificado | Soporte cambia un parámetro | BC03 | Los expedientes nuevos usan el valor nuevo; los existentes conservan el plazo con el que nacieron | Origen, parámetro, valor |

### 3.3.6 Recursos comunes y proyecciones externas

| Recurso | Propietario | Uso en el módulo | Estado del contrato |
|---|---|---|---|
| Usuario y perfil efectivo | Seguridad NOVA | Identifica a quien actúa y su perfil | Simulado con selector de perfil |
| Directorio de personas (nombre y cargo) | Directorio corporativo | Responsables, integrantes y verificadores | Lista ficticia en esta versión |
| Evento de incidente o accidente | SIGTASA SSOMA | Referencia de origen del expediente (código del evento) y vínculo del resultado para el informe; el vínculo con el hallazgo lo conserva SIGTASA Auditorías | Referencia lógica por identificador |
| Hallazgo, SAC y PAC | SIGTASA Auditorías y SIGTASA Calidad | Referencia de origen y retorno al cierre | Referencia lógica por identificador |
| Monitoreo y registro de controles | SHO | Contexto del caso y control vinculado | Referencia lógica por identificador |

[ESTÁNDAR DATOS NOVA §9] [BITÁCORA TR-02]
