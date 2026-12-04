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
| Plazo de elaboración en días calendario | Entero | Sí | Catálogo (parámetro) | DEF. ANALISTA 03/12/2026 |
| Verificación de eficacia designada desde el módulo | Booleano | Sí | Catálogo (parámetro) | BITÁCORA CAL-03, AUD-05 |
| Genera control en el origen al aprobar | Booleano | Sí | Catálogo (parámetro) | BITÁCORA SHO-03 |
| Activo | Booleano | Sí | Catálogo | ESTÁNDAR DATOS NOVA §8 |

Valores iniciales de los parámetros: [DEF. ANALISTA 03/12/2026] [HTML V14]

| Origen | Plazo de elaboración | Eficacia designada desde el módulo | Genera control en el origen |
|---|---|---|---|
| SIGTASA SSOMA | 7 días calendario | No | No |
| SIGTASA Calidad | 7 días calendario | Sí | No |
| SIGTASA Auditorías | 7 días calendario | No | No |
| SHO | 7 días calendario | No | Sí |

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

Valores iniciales: SIGTASA SSOMA, 1 Revisión SSOMA; SIGTASA Calidad, 1 Local y 2 Corporativa; SIGTASA Auditorías, 1 Local y 2 Corporativa; SHO, 1 Higiene Ocupacional. [HTML V14]

**Identificadores:** clave primaria interna; clave única `Origen` más `Orden`.

**Relaciones:** N:1 con Origen.

**Invariantes:** el orden es consecutivo desde 1 dentro de cada origen (RN-ACR-SA-07).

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

**Definición:** comunicación del resultado y del estado del ACR al sistema de origen cuando el expediente se cierra. [EVENTSTORMING #10]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Origen | Referencia | Sí | Sistema | HTML V14 |
| Fecha y hora del retorno | Fecha y hora | Sí | Sistema | HTML V14 |
| Tipo de retorno | Texto: PAC completado, Plan completado con verificador, Resultado de cierre disponible, Resultado vinculado al evento | Sí | Sistema | BITÁCORA AUD-05, CAL-04, SHO-05, SSO-04 |
| Verificador | Texto | No (solo Calidad) | Sistema | BITÁCORA CAL-03 |
| Fecha de eficacia | Fecha | No (solo Calidad) | Sistema | BITÁCORA CAL-03 |
| Resultado del envío | Texto: Simulado | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Expediente`.

**Relaciones:** 1:1 con Expediente.

**Invariantes:** se genera una sola vez, al cerrar el expediente (RN-ACR-IO-08).

**Ciclo de vida:** se crea al cierre; en esta versión su resultado es Simulado.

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
| RN-ACR-IO-02 | El contrato común exige ocho campos: sistema de origen, referencia de origen (máximo 60 caracteres), título, descripción, clasificación, unidad operativa, área responsable y reportante. La forma de registro, el contexto del origen y el responsable son opcionales. Si falta la referencia, el módulo informa "Indica la referencia de origen."; si falta cualquier otro campo obligatorio, rechaza el contrato con "Contrato incompleto: falta <campo>." y no crea expediente. | Validación | HTML V14; DEF. ANALISTA 03/12/2026 | Firme |
| RN-ACR-IO-03 | El caso puede llegar con o sin responsable. Con responsable, el expediente nace En elaboración y se registra "Responsable recibido del hallazgo"; sin responsable, nace Pendiente de asignación y el Coordinador ACR asigna. | Política | BITÁCORA TR-03, AUD-02; HTML V14 | Firme |
| RN-ACR-IO-04 | En SHO el contrato trae el responsable ya resuelto por área, que SHO determina; el módulo no guarda una tabla de áreas y responsables. El Coordinador ACR puede reasignarlo. Si SHO no envía responsable, el expediente nace Pendiente de asignación y el Coordinador ACR de SHO asigna. | Política | EVENTSTORMING #02; HTML V14; DEF. ANALISTA 03/12/2026 | Firme |
| RN-ACR-IO-05 | El módulo conserva los datos comunes de contexto y no replica los datos propios del origen. Los datos de SHO sirven de contexto y no son campos obligatorios para los demás orígenes. | Política | BITÁCORA TR-02, SHO-02 | Firme |
| RN-ACR-IO-06 | No existe alta manual de observaciones sin ACR. El módulo solo recibe casos que el origen determina que requieren análisis. | Política | BITÁCORA TR-02, BK-01 | Firme |
| RN-ACR-IO-07 | El plazo de elaboración del ACR es de 7 días calendario desde el gatillado, parametrizable por origen; todo origen tiene un plazo mayor que 0. El primer día hábil después del gatillado es una meta referencial a la que se apunta; no se exige ni genera estado vencido. La fecha límite es la fecha de gatillado más el plazo. | Cálculo | DEF. ANALISTA 03/12/2026; BITÁCORA TR-04 | Nuevo NOVA |
| RN-ACR-IO-08 | Al cerrarse el expediente, el módulo retorna el resultado y el estado al origen, que continúa su flujo. En esta versión el retorno es simulado y queda registrado. | Política | EVENTSTORMING #10; HTML V14 | Firme |
| RN-ACR-IO-09 | Contenido del retorno por origen: SIGTASA Auditorías, PAC completado, que habilita en la SAC la designación del verificador y la fecha y el envío de la evaluación, con conclusión única por PAC; SIGTASA Calidad, plan completado con el verificador y la fecha de eficacia designados en el módulo, y la evaluación de eficacia por acción se hace en Calidad; SHO, resultado de cierre disponible, y SHO gestiona la reprogramación del monitoreo en su sistema; SIGTASA SSOMA, resultado vinculado al evento de incidente o accidente para el informe. | Política | BITÁCORA AUD-05, CAL-03, CAL-04, SHO-05, SSO-04; HTML V14 | Firme |
| RN-ACR-IO-10 | La evaluación de la eficacia no se realiza en el módulo ni condiciona el cierre del ACR. Si el resultado no es eficaz, el origen conserva el antecedente y gestiona el reproceso según sus reglas, por ejemplo la versión sucesora vinculada de SIGTASA Auditorías. | Política | BITÁCORA FL-06, AUD-06; DEF. ANALISTA 03/12/2026 | Nuevo NOVA |
| RN-ACR-IO-11 | Cada origen puede consultar, en vista en espejo, el responsable, el estado, las causas raíz del análisis aprobado, el plan, las evidencias y los resultados del ACR vinculado, incluidos el avance y el cumplimiento de las acciones, sin duplicar su gestión. En esta versión es conceptual y no tiene pantallas del origen. | Política | HTML V14; DEF. ANALISTA 04/12/2026 | Firme |
| RN-ACR-IO-12 | Un caso de SIGTASA SSOMA por incidente o accidente llega al módulo de forma indirecta. Cuando el evento requiere ACR, se genera en SIGTASA Auditorías un hallazgo clasificado como No Conformidad Mayor bajo la norma del enfoque del evento (ISO 45001 para Seguridad y Salud en el Trabajo, ISO 14001 para Medio Ambiente), que conserva el vínculo con el evento original. Auditorías gatilla el ACR y el módulo registra SIGTASA SSOMA como sistema de origen, con el código del evento como referencia de origen. Se distingue el sistema donde nació el evento (SIGTASA SSOMA), el que gatilla el ACR (SIGTASA Auditorías) y el que lo trata (el módulo). El módulo no administra el ciclo de vida del evento ni el Informe de Investigación, y SIGTASA SSOMA consulta el ACR asociado según RN-ACR-IO-11. La integración directa de SIGTASA SSOMA con el módulo es backlog (BK-03) y no forma parte del alcance vigente. | Política | BITÁCORA SSO-02; DEF. ANALISTA 03/12/2026 y 04/12/2026 | Nuevo NOVA |
| RN-ACR-IO-13 | Requieren ACR en SIGTASA Auditorías las no conformidades de clasificación Menor, Mayor, Crítica y Seria. El caso se gatilla desde Auditorías. | Política | BITÁCORA AUD-01; ACR-FE Q9 | Firme |
| RN-ACR-IO-14 | El cierre del expediente ACR es distinto del cierre del evento de incidente o accidente en SIGTASA SSOMA. Para eventos de Seguridad el origen cierra el evento cuando están las acciones y el informe completos; esta condición no se generaliza a otros orígenes. La disponibilidad de los resultados del análisis aprobado para el Informe de Investigación no equivale a la finalización de las acciones ni a la verificación de eficacia. | Política | BITÁCORA SSO-05 | Firme |
| RN-ACR-IO-15 | Las reglas particulares de reprogramación, aprobación y eficacia de cada origen no se homologan: el módulo las parametriza por origen y no impone una regla transversal nueva. | Política | BITÁCORA FL-01, FL-04, CAL-05, AUD-07, SHO-05 | Firme |
| RN-ACR-IO-16 | El módulo vincula los controles de SHO al plan (un control por acción) y no gestiona de forma independiente los controles de SHO. | Política | BITÁCORA SHO-03, BK-04 | Firme |
| RN-ACR-IO-17 | Las fechas se guardan en UTC. Los plazos se calculan y se muestran en la hora de Lima (UTC-5), con corte diario. | Política | ACR-FE Q19 | Nuevo NOVA |
| RN-ACR-IO-18 | El código del expediente es `ACR-AAAA-NNN`. AAAA es el año de la fecha de gatillado en la hora de Lima. NNN es un número consecutivo por año, común a todos los orígenes, que empieza en 001 cada 1 de enero; tiene tres dígitos como mínimo y si supera 999 sigue con más dígitos (`ACR-2026-1000`) sin rechazar el caso. El código se asigna al crear el expediente, no cambia y no se repite aunque dos recepciones lleguen a la vez. Un reenvío de un caso ya vinculado no consume número. | Cálculo | HTML V14; DEF. ANALISTA 04/12/2026 | Nuevo NOVA |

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
