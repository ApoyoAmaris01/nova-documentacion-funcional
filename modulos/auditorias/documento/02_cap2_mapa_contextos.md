# 2. Visión del dominio

## 2.1 Mapa de contextos

### 2.1.1 Bounded contexts del módulo

El módulo se divide en seis contextos delimitados propios y se relaciona con siete contextos externos. [BITÁCORA 2.1] [DECISIÓN D-02] [DECISIÓN D-85]

| Código | Contexto | Tipo | Responsabilidad |
|---|---|---|---|
| PRO | Programa de auditorías | Núcleo | Organiza el programa anual por especialidad y sus auditorías, con sus reprogramaciones y suspensiones. |
| EVA | Evaluación del programa | Núcleo | Registra la aprobación u observación de cada auditoría programada. |
| PLA | Planificación, ejecución e informe | Núcleo | Gestiona el equipo auditor, el plan, las actividades, las reuniones, la asistencia, los resultados y el informe. |
| HAL | Hallazgos | Núcleo | Registra, clasifica y asigna los hallazgos, y conserva su procedencia y sus versiones. |
| EFI | Eficacia | Núcleo | Verifica si el plan de acción completado logró su resultado y registra la conclusión. |
| ADT | Auditores | Soporte | Mantiene las fichas, las habilitaciones y las evaluaciones de desempeño de los auditores. |
| EXT01 | Módulo ACR | Externo | Administra el análisis de causa raíz, el plan de acción, las acciones, las evidencias y sus revisiones. |
| EXT02 | SIGTASA SSOMA (Incidentes y Accidentes) | Externo | Administra el evento de incidente o accidente y su Informe de Investigación. |
| EXT03 | NOVA Seguridad | Externo, genérico | Provee identidad, perfiles y roles. |
| EXT04 | Tablas generales de Arquitectura | Externo, genérico | Proveen trabajadores, unidades de negocio, Unidades Operativas, áreas y ubicaciones físicas. |
| EXT05 | Repositorio Digital | Externo, genérico | Almacena los documentos adjuntos. |
| EXT06 | Servicio de comunicaciones | Externo, genérico | Envía los avisos y los documentos emitidos. |
| EXT07 | Datalake de TASA | Externo, genérico | Recibe la información del módulo para los indicadores y tableros. |

#### PRO · Programa de auditorías

- **Responsabilidad:** generar y mantener el programa anual y las auditorías que contiene.
- **Entidades principales:** Programa de auditorías, Auditoría, Reprogramación de auditoría, Evento de suspensión.
- **Objetos de valor:** Especialidad, Tipo interno o externo, Código de auditoría, Periodo de la auditoría.
- **Eventos de dominio que publica:** Programa generado, Auditoría registrada, Auditoría programada, Auditoría corregida, Modificación de auditoría solicitada, Auditoría reprogramada, Auditoría suspendida, Auditoría reanudada.
- **Eventos de dominio que consume:** Auditoría aprobada, Auditoría observada (EVA); Equipo asignado, Plan de auditoría guardado, Plan de auditoría finalizado, Informe de auditoría guardado, Informe de auditoría finalizado, Informe de auditoría reabierto (PLA).
- **Dentro del alcance:** programa anual, auditorías internas y externas, correlativo, reprogramación y suspensión.
- **Fuera del alcance:** la decisión de aprobación (EVA) y la conformación del equipo (PLA).

#### EVA · Evaluación del programa

- **Responsabilidad:** registrar la decisión sobre cada auditoría programada y conservar cada ronda de revisión.
- **Entidades principales:** Evaluación de auditoría.
- **Objetos de valor:** Decisión de evaluación, Observación de evaluación.
- **Eventos de dominio que publica:** Auditoría aprobada, Auditoría observada.
- **Eventos de dominio que consume:** Auditoría programada, Auditoría corregida, Modificación de auditoría solicitada (PRO).
- **Dentro del alcance:** aprobar u observar cada auditoría, registrar la observación y revisar la corrección.
- **Fuera del alcance:** la evaluación de evidencias (EXT01) y la evaluación de desempeño de auditores (ADT).

#### PLA · Planificación, ejecución e informe

- **Responsabilidad:** llevar la auditoría interna aprobada desde la conformación del equipo hasta la emisión del informe.
- **Entidades principales:** Participación en el equipo, Plan de auditoría, Actividad del plan, Informe de auditoría, Resultado de auditoría, Reunión, Asistencia.
- **Objetos de valor:** Rol de participación, Requisito auditado, Proceso auditable.
- **Eventos de dominio que publica:** Equipo asignado, Equipo reasignado, Plan de auditoría guardado, Plan de auditoría finalizado, Plan de auditoría enviado, Informe de auditoría guardado, Informe de auditoría finalizado, Informe de auditoría enviado, Informe de auditoría reabierto, Evaluación de auditor solicitada.
- **Eventos de dominio que consume:** Auditoría aprobada (EVA); Auditoría reprogramada, Auditoría suspendida, Auditoría reanudada (PRO).
- **Hitos:** finalizar cierra el contenido; enviar comunica el documento ya finalizado y puede repetirse. La auditoría pasa a Ejecutada con el primer guardado del informe y a Finalizada cuando el Auditor Líder pulsa «Finalizar Auditoría»; este último hito es el mismo que finaliza el informe y no se publica un evento aparte. La Evaluación de auditor solicitada se origina en el primer envío del informe. [BITÁCORA F10-3.5.28] [BITÁCORA F10-3.5.29] [BITÁCORA CU-AU-03-03] [BITÁCORA CU-AU-03-04]
- **Dentro del alcance:** equipo auditor, plan, ejecución, asistencia, resultados e informe.
- **Fuera del alcance:** las auditorías externas, que concluyen en la evaluación y no tienen plan, equipo ni informe.

#### HAL · Hallazgos

- **Responsabilidad:** registrar y clasificar cada hallazgo, asignarlo y conservar su relación con el origen y con el ACR.
- **Entidades principales:** Hallazgo, Asignación de hallazgo, Documento del hallazgo.
- **Objetos de valor:** Tipo de hallazgo, Fuente de hallazgo, Procedencia, Versión de hallazgo.
- **Eventos de dominio que publica:** Hallazgo registrado, Hallazgo asignado, Hallazgo reasignado, Nueva versión de hallazgo abierta.
- **Eventos de dominio que consume:** Informe de auditoría finalizado (PLA), Eficacia concluida (EFI).
- **Integración:** recibe el Evento de incidente o accidente (EXT02), envía la derivación del hallazgo (EXT01) y entrega a EXT02 el resultado vinculado al evento.
- **Consultas por contrato:** estado, causas y plan de acción del expediente vinculado (EXT01).
- **Dentro del alcance:** registro individual y carga masiva, clasificación por norma, asignación, consulta del ACR vinculado y versiones.
- **Fuera del alcance:** el análisis, el plan de acción y las evidencias (EXT01), y la gestión del evento (EXT02).

#### EFI · Eficacia

- **Responsabilidad:** registrar una sola conclusión de eficacia por plan de acción aplicable.
- **Entidades principales:** Verificación de eficacia, Asignación de verificador, Evidencia de eficacia.
- **Objetos de valor:** Resultado de eficacia (Eficaz o No eficaz), Fecha programada.
- **Eventos de dominio que publica:** Responsable de Eficacia asignado, Responsable de Eficacia reasignado, Fecha de verificación reprogramada, Eficacia concluida.
- **Integración:** recibe el retorno de cierre del expediente ACR con el plan de acción completado (EXT01). Su recepción repetida se rige por RT-08.
- **Consultas por contrato:** causas, plan de acción y resultados del expediente vinculado (EXT01).
- **Dentro del alcance:** asignación del responsable, fecha, evaluación, sustento y conclusión.
- **Fuera del alcance:** la ejecución del plan y sus evidencias (EXT01).

#### ADT · Auditores

- **Responsabilidad:** mantener la ficha de cada auditor y evaluar su desempeño.
- **Entidades principales:** Auditor, Habilitación, Formación, Experiencia, Solicitud de evaluación, Evaluación de auditor, Cuestionario, Criterio, Respuesta.
- **Objetos de valor:** Calificación por criterio.
- **Eventos de dominio que publica:** Auditor registrado, Auditor habilitado, Habilitación retirada, Auditor inactivado, Auditor reactivado, Solicitud de evaluación registrada, Evaluación de auditor finalizada. El guardado sin finalizar, que es una propuesta (Anexo B, B-72), no publica evento.
- **Eventos de dominio que consume:** Evaluación de auditor solicitada (PLA).
- **Dentro del alcance:** fichas, habilitaciones por norma, formación, experiencia y evaluación de desempeño.
- **Fuera del alcance:** la creación de usuarios y perfiles (EXT03).

Los auditores son trabajadores de TASA. Los nombres de eventos de este capítulo son denominaciones adoptadas en este documento. [DECISIÓN D-30] [DEF. ANALISTA 22/12/2026]

El capítulo distingue tres formas de relación. No define el mecanismo técnico con que se implementan. [DECISIÓN D-86]

| Forma | Significado |
|---|---|
| Evento de dominio | Hecho del negocio que ocurre en un contexto del módulo y que otro contexto o un servicio transversal puede atender. |
| Integración | Información de negocio que se entrega o se recibe de un sistema externo según un contrato. |
| Consulta por contrato | Lectura de información de un sistema externo cuando se necesita. No implica que el sistema externo avise cada cambio. |

### 2.1.2 Relaciones entre contextos

```mermaid
flowchart LR
  subgraph AUD["SIGTASA Auditorías"]
    PRO["PRO · Programa"]
    EVA["EVA · Evaluación del programa"]
    PLA["PLA · Planificación, ejecución e informe"]
    HAL["HAL · Hallazgos"]
    EFI["EFI · Eficacia"]
    ADT["ADT · Auditores"]
  end
  SSO["SIGTASA SSOMA"]
  ACR["Módulo ACR"]

  PRO -->|"programada, corregida o modificada"| EVA
  EVA -->|"aprobada u observada"| PRO
  EVA -->|"auditoría aprobada"| PLA
  ADT -->|"equipo habilitado"| PLA
  PLA -->|"participación y solicitud de evaluación"| ADT
  PLA -->|"hallazgos del informe finalizado"| HAL
  SSO -->|"evento de origen"| HAL
  HAL -->|"derivación del hallazgo"| ACR
  HAL -.->|"consulta del expediente"| ACR
  ACR -->|"retorno de cierre"| EFI
  EFI -->|"Eficaz o No eficaz"| HAL
  HAL -->|"resultado vinculado al evento"| SSO
```

La línea continua indica entrega de información y la discontinua, consulta. Para mantener la legibilidad, el diagrama principal omite los servicios transversales, que se muestran en el siguiente.

```mermaid
flowchart LR
  SEG["NOVA Seguridad"] -->|"identidad, perfiles y roles"| AUD["SIGTASA Auditorías"]
  TG["Tablas generales"] -->|"trabajadores y estructura"| AUD
  AUD -->|"documentos adjuntos"| REP["Repositorio Digital"]
  AUD -->|"avisos y documentos emitidos"| COM["Servicio de comunicaciones"]
  AUD -->|"información del módulo"| DL["Datalake de TASA"]
```

| De | Hacia | Relación | Información que se comparte |
|---|---|---|---|
| PRO | EVA | Cliente-proveedor | Auditoría programada, corregida o con modificación solicitada |
| EVA | PRO | Retorno | Aprobación u observación de cada auditoría |
| EVA | PLA | Cliente-proveedor | Auditoría interna aprobada |
| ADT | PLA | Cliente-proveedor | Ficha y habilitación del auditor para asignarlo |
| PLA | ADT | Retorno | Participación y solicitud de evaluación de desempeño |
| PLA | HAL | Cliente-proveedor | Hallazgos del informe finalizado, con su auditoría y resultado de origen |
| EXT02 SIGTASA SSOMA | HAL | Cliente-proveedor | Evento de incidente o accidente como origen del hallazgo |
| HAL | EXT01 ACR | Contrato común de derivación | Hallazgo y contexto de la norma |
| EXT01 ACR | HAL | Consulta del expediente vinculado | Estado, causas y plan de acción, sin copia ni modificación |
| EXT01 ACR | EFI | Retorno de cierre | Código del expediente con el plan de acción completado |
| EFI | HAL | Retorno | Eficaz: la conclusión queda registrada en la versión evaluada. No eficaz: se cierra la versión evaluada y se abre una versión nueva del hallazgo |
| HAL | EXT02 SIGTASA SSOMA | Retorno | Resultado vinculado al evento, recibido desde ACR |
| EXT03 NOVA Seguridad | PRO, EVA, PLA, HAL, EFI, ADT | Proveedor | Identidad, perfiles y roles |
| EXT04 Tablas generales | PRO, PLA, HAL, ADT | Proveedor | Trabajadores y estructura organizacional |
| PLA, HAL, EFI, ADT | EXT05 Repositorio Digital | Servicio | Documentos adjuntos, referenciados por identificador |
| PRO, EVA, PLA, HAL, EFI, ADT | EXT06 Comunicaciones | Servicio | Avisos, recordatorios y documentos emitidos de cada etapa |
| PRO, EVA, PLA, HAL, EFI, ADT | EXT07 Datalake | Publicación | Información del módulo |

SIGTASA Calidad no intercambia información de negocio con el módulo. Ambos comparten la relación entre usuarios y Unidades Operativas. [DECISIÓN D-51]

#### Avisos y recordatorios por etapa

El destinatario se determina por la norma, la etapa y la asignación. Durante la suspensión de una auditoría se pausan sus avisos. Las notificaciones del análisis y del plan de acción corresponden al módulo ACR. [BITÁCORA F12] [BITÁCORA CU-X11] [BITÁCORA P4-02] [DECISIÓN D-02]

| Contexto | Avisos | Recordatorios |
|---|---|---|
| PRO | Programa finalizado, al Propietario de Norma | No aplica |
| EVA | Auditoría aprobada, observada o corregida, al Coordinador de Norma | No aplica |
| PLA | Asignación y reasignación del equipo, envío del plan y del informe | No aplica |
| HAL | Hallazgo pendiente de asignación y asignación del responsable | Asignación pendiente |
| EFI | Asignación del Responsable de Eficacia y resultado de la evaluación | Evaluación de eficacia pendiente; cesan al concluir |
| ADT | Solicitud de evaluación al evaluador y resultado al Coordinador de Norma | Evaluación de auditor pendiente; cesan al finalizar |

#### Incidentes y accidentes de SIGTASA SSOMA

El evento de incidente o accidente genera en el módulo un hallazgo bajo ISO 45001, para Seguridad y Salud en el Trabajo, o bajo ISO 14001, para Medio Ambiente, que conserva el vínculo con el evento. Este origen no amplía el alcance del módulo hacia la gestión de incidentes y accidentes. [DECISIÓN D-85] [ACR D-21] [ACR D-27] [ACR D-48]

| Tema | Responsable |
|---|---|
| Evento e Informe de Investigación | SIGTASA SSOMA |
| Hallazgo vinculado al evento | SIGTASA Auditorías |
| Análisis, plan de acción, acciones y evidencias | Módulo ACR, con SIGTASA SSOMA como origen funcional, sus roles de gestión, sus niveles de revisión y un plazo de 5 días hábiles |
| Consulta y retorno del resultado | SIGTASA Auditorías, en nombre de SIGTASA SSOMA |
| Verificación de eficacia | SIGTASA Auditorías en Medio Ambiente; no aplica en Seguridad y Salud en el Trabajo |

### 2.1.3 Clasificación núcleo, soporte y genérico

| Área | Clasificación | Justificación |
|---|---|---|
| PRO, EVA, PLA | Núcleo | Conducen la auditoría desde su programación hasta el informe. |
| HAL, EFI | Núcleo | Dan la trazabilidad del hallazgo y comprueban el resultado de su tratamiento. |
| ADT | Soporte | Habilita la asignación y la mejora de los equipos auditores. |
| NOVA Seguridad, Tablas generales, Repositorio Digital, Comunicaciones, Datalake | Genérico | Servicios comunes de la plataforma. |

### 2.1.4 Reglas transversales del módulo

| ID | Regla | Aplica a | Fuente |
|---|---|---|---|
| RT-01 | Toda auditoría y todo hallazgo pertenecen a exactamente una norma. | PRO, EVA, PLA, HAL, EFI | [DECISIÓN D-01] |
| RT-02 | El ámbito de un registro es una Unidad Operativa, concepto que comprende sedes, chatas y embarcaciones. La selección de una embarcación excluye la de una Unidad Operativa que no sea embarcación, y a la inversa. | PRO, PLA, HAL | [DECISIÓN D-08] [DECISIÓN D-09] [DECISIÓN D-14] [DECISIÓN D-21] |
| RT-03 | Los perfiles y roles provienen de NOVA Seguridad; las asignaciones se registran sobre cada registro y el servidor valida cada operación. | PRO, EVA, PLA, HAL, EFI, ADT | [DECISIÓN D-16] [DECISIÓN D-84] |
| RT-04 | El módulo no accede a las tablas ni a los archivos de ACR; consulta y recibe la información por contrato. | HAL, EFI | [DECISIÓN D-02] |
| RT-05 | Los documentos adjuntos se guardan en el Repositorio Digital. | Todo contexto que gestione adjuntos: PLA, HAL, EFI, ADT | [DECISIÓN D-03] |
| RT-06 | Las marcas de tiempo de auditoría técnica se guardan en UTC. Las fechas de negocio se interpretan según la naturaleza del dato y sus reglas, en la hora de Lima cuando corresponde. | PRO, EVA, PLA, HAL, EFI, ADT | [DECISIÓN D-25] [ESTÁNDAR FUNCIONAL NOVA] |
| RT-07 | Las eliminaciones permitidas son lógicas y conservan la trazabilidad y el historial. No todo registro es eliminable: depende de su estado, de los permisos y de las reglas de cada entidad. | PRO, EVA, PLA, HAL, EFI, ADT | [DECISIÓN D-25] |
| RT-08 | La recepción repetida del cierre de un mismo expediente ACR no genera otra verificación de eficacia. Se conservan la verificación existente, su fecha, su asignación y su resultado. | EFI | [DECISIÓN D-76] [DECISIÓN D-77] [DECISIÓN D-79] |

## 2.2 Lenguaje ubicuo

| Término | Definición compartida | Fuente |
|---|---|---|
| Norma | Referencia normativa de una auditoría o hallazgo: BASC, ISO 9001, ISO 14001 o ISO 45001. | BITÁCORA 2.2; DECISIÓN D-01 |
| Especialidad | Agrupación del programa anual: CALIDAD (ISO 9001), SEFIS (BASC) y SSOMA (ISO 14001 e ISO 45001). No reemplaza a la norma. | DECISIÓN D-01 |
| Programa de auditorías | Organización anual de auditorías agrupadas por especialidad. Conserva los periodos anteriores. | BITÁCORA 2.2 |
| Auditoría | Actividad de revisión con norma, ámbito, fechas y participantes. | BITÁCORA 2.2 |
| Auditoría interna o externa | Tipo de la auditoría. La externa concluye en la evaluación y sus hallazgos se registran después. | BITÁCORA 2.2; DECISIÓN D-39 |
| Código de auditoría | Identificador visible formado por norma, sede, tipo (I o E), número y año. El número se reinicia por norma y año. | DECISIÓN D-42; DECISIÓN D-45 |
| Evaluación de auditoría | Revisión que aprueba u observa una auditoría del programa. | BITÁCORA 2.2 |
| Observación de evaluación | Comentario que pide una corrección. Es distinto del tipo de hallazgo Observación. | BITÁCORA 2.2 |
| Plan de auditoría | Documento con el alcance, las actividades, la programación y los participantes previstos. | BITÁCORA 2.2 |
| Informe de auditoría | Documento con la ejecución, los resultados y los hallazgos de una auditoría. | BITÁCORA 2.2 |
| Auditor | Trabajador de TASA con ficha funcional de auditor, habilitado por norma y función. La ficha es distinta del perfil de acceso. | BITÁCORA 2.2; DECISIÓN D-30 |
| Auditor Líder | Auditor asignado a conducir una auditoría. Es una asignación por registro. | BITÁCORA 2.2; DECISIÓN D-38 |
| Equipo auditor | Participantes de una auditoría encabezados por el Auditor Líder. | BITÁCORA 2.2 |
| Unidad de negocio | Agrupación organizacional, como Pesca, Astillero o Harina y Aceite de Pescado. | BITÁCORA 2.2; DECISIÓN D-33 |
| Unidad Operativa | Concepto paraguas del ámbito operativo: comprende sedes, chatas y embarcaciones. Reemplaza el término Sede como concepto general. | DECISIÓN D-08; DECISIÓN D-09; DECISIÓN D-21 |
| Embarcación | Tipo de Unidad Operativa de la unidad de negocio Pesca. Su selección es excluyente con la de una Unidad Operativa que no sea embarcación. | DECISIÓN D-14; DECISIÓN D-21 |
| Área | Función o proceso de la organización, como Calidad o Recepción. | DECISIÓN D-12 |
| Ubicación física | Instalación o equipo dentro de una Unidad Operativa, como almacén o tópico. | DECISIÓN D-15; DECISIÓN D-50 |
| Zona | Agrupación regional de Unidades Operativas. No es una ubicación física. | DECISIÓN D-26 |
| Hallazgo | Resultado registrado con norma, tipo, fuente y procedencia. | BITÁCORA 2.2 |
| Tipo de hallazgo | No conformidad mayor, no conformidad menor, observación u oportunidad de mejora, según la norma. La oportunidad de mejora no requiere ACR. | DECISIÓN D-37; DECISIÓN D-44 |
| Fuente de hallazgo | Medio por el que se detectó el hallazgo, como auditoría interna, inspección interna o reclamo del cliente. Se habilita por norma. | DECISIÓN D-41 |
| Versión de hallazgo | Copia vinculada del hallazgo que se abre cuando la eficacia resulta No eficaz. | BITÁCORA 2.1 |
| Evento de incidente o accidente | Registro de SIGTASA SSOMA que origina un hallazgo en el módulo. | DECISIÓN D-85 |
| ACR | Análisis de Causa Raíz. Es también el módulo transversal que administra el análisis y el plan de acción. | DECISIÓN D-02 |
| PAC | Plan de Acción Correctiva, administrado en ACR. | BITÁCORA 2.2; DECISIÓN D-02 |
| Expediente ACR | Registro del módulo ACR que reúne el análisis, las causas, el plan de acción y las evidencias de un hallazgo. Se identifica por su código. | DECISIÓN D-02; DECISIÓN D-76 |
| Verificación de eficacia | Evaluación posterior al cierre del ACR que comprueba si el plan de acción logró su resultado. | DECISIÓN D-76; DECISIÓN D-84 |
| Responsable de Eficacia | Persona asignada al hallazgo para evaluar la eficacia: un Auditor Líder o un Responsable del ACR expresamente designado. El Propietario de Norma y el Coordinador de Norma lo asignan y también pueden realizar la evaluación. | DECISIÓN D-83 |
| Owner del proyecto | Responsable de negocio que decide el alcance y la prioridad y aprueba los entregables. No es un perfil del sistema. | DECISIÓN D-84 |
| Propietario de Norma | Actor funcional que gestiona y supervisa su norma. | BITÁCORA 2.2; DECISIÓN D-84 |
| Coordinador de Norma | Actor funcional que coordina las operaciones de su norma. | BITÁCORA 2.2; DECISIÓN D-84 |
| Responsable Local | Usuario de una Unidad Operativa que consulta y atiende los hallazgos que le asignaron y realiza en ACR las evaluaciones locales de evidencias. | DECISIÓN D-32; DECISIÓN D-44; DECISIÓN D-84 |
| Responsable del ACR | Persona asignada para elaborar el análisis y el plan de acción en el módulo ACR. Es una asignación por registro. | DECISIÓN D-02; DECISIÓN D-38; DECISIÓN D-84 |
| Evaluador de Auditor | Persona asignada para registrar la evaluación de desempeño de un auditor. Es una asignación por registro. | DECISIÓN D-84 |
| Observador | Participante del equipo auditor que no se somete a evaluación de desempeño. Su participación es opcional. | BITÁCORA 2.2; BITÁCORA F08-3.4.11; BITÁCORA F12 |
| Usuario Básico | Usuario con el rol Básico, que accede a las consultas que su perfil habilita. | DECISIÓN D-16; DECISIÓN D-84 |
| Asignación operativa | Designación de una persona sobre un registro concreto, distinta de su perfil de acceso. | BITÁCORA 2.2 |
