## 3.6 ADT · Auditores

### 3.6.1 Descripción del dominio

- **Responsabilidad y propósito:** comprende la Gestión de Auditores (ficha profesional, habilitaciones, formación y experiencia) y la Evaluación de Auditores (desempeño en las auditorías en que participaron). Tiene nueve entidades conceptuales: Auditor, Habilitación, Formación, Experiencia, Solicitud de evaluación, Evaluación de auditor, Cuestionario, Criterio y Respuesta.
- **Límites del contexto:** ADT no crea usuarios ni perfiles (NOVA Seguridad), no registra trabajadores (Tablas generales), no asigna equipos, no solicita evaluaciones ni envía informes (PLA). La habilitación de un auditor es independiente de su perfil de acceso.
- **Reglas generales:** todo auditor es un trabajador de TASA; las funciones de auditoría se asignan en cada auditoría y no son perfiles de NOVA Seguridad; solo se evalúa a quienes tuvieron participación en una auditoría y nunca al Observador. [DECISIÓN D-30] [DECISIÓN D-16] [DECISIÓN D-84] [BITÁCORA F12-3.3.11]

### 3.6.2 Entidades principales

#### Auditor

**Definición:** ficha profesional de un trabajador que puede integrar un equipo auditor. No es un usuario ni un perfil. [BITÁCORA CU-AU-07-01] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Trabajador | Referencia a Trabajador | Sí; único | Usuario que registra | DECISIÓN D-30; DECISIÓN D-64 |
| Nombres, cargo y Unidad Operativa | Datos del trabajador, solo de consulta; la Unidad Operativa es informativa | No se registran en la ficha | Tablas generales | DECISIÓN D-64; BITÁCORA F16-3.5.7 |
| Identidad de usuario | Referencia a Usuario de NOVA Seguridad | Necesaria para operar en el sistema | NOVA Seguridad | MODELO UNIFICADO |
| Estado | Activo o Inactivo | Sí | Usuario | BITÁCORA F16-3.5.13 |
| Motivo de inactivación | Texto largo | Sí al inactivar | Usuario | BITÁCORA F05-3.5.12; CU-AU-07-01 |

Son cuatro cosas distintas: el trabajador (Tablas generales), su usuario (NOVA Seguridad), su ficha profesional y sus habilitaciones. Registrar una ficha no crea un perfil ni otorga permisos de acceso a NOVA; toda operación en el sistema valida la identidad y los permisos efectivos del usuario. [DEF. ANALISTA 22/12/2026]

La ficha es única y compartida por las normas en las que el auditor está habilitado. La Unidad Operativa donde trabaja es informativa: no restringe su participación en auditorías de otras Unidades Operativas. [SESIÓN BASC 10/07/2026, 2:00:36 a 2:01:30] [BITÁCORA F16-3.5.7]

**Identificadores:** clave primaria interna; el trabajador es único.

**Relaciones:** 1:N con Habilitación, Formación y Experiencia; las participaciones en auditorías se consultan en PLA.

**Invariantes:** una persona tiene una sola ficha; una ficha inactiva no se ofrece para nuevas asignaciones y conserva su historial, participaciones y evaluaciones. (RN-AU-ADT-02, RN-AU-ADT-04)

**Ciclo de vida:**

| N.º | Estado origen | Estado destino | Evento | Regla |
|---|---|---|---|---|
| 1 | Sin ficha | Activo | Registro de la ficha | RN-AU-ADT-01, RN-AU-ADT-02 |
| 2 | Activo | Inactivo | Inactivación con motivo | RN-AU-ADT-04 |
| 3 | Inactivo | Activo | Reactivación | RN-AU-ADT-04 |

```mermaid
stateDiagram-v2
    [*] --> Activo: Registrar ficha
    Activo --> Inactivo: Inactivar con motivo
    Inactivo --> Activo: Reactivar
```

**Operaciones clave:** registrar, modificar, inactivar, reactivar, buscar y consultar el perfil (formación, experiencia y auditorías finalizadas).

#### Habilitación

**Definición:** autorización profesional de un auditor para actuar en una función y una norma. [BITÁCORA F16-3.5.6] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditor | Referencia a Auditor | Sí | Sistema | MODELO UNIFICADO |
| Norma | Referencia a Norma | Sí | Usuario | BITÁCORA F16-3.5.4 |
| Función habilitada | Auditor Líder o Auditor | Sí; admite varias por auditor | Usuario | BITÁCORA F16-3.5.6; F16-3.5.19 y F16-3.5.20 |
| Estado | Vigente o Retirada | Sí | Sistema | MODELO UNIFICADO; DEF. ANALISTA 22/12/2026; Anexo B, B-51 |

**Identificadores:** clave primaria interna; la combinación de auditor, norma y función no se repite.

**Relaciones:** N:1 con Auditor y con Norma.

**Invariantes:** tener varias habilitaciones no permite desempeñar más de una función vigente en una misma auditoría (reglas de equipo de PLA); el Observador no requiere ficha ni habilitación. (RN-AU-ADT-03)

**Ciclo de vida:** Vigente y Retirada. Retirar una habilitación afecta solo esa norma y función, no inactiva la ficha. **Operaciones clave:** habilitar, consultar y retirar la habilitación.

#### Formación

**Definición:** curso y certificado que sustenta la preparación del auditor. En pantalla se presenta como «certificados». [BITÁCORA F16-3.5.7] [BITÁCORA F05-3.5.8]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Norma | Referencia a Norma | Sí | Usuario | BITÁCORA F05-3.5.8 |
| Curso | Interpretación de la norma o Auditor interno | Sí | Usuario | BITÁCORA F16-3.5.9; AS-IS, Gestión de Auditores |
| Tipo | Capacitación o Actualización | Sí | Usuario | BITÁCORA F16-3.5.9; AS-IS, Gestión de Auditores |
| Fecha de inicio y fecha de fin del curso | Fecha | Sí; la de fin no es anterior a la de inicio | Usuario | AS-IS, Gestión de Auditores; BITÁCORA F05-3.5.8; Anexo B, B-50 |
| Certificado | Referencia a documento del Repositorio Digital; foto o PDF, hasta 10 MB | Sí | Usuario | BITÁCORA F05-3.5.8; DECISIÓN D-03; DECISIÓN D-35 |

El modelo en revisión registra una sola fecha: las dos fechas se mantienen como requisito funcional y la diferencia se deriva al Administrador de base de datos. No está definido si el certificado tiene vigencia ni si su falta o retiro afecta una habilitación (Anexo B, B-50).

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Auditor. **Invariantes:** la baja es lógica y conserva el documento y el historial. (RN-AU-ADT-05, RN-AU-ADT-06)

**Ciclo de vida:** Registrada y dada de baja. **Operaciones clave:** agregar, ver el certificado, descargar y dar de baja.

#### Experiencia

**Definición:** experiencia declarada del auditor. Es independiente del historial de auditorías que NOVA registra automáticamente. [BITÁCORA F05-3.5.11] [AS-IS, Gestión de Auditores] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Norma | Referencia a Norma | Sí, si se registra experiencia | Usuario | AS-IS; Anexo B, B-50 |
| Función desempeñada | Función en la auditoría | Sí, si se registra experiencia | Usuario | AS-IS; Anexo B, B-50 |
| Fecha de inicio y fecha de fin | Fecha | Sí, si se registra experiencia; la de fin no es anterior a la de inicio | Usuario | AS-IS; MODELO UNIFICADO |
| Documento de sustento | Referencia a documento del Repositorio Digital; hasta 10 MB | Sí, si se registra experiencia | Usuario | AS-IS; DECISIÓN D-35; Anexo B, B-50 |
| Descripción | Texto largo | Por validar | Usuario | MODELO UNIFICADO; Anexo B, B-50 |

La norma, la función y el documento no existen en el modelo en revisión; se mantienen como alcance funcional y quedan para revisión del Administrador de base de datos.

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Auditor. **Invariantes:** registrar experiencia es opcional. (RN-AU-ADT-05)

**Ciclo de vida:** Registrada y dada de baja. **Operaciones clave:** agregar, consultar y dar de baja.

#### Solicitud de evaluación

**Definición:** encargo a un Evaluador de Auditor de calificar el desempeño de un integrante del equipo en una auditoría. El evaluador es la persona seleccionada al enviar el informe; no requiere ser Coordinador, Propietario ni Responsable del ACR, y accede al módulo para responder sus evaluaciones asignadas. [BITÁCORA F10-3.5.32] [BITÁCORA F10-3.5.33] [SESIÓN BASC 10/07/2026, 1:55:18 a 1:59:47] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Participación evaluada | Referencia a la participación en el equipo | Sí | PLA | BITÁCORA F12-3.3.11 |
| Evaluador de Auditor | Referencia a Usuario de NOVA Seguridad | Sí | Seleccionado en PLA | BITÁCORA F10-3.5.33; DECISIÓN D-84 |
| Fecha de solicitud | Fecha y hora | Sí | Sistema | MODELO UNIFICADO |
| Estado | Pendiente o Finalizada | Sí | Sistema | BITÁCORA F16-3.4.3; DEF. ANALISTA 22/12/2026; Anexo B, B-49 |

**Identificadores:** clave primaria interna. **Relaciones:** 0..1 Evaluación de auditor por solicitud.

El estado de la solicitud (Pendiente o Finalizada), el resultado de la evaluación (Aprobado o Desaprobado) y la condición temporal de cumplimiento son cosas distintas. «Vencido» es una condición de una solicitud Pendiente, no un estado. El plazo y el semáforo no están definidos y no se reutiliza el de eficacia. [DEF. ANALISTA 22/12/2026] (Anexo B, B-49)

**Invariantes:** la participación evaluada es de un Auditor Líder o Auditor que participó efectivamente; un reenvío no crea otra solicitud del mismo evaluador sobre la misma participación. (RN-AU-ADT-07)

**Ciclo de vida:**

| N.º | Estado origen | Estado destino | Evento | Regla |
|---|---|---|---|---|
| 1 | Sin solicitud | Pendiente | Evaluación de auditor solicitada | RN-AU-ADT-07 |
| 2 | Pendiente | Pendiente | Reenvío, recordatorio o guardado sin finalizar (propuesta, Anexo B, B-72) | RN-AU-ADT-09, RN-AU-ADT-12 |
| 3 | Pendiente | Finalizada | Finalización de la evaluación | RN-AU-ADT-09, RN-AU-ADT-10 |

```mermaid
stateDiagram-v2
    [*] --> Pendiente: Solicitud desde PLA
    Pendiente --> Pendiente: Recordatorio o guardado (propuesto)
    Pendiente --> Finalizada: Finalizar evaluación
    Finalizada --> [*]
```

**Operaciones clave:** recibir, listar, abrir desde el módulo y recordar.

#### Evaluación de auditor

**Definición:** calificación del desempeño que responde una solicitud. [BITÁCORA CU-AU-07-02] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Solicitud | Referencia a Solicitud de evaluación | Sí; única | Sistema | MODELO UNIFICADO |
| Cuestionario | Referencia a Cuestionario, con su versión | Sí al finalizar | Sistema, desde la solicitud | BITÁCORA CU-AU-07-02; Anexo B, B-48 |
| Respuestas | Lista de Respuesta | Sí al finalizar | Evaluador | BITÁCORA CU-AU-07-02 |
| Puntaje total | Número, suma de las respuestas | Sí al finalizar | Sistema | BITÁCORA CU-AU-07-02 |
| Resultado | Objeto de valor: Aprobado o Desaprobado | Sí al finalizar en normas con umbral definido | Sistema | BITÁCORA F16-3.4.11 a 3.4.14; Anexo B, B-48 |
| Comentarios | Texto largo | Sí si el resultado es Desaprobado | Evaluador | BITÁCORA F16-3.4.16; F10-3.5.35 |
| Fecha de evaluación | Fecha y hora | Sí al finalizar | Sistema | BITÁCORA F16-3.4.10 |

**Identificadores:** clave primaria interna. **Relaciones:** 1:1 con Solicitud de evaluación; 1:N con Respuesta.

**Invariantes:** una solicitud tiene como máximo una evaluación; finalizada, no se modifica. (RN-AU-ADT-09, RN-AU-ADT-11)

**Ciclo de vida:** en elaboración mientras la solicitud esté Pendiente y concluida al finalizar. **Operaciones clave:** responder, guardar sin finalizar (propuesta, Anexo B, B-72), finalizar, consultar, descargar e imprimir.

#### Cuestionario

**Definición:** conjunto versionado de criterios con el que se evalúa a un auditor. El AS-IS los organiza en Datos, Organización, Comunicación, Competencias y comentarios adicionales. [MODELO UNIFICADO] [AS-IS, Evaluación de Auditores]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Nombre y versión | Texto | Sí | Por definir | MODELO UNIFICADO; Anexo B, B-48 |
| Norma | Referencia a Norma | No | Por definir | MODELO UNIFICADO; Anexo B, B-48 |

**Identificadores:** clave primaria interna; cada versión se identifica por separado. **Relaciones:** 1:N con Criterio y con Evaluación de auditor.

**Invariantes:** la versión aplicable se determina al crear la solicitud; publicar una versión posterior no cambia las evaluaciones ya solicitadas. El modelo en revisión relaciona el cuestionario con la evaluación y no con la solicitud; la forma de conservarlo desde la solicitud queda para el Administrador de base de datos. (RN-AU-ADT-08)

**Ciclo de vida:** versionado; la baja es lógica. **Operaciones clave:** consultar la versión aplicable. No se define una interfaz para administrar cuestionarios (Anexo B, B-48).

#### Criterio

**Definición:** pregunta de un cuestionario que se califica con puntaje. El AS-IS usa de 1 a 5 por pregunta. [MODELO UNIFICADO] [AS-IS, Evaluación de Auditores]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Enunciado y orden | Texto y entero | Sí | Por definir | MODELO UNIFICADO; Anexo B, B-48 |
| Puntaje mínimo y máximo | Número | Por validar | Por definir | MODELO UNIFICADO; Anexo B, B-48 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Cuestionario; 1:N con Respuesta. **Invariantes:** pertenece a una versión del cuestionario y no se modifica para evaluaciones ya solicitadas. (RN-AU-ADT-08) **Ciclo de vida:** el de su versión. **Operaciones clave:** consultar.

#### Respuesta

**Definición:** calificación de un criterio dentro de una evaluación. [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Criterio | Referencia a Criterio | Sí | Cuestionario | MODELO UNIFICADO |
| Puntaje | Número | Sí al finalizar | Evaluador | MODELO UNIFICADO |
| Comentario | Texto | No | Evaluador | MODELO UNIFICADO |

**Identificadores:** clave primaria interna; una respuesta por evaluación y criterio. **Relaciones:** N:1 con Evaluación de auditor y con Criterio. **Invariantes:** el puntaje está dentro de los límites del criterio. (RN-AU-ADT-08, RN-AU-ADT-09) **Ciclo de vida:** editable mientras la solicitud está Pendiente; de solo consulta al finalizar. **Operaciones clave:** registrar, guardar sin finalizar (propuesta, Anexo B, B-72) y consultar.

### 3.6.3 Objetos de valor

| Objeto de valor | Atributos y validaciones | Usado por |
|---|---|---|
| Calificación por criterio | Puntaje dentro del mínimo y máximo del criterio, y comentario opcional. | Respuesta |
| Resultado | En BASC e ISO 9001, Aprobado si el puntaje total es 42 o más y Desaprobado si es 41 o menos. [BITÁCORA F16-3.4.11 a 3.4.14] El umbral no se extiende a ISO 14001 ni a ISO 45001 mientras no se validen sus criterios y escalas (Anexo B, B-48). | Evaluación de auditor |

### 3.6.4 Reglas de negocio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-AU-ADT-01 | La ficha se registra sobre un trabajador de TASA, con al menos una habilitación. Los campos obligatorios se señalan con «*» y, si falta alguno, se indica cuál. | Validación | [DECISIÓN D-30] [BITÁCORA CU-AU-07-01] [BITÁCORA F05-3.5.5] | Firme; habilitación mínima: Supuesto B-47 |
| RN-AU-ADT-02 | Una persona tiene una sola ficha y no se repite la misma función en la misma norma. | Validación | [BITÁCORA F16-3.5.4] [BITÁCORA F16-3.5.7] [MODELO UNIFICADO] | Firme |
| RN-AU-ADT-03 | Un auditor puede tener habilitaciones en varias normas y funciones. Solo se asigna a un equipo en la norma y función para la que está habilitado y desempeña una sola función vigente en una misma auditoría. El Observador no requiere ficha ni habilitación. La Unidad Operativa donde trabaja no restringe su participación. | Validación | [BITÁCORA F16-3.5.6] [BITÁCORA CU-AU-07-01] [SESIÓN BASC 10/07/2026, 2:00:36 a 2:01:30] [MODELO UNIFICADO]; Anexo B, B-53 | Firme; habilitación del Observador por validar |
| RN-AU-ADT-04 | Inactivar la ficha exige motivo, excluye al auditor de nuevas asignaciones y conserva su historial, participaciones y evaluaciones. Es distinto de retirar la habilitación de una norma y función. Reactivar la ficha no restablece las habilitaciones retiradas individualmente. | Política | [BITÁCORA F05-3.5.12] [BITÁCORA F16-3.5.13] [BITÁCORA CU-AU-07-01] [DEF. ANALISTA 22/12/2026] | Firme; auditorías en curso: Supuesto B-51 |
| RN-AU-ADT-05 | Cada certificado exige norma, curso, tipo, fecha de inicio, fecha de fin y documento (foto o PDF). La experiencia es opcional y se registra aparte del historial de auditorías de NOVA. | Validación | [BITÁCORA F05-3.5.8] [BITÁCORA F05-3.5.11] [BITÁCORA F16-3.5.9] [AS-IS, Gestión de Auditores] [DECISIÓN D-35] | Firme; fechas, datos de experiencia y vigencia del certificado: Supuesto B-50 |
| RN-AU-ADT-06 | Formaciones y experiencias se dan de baja de forma lógica y conservan el historial. | Política | [DECISIÓN D-25] [MODELO UNIFICADO] | Firme |
| RN-AU-ADT-07 | La solicitud de evaluación se crea al recibirla de PLA, por participación y evaluador, solo sobre un Auditor Líder o un Auditor que participó efectivamente, aunque haya sido reasignado antes del envío. El primer envío del informe la exige y en los reenvíos es opcional (RN-AU-PLA-14 y RN-AU-PLA-15). Un reenvío al mismo evaluador sobre la misma participación no crea otra. Elegir otro evaluador no está resuelto: adicionar una evaluación o sustituir la pendiente. | Política | [BITÁCORA F12-3.3.11] [BITÁCORA F10-3.5.33] [MODELO UNIFICADO] [DEF. ANALISTA 22/12/2026] | Firme; reasignados: Supuesto B-24; otro evaluador: Supuesto B-52 |
| RN-AU-ADT-08 | La solicitud queda asociada a la versión del cuestionario vigente al crearse y la evaluación la conserva. El puntaje total es la suma de las respuestas. | Cálculo | [BITÁCORA CU-AU-07-02] [MODELO UNIFICADO] [DEF. ANALISTA 22/12/2026] | Puntaje: Firme; momento de la versión, contenido y escala: Supuesto B-48 |
| RN-AU-ADT-09 | Solo el Evaluador de Auditor designado en la solicitud responde y finaliza. «Finalizar» exige todos los criterios respondidos y concluye la solicitud. El servidor valida la designación. Como propuesta, se puede guardar sin finalizar, lo que no publica ningún evento. | Validación | [BITÁCORA CU-AU-07-02] [BITÁCORA F10-3.5.33] [DECISIÓN D-84] | Firme; guardado sin finalizar: Supuesto B-72 |
| RN-AU-ADT-10 | Si el resultado es Desaprobado, el comentario es obligatorio para finalizar. | Validación | [BITÁCORA F16-3.4.16] [BITÁCORA F10-3.5.35] [BITÁCORA CU-AU-07-02] | Firme |
| RN-AU-ADT-11 | Una evaluación finalizada queda de solo consulta. El documento generado conserva el año de la evaluación y el nombre del archivo al descargarse. | Política | [BITÁCORA F16-3.4.15] [BITÁCORA F05-3.4.17] [DEF. ANALISTA 22/12/2026] | Documento: Firme; inmutabilidad: Supuesto B-51 |
| RN-AU-ADT-12 | Mientras la solicitud esté Pendiente se recuerda al evaluador, cada mes, con el código y la fecha de la auditoría. El Coordinador puede además enviar un recordatorio manual. No se recuerdan evaluaciones finalizadas. | Política | [BITÁCORA F16-3.4.3 a 3.4.6] [SESIÓN BASC 10/07/2026, 1:49:12 a 1:57:15] | Recordatorio y cese: Firme; periodicidad mensual y recordatorio manual del Propietario: Supuesto B-05 |
| RN-AU-ADT-13 | Al finalizar, el Coordinador de la norma recibe el resultado, en verde si aprobó y en rojo si desaprobó, con evaluador, evaluado, Unidad Operativa (la «planta» de la bitácora), auditoría, fecha de auditoría y fecha de evaluación. Una desaprobación queda en el historial, disponible para el Coordinador y el Propietario, y no inactiva al auditor ni retira habilitaciones. | Política | [BITÁCORA F12-3.3.14] [DEF. ANALISTA 22/12/2026] | Aviso: Firme; efecto de la desaprobación: Supuesto B-51 |
| RN-AU-ADT-14 | El Evaluador de Auditor accede desde el módulo a las solicitudes que tiene designadas y solo a ellas, sin requerir otro perfil. El Coordinador y el Propietario consultan y gestionan las evaluaciones de sus normas y solo responden si fueron designados. | Validación | [SESIÓN BASC 10/07/2026, 1:55:18 a 1:59:47] [BITÁCORA CU-AU-07-02] [DECISIÓN D-54] [DECISIÓN D-84] | Firme; implementación en la matriz de Seguridad: Supuesto B-47 |
| RN-AU-ADT-15 | Se distinguen, sin contadores manuales: auditores activos por norma; auditorías en que cada auditor participó efectivamente y su historial de auditorías finalizadas, obtenidos de PLA; evaluaciones pendientes y finalizadas; y resultados de desempeño. El número de auditorías no equivale al de evaluaciones. | Cálculo | [BITÁCORA F16-3.5.3] [BITÁCORA F05-3.5.2] [DEF. ANALISTA 22/12/2026] | Firme |
| RN-AU-ADT-16 | El Evaluador de Auditor no puede ser la persona evaluada. | Validación | [DEF. ANALISTA 22/12/2026] | Propuesta: Supuesto B-51 |
| RN-AU-ADT-17 | El Coordinador y el Propietario de Norma gestionan la ficha, compartida entre normas, y las habilitaciones de sus normas autorizadas; no modifican las de otras normas. La inactivación y la reactivación de la ficha son globales: solo proceden cuando sus habilitaciones son de una sola norma autorizada al usuario; en una ficha habilitada en varias normas permanecen restringidas. | Validación | [BITÁCORA CU-AU-07-01] [DEF. ANALISTA 22/12/2026] | Provisional: Supuesto B-47 |

### 3.6.5 Eventos de dominio

**Publica:**

| Evento | Cuándo ocurre | Consumidores | Efecto | Información |
|---|---|---|---|---|
| Auditor registrado | Al crear la ficha | Sin reacción obligatoria | La persona cuenta con ficha profesional | Auditor, trabajador |
| Auditor habilitado | Al confirmarse una habilitación | Sin reacción obligatoria | El auditor puede asignarse en esa norma y función | Auditor, norma, función |
| Habilitación retirada | Al retirar una habilitación | Sin reacción obligatoria | No se ofrece para nuevas asignaciones en esa norma y función | Auditor, norma, función |
| Auditor inactivado | Al inactivar la ficha | Sin reacción obligatoria | No se ofrece para nuevas asignaciones | Auditor, motivo, fecha |
| Auditor reactivado | Al reactivar la ficha | Sin reacción obligatoria | Vuelve a ofrecerse según sus habilitaciones vigentes | Auditor, fecha |
| Solicitud de evaluación registrada | Al crear la solicitud Pendiente | Servicio de Comunicaciones | El evaluador tiene una evaluación por responder | Solicitud, auditoría, participación, evaluador |
| Evaluación de auditor finalizada | Al finalizar la evaluación | Servicio de Comunicaciones | Cesan los recordatorios y el Coordinador recibe el resultado | Solicitud, auditoría, auditor, evaluador, puntaje, resultado, fecha |

Los eventos son hechos del negocio y no suponen un mecanismo técnico. Repetir una solicitud no crea duplicados.

**Consume:**

| Evento | Origen | Efecto |
|---|---|---|
| Evaluación de auditor solicitada | PLA | Crea la solicitud Pendiente; si ya existe para esa participación y evaluador, no crea otra y, si sigue Pendiente, vuelve a avisar al evaluador |

**Consultas por contrato:** al asignar el equipo, PLA consulta el estado de la ficha y la vigencia de la habilitación de la norma y función; ADT consulta en PLA las participaciones y auditorías finalizadas.
