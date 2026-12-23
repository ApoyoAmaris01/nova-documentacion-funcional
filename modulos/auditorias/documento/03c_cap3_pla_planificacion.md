## 3.3 PLA · Planificación, ejecución e informe

### 3.3.1 Descripción del dominio

- **Responsabilidad y propósito:** conformar el equipo auditor, elaborar el plan, registrar la asistencia y emitir el informe de cada auditoría interna.
- **Límites del contexto:** PLA no registra ni reprograma auditorías (PRO), no las evalúa (EVA), no administra los hallazgos una vez incorporados (HAL) ni la ficha y la evaluación de los auditores (ADT). La auditoría externa no tiene equipo, plan ni informe. (RN-AU-PRO-13)
- **Reglas generales:** solo el Auditor Líder desarrolla el plan y el informe; finalizar y enviar son acciones distintas; los adjuntos se guardan en el Repositorio Digital; una auditoría Suspendida no admite operaciones de planificación ni de ejecución, sin impedir la consulta.

### 3.3.2 Entidades principales

#### Participación en el equipo

**Definición:** asignación de un trabajador a una auditoría como Auditor Líder, Auditor u Observador, con su periodo de vigencia. [BITÁCORA CU-AU-01-04] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Trabajador | Referencia a Trabajador | Sí | Catálogo | DECISIÓN D-64 |
| Ficha de auditor | Referencia a Auditor | No en el Observador | ADT | MODELO UNIFICADO |
| Función (Líder, Auditor u Observador) | Texto controlado | Sí | Usuario | BITÁCORA F13-3.5.90 |
| Fecha de inicio y fecha de fin | Fecha | Inicio sí; fin al reasignar | Sistema | MODELO UNIFICADO |
| Participación efectiva | Indicador | Sí | Sistema | MODELO UNIFICADO |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Auditoría; N:1 con Trabajador; N:1 con la ficha de Auditor (ADT), opcional.

**Invariantes:** una auditoría tiene un solo Auditor Líder vigente y una persona tiene una sola función vigente en ella. (RN-AU-PLA-02 y RN-AU-PLA-03)

**Ciclo de vida:** Vigente y Cerrada (con fecha de fin). La reasignación cierra una participación y crea otra; no sobrescribe la anterior.

**Operaciones clave:** asignar, reasignar, retirar y consultar el historial.

**Conjuntos que se derivan de las participaciones:**

| Conjunto | Contenido | Para qué se usa |
|---|---|---|
| Equipo auditor vigente | Participaciones sin fecha de fin | Permisos, avisos y vistas actuales |
| Auditores de las actividades | Participaciones asignadas a cada actividad del plan | Programación |
| Participación efectiva | Participaciones marcadas como efectivas al elaborar el informe | Historial de quienes ejecutaron la auditoría |
| Sujetos a evaluación de desempeño | Auditor Líder y Auditores con participación efectiva; nunca el Observador | Solicitud de evaluación (Anexo B, B-24) |

#### Plan de auditoría

**Definición:** programación de las actividades de una auditoría interna, con su objetivo y alcance. Hay un plan por auditoría. [BITÁCORA CU-AU-03-01] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Objetivo y alcance | Texto largo | Sí, al finalizar | En BASC, precargado según la Unidad Operativa y la certificación, de solo lectura; otras normas por definir | SESIÓN BASC 09/07/2026, 47:02 a 48:49; Anexo B, B-23 |
| Estado del plan | Referencia a Estado del plan | Sí | Sistema | MODELO UNIFICADO |
| Fecha de finalización | Fecha y hora | No, hasta finalizar | Sistema | MODELO UNIFICADO |
| Fecha del primer envío | Fecha y hora | No, hasta enviar | Sistema | MODELO UNIFICADO |
| Documento generado | Referencia a documento del Repositorio Digital | Al enviar | Sistema | SESIÓN BASC 09/07/2026, 53:06 a 55:01 |
| Archivo adjunto del usuario | Referencia a documento del Repositorio Digital | No; por validar | Usuario | BITÁCORA F11-3.4.14; Anexo B, B-25 |

**Identificadores:** clave primaria interna; clave única por Auditoría.

**Relaciones:** 1:1 con Auditoría; 1:N con Actividad del plan.

**Invariantes:** un plan Finalizado tiene objetivo, alcance y al menos una actividad completa. (RN-AU-PLA-07)

**Ciclo de vida del plan:**

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Sin plan | En elaboración | Primer guardado del plan | RN-AU-PLA-06 |
| 2 | En elaboración | En elaboración | Guardado preliminar | RN-AU-PLA-06 |
| 3 | En elaboración | Finalizado | El Auditor Líder pulsa «Finalizar Plan» con los datos obligatorios | RN-AU-PLA-07 |
| 4 | Finalizado | En elaboración | Se aprueba una modificación que invalida el plan (Anexo B, B-08) | RN-AU-PLA-19 |

No hay estado terminal absoluto: Finalizado cierra el recorrido ordinario y admite la excepción del paso 4. El envío no cambia el estado; se registra en la fecha del primer envío.

```mermaid
stateDiagram-v2
    state "En elaboración" as Elaboracion
    [*] --> Elaboracion: Guardar
    Elaboracion --> Elaboracion: Guardar preliminar
    Elaboracion --> Finalizado: Finalizar Plan
    Finalizado --> Finalizado: Enviar Plan
    Finalizado --> Elaboracion: Modificación que invalida el plan
    Finalizado --> [*]
```

**Operaciones clave:** cargar los procesos de la norma, registrar actividades, guardar, finalizar, enviar y descargar.

#### Actividad del plan

**Definición:** bloque programado del plan sobre un proceso y sus requisitos, con fecha, horario y auditores. [BITÁCORA F11-3.4.16] [MODELO UNIFICADO]

La plantilla de la norma ofrece los procesos disponibles con su macroproceso, área y requisitos, tomados de los maestros de procesos, áreas y requisitos de norma. El Auditor Líder carga todos o los elige uno a uno. Solo los procesos cargados y programados para la auditoría se convierten en actividades del plan. (RN-AU-PLA-05)

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Proceso auditable | Referencia a Proceso auditable | Sí | Plantilla de la norma | BITÁCORA F11-3.4.19 |
| Área | Referencia a Área | Sí | Plantilla de la norma | BITÁCORA F11-3.4.26 |
| Requisitos de la norma | Referencias a Requisito | Sí | Plantilla de la norma | MODELO UNIFICADO |
| Fecha, hora de inicio y hora de fin | Fecha y hora | Sí | Plantilla, modificable | BITÁCORA F11-3.4.27 y F11-3.4.28 |
| Descripción | Texto largo | No | Usuario | MODELO UNIFICADO |
| Auditores de la actividad | Referencias a Participación | Sí | Usuario | BITÁCORA F11-3.4.25 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Plan; N:M con Requisito de la norma; N:M con Participación en el equipo.

**Invariantes:** la hora de fin no es anterior a la de inicio y los auditores de la actividad pertenecen al equipo vigente de la misma auditoría. (RN-AU-PLA-05)

**Ciclo de vida:** sin estados. **Operaciones clave:** agregar, duplicar, modificar, eliminar y ordenar.

#### Informe de auditoría

**Definición:** registro de la ejecución de la auditoría interna, con sus resultados y conclusiones. Hay un informe por auditoría. [BITÁCORA CU-AU-03-03] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Conclusiones | Texto largo | No | Usuario | MODELO UNIFICADO |
| Fecha del informe | Fecha | Sí | Sistema; es la fecha de elaboración que muestra el documento | BITÁCORA F08-3.4.25; MODELO UNIFICADO |
| Estado del informe | Referencia a Estado del informe | Sí | Sistema | MODELO UNIFICADO |
| Fecha de finalización | Fecha y hora | No, hasta finalizar | Sistema | MODELO UNIFICADO |
| Fecha del primer envío | Fecha y hora | No, hasta enviar | Sistema | MODELO UNIFICADO |
| Documento generado | Referencia a documento del Repositorio Digital | Al enviar | Sistema | SESIÓN BASC 09/07/2026, 53:06 a 55:01 |
| Archivo adjunto del usuario | Referencia a documento del Repositorio Digital | No | Usuario | BITÁCORA F10-3.5.12; DECISIÓN D-35 |

**Identificadores:** clave primaria interna; clave única por Auditoría.

**Relaciones:** 1:1 con Auditoría; 1:N con Resultado de auditoría.

**Invariantes:** un informe Finalizado tiene todos sus resultados clasificados. (RN-AU-PLA-12)

**Ciclo de vida del informe:**

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Sin informe | En elaboración | Primer guardado del informe con el plan Finalizado | RN-AU-PLA-10 |
| 2 | En elaboración | En elaboración | Guardados posteriores | RN-AU-PLA-10 |
| 3 | En elaboración | Finalizado | El Auditor Líder pulsa «Finalizar Auditoría» con el informe completo | RN-AU-PLA-12 |
| 4 | Finalizado | En elaboración | Reapertura excepcional con motivo (Anexo B, B-12) | RN-AU-PLA-20 |

Estado terminal: Finalizado. La reapertura no es una operación ordinaria.

```mermaid
stateDiagram-v2
    state "En elaboración" as Elaboracion
    [*] --> Elaboracion: Primer guardado
    Elaboracion --> Elaboracion: Guardar
    Elaboracion --> Finalizado: Finalizar Auditoría
    Finalizado --> Finalizado: Enviar o reenviar
    Finalizado --> Elaboracion: Reapertura con motivo
    Finalizado --> [*]
```

**Operaciones clave:** registrar resultados, adjuntar, guardar, finalizar, enviar, reenviar, descargar y reabrir.

#### Resultado de auditoría

**Definición:** conclusión sobre una actividad o un proceso auditado: conformidad o un tipo de hallazgo. [BITÁCORA F10-3.5.16] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Informe | Referencia a Informe | Sí | Sistema | MODELO UNIFICADO |
| Actividad o proceso auditado | Referencia | Sí | Plan | MODELO UNIFICADO |
| Tipo de resultado | Texto controlado según la norma | Sí | Usuario; por defecto Conformidad | BITÁCORA F10-3.5.16 |
| Descripción | Texto largo | Sí, si el tipo no es Conformidad | Usuario | BITÁCORA F10-3.5.17 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Informe; 0..1 con su hallazgo inicial (HAL), del que pueden derivar versiones sucesoras.

**Invariantes:** un resultado distinto de Conformidad tiene descripción y genera como máximo un hallazgo. (RN-AU-PLA-11 y RN-AU-PLA-13)

**Ciclo de vida:** sin estados. **Operaciones clave:** clasificar, describir, agregar y eliminar.

#### Reunión

**Definición:** reunión programada de apertura o de cierre de una auditoría interna. [BITÁCORA F11-3.4.16] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Tipo (apertura o cierre) | Texto controlado | Sí | Sistema | MODELO UNIFICADO |
| Fecha y hora programada | Fecha y hora | Sí | Calculada | BITÁCORA F11-3.4.16 a F11-3.4.18 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Auditoría; 1:N con Asistencia.

**Invariantes:** la programación de la reunión no acredita que alguien haya asistido. (RN-AU-PLA-09)

**Ciclo de vida:** sin estados. **Operaciones clave:** programar y consultar.

#### Asistencia

**Definición:** registro de una persona que efectivamente asistió a una reunión. [BITÁCORA CU-AU-03-02] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Reunión | Referencia a Reunión | Sí | Sistema | MODELO UNIFICADO |
| Trabajador | Referencia a Trabajador | Si no es externo | Catálogo | MODELO UNIFICADO |
| Nombre y organización del externo | Texto | Nombre, si no es trabajador | Usuario | MODELO UNIFICADO |
| Fecha de registro | Fecha y hora | Sí | Sistema | MODELO UNIFICADO |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Reunión.

**Invariantes:** cada asistencia corresponde a un trabajador o a un externo con nombre, y una persona no se repite en la misma reunión. (RN-AU-PLA-09)

**Ciclo de vida:** sin estados. **Operaciones clave:** registrar, consultar, corregir, generar y descargar el listado. (RN-AU-PLA-21)

### 3.3.3 Objetos de valor

| Objeto de valor | Composición | Condición |
|---|---|---|
| Función en el equipo | Líder, Auditor u Observador | Una por persona y auditoría. |
| Horario de actividad | Fecha, hora de inicio y hora de fin | La hora de fin no es anterior a la de inicio. |
| Contenido del plan | Objetivo, alcance y actividades ordenadas | Completo para finalizar. |
| Proceso auditable | Macroproceso, área, proceso y requisitos | Relación definida por la plantilla de la norma. |

### 3.3.4 Reglas de negocio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-AU-PLA-01 | El equipo se asigna solo en una auditoría interna aprobada, por el Coordinador o el Propietario de la norma, con Auditor Líder y Auditores habilitados en la norma y en su función; el Observador no requiere ficha ni habilitación (RN-AU-ADT-03, Anexo B, B-53). La asignación se habilita desde la aprobación, sin límite de anticipación respecto a la fecha de ejecución. | Validación | [BITÁCORA CU-AU-01-04] [BITÁCORA F13-3.5.45] [BITÁCORA F13-3.5.91] [SESIÓN BASC 09/07/2026, 43:55 a 46:32] | Firme |
| RN-AU-PLA-02 | El Auditor Líder es obligatorio y único. Los Auditores y Observadores son opcionales y múltiples. Sin Auditor Líder vigente no se inicia el plan. | Validación | [BITÁCORA F13-3.5.90] [BITÁCORA CU-AU-01-04] | Firme |
| RN-AU-PLA-03 | Una persona no puede tener dos funciones vigentes en la misma auditoría. | Validación | [BITÁCORA F11-3.3.2] [MODELO UNIFICADO] | Firme |
| RN-AU-PLA-04 | La reasignación del equipo está disponible desde la asignación inicial hasta la finalización del informe, salvo con la auditoría Suspendida, y no exige motivo. No cambia el estado de la auditoría ni del plan y no genera nueva evaluación del programa, y conserva su trazabilidad. Las actividades no ejecutadas del líder saliente pasan al entrante; las ejecutadas conservan a quien participó. El Líder entrante asume las facultades operativas y el saliente las pierde, sin cambiar la autoría de planes, informes o actividades ni los documentos ya enviados. El tratamiento de las actividades de un Auditor retirado y la reasignación durante una reprogramación pendiente están por definir (Anexo B, B-24 y B-68). | Política | [SESIÓN BASC 09/07/2026, 45:19 a 46:32] [BITÁCORA F11-3.4.33] [BITÁCORA F10-3.5.9] [BITÁCORA F10-3.5.24] [DECISIÓN D-91] [DECISIÓN D-102] | Efecto sobre estados y evaluación: Firme. Sin motivo: Nuevo NOVA. Actividades: Supuesto B-24 |
| RN-AU-PLA-05 | Las actividades se cargan desde la plantilla de procesos de la norma, con selección individual o total, y se ordenan según la norma y el horario. Fecha y horas son modificables dentro del periodo de ejecución de la auditoría. Los auditores de una actividad son el líder o los Auditores del equipo, nunca el Observador; por defecto el líder. Volver a cargar un proceso ya cargado no lo duplica. | Política | [BITÁCORA F11-3.4.19] [BITÁCORA F11-3.4.20] [BITÁCORA F11-3.4.25] [BITÁCORA F11-3.4.28] [SESIÓN BASC 13/04/2026, 25:41] | Contenido de la plantilla: Supuesto B-21 |
| RN-AU-PLA-06 | Solo el Auditor Líder elabora el plan. El guardado preliminar conserva el plan En elaboración; el primero pasa la auditoría de Asignado a En Atención. Con la auditoría Reprogramada, guardar no cambia su estado. | Validación | [BITÁCORA F10-3.5.2] [BITÁCORA F11-3.4.29] [BITÁCORA F11-3.4.31] | Firme |
| RN-AU-PLA-07 | «Finalizar Plan» guarda y finaliza. Exige objetivo, alcance, al menos una actividad válida y que todas las actividades incorporadas tengan proceso, área, requisito, fecha, horas y auditor. El guardado preliminar admite datos incompletos, pero rechaza valores inválidos, como una hora de fin anterior a la de inicio. La auditoría pasa a Por Ejecutar. | Validación | [BITÁCORA CU-AU-03-01] [BITÁCORA F11-3.4.32] [DEF. ANALISTA 22/12/2026] | Datos obligatorios: Supuesto B-22 |
| RN-AU-PLA-08 | Solo se envía un plan Finalizado, a las personas que el Auditor Líder selecciona, con el documento del plan generado por el sistema. El envío no ofrece adjuntar archivos del usuario, se puede repetir y no cambia estados. No se envía ni reenvía con la auditoría Reprogramada o Suspendida. | Política | [BITÁCORA F10-3.5.5] [BITÁCORA F12-3.3.9] [SESIÓN BASC 09/07/2026, 53:06 a 55:01] | Firme |
| RN-AU-PLA-09 | La reunión programada y la asistencia registrada son datos distintos. La asistencia se registra por reunión de apertura o de cierre, admite externos, no se guarda vacía ni repite personas. La apertura se programa el día de inicio, comienza 15 minutos antes de la primera actividad de ese día y dura 15 minutos; el cierre se programa el día de fin, comienza en la mayor hora de fin de ese día y dura 15 minutos. El caso sin actividades en el primer o en el último día está por definir (Anexo B, B-70). | Validación | [BITÁCORA CU-AU-03-02] [BITÁCORA F11-3.4.16] [BITÁCORA F11-3.4.17] [BITÁCORA F11-3.4.18] | Firme; días sin actividades: Supuesto B-70 |
| RN-AU-PLA-10 | El informe lo elabora solo el Auditor Líder sobre un plan Finalizado, aunque no se haya enviado. Al elaborarlo puede ajustar las actividades dentro del periodo de ejecución, sin cargar nuevos procesos; el periodo de la auditoría solo se cambia según PRO. El plan sigue Finalizado y no se reenvía de forma automática. El documento del plan enviado se conserva como programación comunicada, y la programación ajustada registra lo ejecutado con usuario y fecha. | Política | [BITÁCORA F10-3.5.2] [BITÁCORA F10-3.5.13] [DECISIÓN D-87] [DECISIÓN D-91] | Nuevo NOVA · Supuestos B-19 y B-20 |
| RN-AU-PLA-11 | Cada resultado nace como Conformidad. Los tipos disponibles son los configurados para la norma de la auditoría (Anexo B, B-32). Un tipo distinto de Conformidad exige descripción. Las filas agregadas a partir de una actividad exigen tipo para guardar o finalizar y se pueden eliminar. | Validación | [BITÁCORA F10-3.5.16] [BITÁCORA F10-3.5.17] [BITÁCORA F10-3.5.18] [BITÁCORA F10-3.5.25] [BITÁCORA F10-3.5.26] | Firme |
| RN-AU-PLA-12 | «Finalizar Auditoría» guarda y finaliza el informe solo si todos los resultados están completos; si falta algo, indica qué completar. La auditoría pasa a Finalizada. | Validación | [BITÁCORA F10-3.5.15] [BITÁCORA F10-3.5.22] [BITÁCORA F10-3.5.29] [DECISIÓN D-87] | Firme |
| RN-AU-PLA-13 | Al finalizar el informe, cada resultado de origen distinto de Conformidad genera una sola vez su hallazgo inicial; las versiones posteriores del hallazgo las gestiona HAL. Las conformidades quedan solo en el informe. Volver a finalizar un informe reabierto no duplica hallazgos. Si HAL no los incorpora, quedan pendientes de completar o regularizar y no se informan como vinculados hasta confirmarlo. | Política | [BITÁCORA CU-AU-03-03] [BITÁCORA CU-AU-03-04] [DECISIÓN D-91] | Firme; resultados modificados con hallazgo: Supuesto B-12 |
| RN-AU-PLA-14 | Solo se envía un informe Finalizado. El Auditor Líder elige enviar el informe solo o con la evaluación del equipo. El primer envío exige solicitar al menos una evaluación; los reenvíos no. | Validación | [BITÁCORA F12-3.3.11] [BITÁCORA CU-AU-03-04] [MODELO UNIFICADO] | Firme |
| RN-AU-PLA-15 | Se solicita evaluación solo del Auditor Líder y de los Auditores con participación efectiva, aunque hayan sido reasignados, y nunca del Observador (Anexo B, B-24 y B-69). El Evaluador de Auditor es la persona seleccionada expresamente para evaluar y no puede ser la evaluada (RN-AU-ADT-16). PLA comunica las solicitudes; ADT las registra y avisa al evaluador. Reenviar no crea otro registro: una solicitud Pendiente del mismo evaluador sobre la misma participación se avisa otra vez y una Finalizada no se reactiva ni genera recordatorios; está por definir si elegir otro evaluador adiciona una evaluación o sustituye la pendiente. | Política | [BITÁCORA F12-3.3.11] [BITÁCORA F10-3.5.32] [BITÁCORA F10-3.5.33] [MODELO UNIFICADO] [DEF. ANALISTA 22/12/2026] | Firme; otro evaluador: Supuesto B-52 |
| RN-AU-PLA-16 | El archivo adjunto del usuario es distinto del documento que genera el sistema. El informe admite un solo adjunto de hasta 10 MB mientras está En elaboración, que se envía como anexo del informe. Si el plan admite adjunto durante su elaboración, rigen la misma cantidad y el mismo límite, y queda solo para consulta, sin formar parte del envío. Los documentos se guardan en el Repositorio Digital. | Validación | [DECISIÓN D-03] [DECISIÓN D-35] [BITÁCORA F10-3.5.12] [BITÁCORA F12-3.3.11] [SESIÓN BASC 09/07/2026, 53:06 a 55:01] | Firme; adjunto del plan y anexo del informe: Supuesto B-25 |
| RN-AU-PLA-17 | La fecha de elaboración que muestran el plan y el informe es la de su envío, no la de finalización; los reenvíos del mismo documento conservan la del primer envío; la fecha de una nueva versión está por definir (Anexo B, B-26). El año que muestran el documento y su código es el original de la auditoría, sin importar cuándo se descargue. | Cálculo | [BITÁCORA F08-3.4.5] [BITÁCORA F08-3.4.25] [BITÁCORA F10-3.5.8] | Firme; reenvíos: Supuesto B-26 |
| RN-AU-PLA-18 | Cada documento enviado se conserva tal como se envió; una nueva versión no lo reemplaza. | Política | [DECISIÓN D-91] | Nuevo NOVA |
| RN-AU-PLA-19 | Cuando una modificación aprobada invalida un plan Finalizado, el plan vuelve a En elaboración y el Auditor Líder lo completa y lo finaliza de nuevo. Qué modificaciones lo invalidan depende del estado de salida desde Reprogramada. | Política | [DECISIÓN D-91] | Nuevo NOVA · Supuesto B-08 |
| RN-AU-PLA-20 | La reapertura del informe es una excepción. No modifica ni elimina hallazgos, expedientes ACR ni evaluaciones de auditores ya gestionados, y conserva el informe emitido antes. | Política | [DECISIÓN D-61] [DECISIÓN D-91] | Nuevo NOVA · Supuesto B-12 |
| RN-AU-PLA-21 | Acceden a la asistencia el Propietario y el Coordinador de la norma, para todas las auditorías de su norma, y el Auditor Líder, para las que tiene asignadas. El Auditor Líder la registra y genera el listado, y la puede corregir hasta finalizar el informe. Con la auditoría Suspendida se consulta y descarga lo registrado, sin modificarlo. | Validación | [BITÁCORA F04-3.3.4] [BITÁCORA CU-AU-03-02] [DECISIÓN D-91] | Firme; corrección: Supuesto B-27 |
| RN-AU-PLA-22 | Desde que se habilita el plan, incluso antes de su primer guardado, y hasta que se finaliza, el Coordinador o el Propietario de la norma pueden cambiar desde él las fechas de ejecución de la auditoría, con motivo obligatorio de hasta 200 caracteres y con el flujo de reprogramación de PRO, que exige una nueva evaluación de EVA. El Auditor Líder no cambia el periodo: ajusta la programación de las actividades dentro del periodo autorizado, sin nueva evaluación. Mientras la auditoría está Reprogramada, el plan se consulta y admite guardados preliminares de lo que no dependa de lo pendiente de aprobación, sin usar como definitivas las fechas, la norma ni la Unidad Operativa solicitadas y sin cambiar el estado; no se finaliza, envía ni reenvía el plan, ni se elabora o finaliza el informe. | Validación | [BITÁCORA F11-3.4.3] [BITÁCORA F11-3.4.6] [BITÁCORA F11-3.4.9] [SESIÓN BASC 13/04/2026] [DECISIÓN D-105] | Nuevo NOVA · Reprogramada: Supuesto B-68 |

### 3.3.5 Eventos de dominio

Eventos que publica:

| Evento | Qué lo dispara | Consumidores | Consecuencia | Payload conceptual |
|---|---|---|---|---|
| Equipo asignado | Asignación inicial con Auditor Líder | PRO, Servicio de Comunicaciones | La auditoría pasa a Asignado; se avisa a cada integrante con su función | Auditoría, integrantes y función |
| Equipo reasignado | Cambio posterior del equipo | Servicio de Comunicaciones | Cambian las asignaciones operativas y se avisa; no cambian estados ni se evalúa de nuevo | Auditoría, participaciones anteriores y nuevas |
| Plan de auditoría guardado | Primer guardado del plan | PRO | Estado En Atención; los guardados posteriores no generan cambios | Auditoría, plan |
| Plan de auditoría finalizado | «Finalizar Plan» | PRO | Estado Por Ejecutar | Auditoría, plan, fecha |
| Plan de auditoría enviado | Envío del plan | Servicio de Comunicaciones | Los destinatarios reciben el plan adjunto | Plan, destinatarios, documento |
| Informe de auditoría guardado | Guardado del informe | PRO | El primero deja la auditoría Ejecutada | Auditoría, informe |
| Informe de auditoría finalizado | «Finalizar Auditoría» | PRO, HAL | Estado Finalizada; HAL incorpora los hallazgos que todavía no existen | Auditoría, informe, resultados distintos de Conformidad |
| Informe de auditoría enviado | Envío o reenvío | Servicio de Comunicaciones | Los destinatarios reciben el informe | Informe, destinatarios, opción de envío |
| Informe de auditoría reabierto | Reapertura con motivo | PRO | Estado Ejecutada | Auditoría, informe, motivo |
| Evaluación de auditor solicitada | Envío del informe con evaluación | ADT | El evaluador recibe su pendiente | Auditoría, participación evaluada, evaluador |

Eventos que consume:

| Evento | Origen | Efecto en PLA |
|---|---|---|
| Auditoría aprobada | EVA | La primera aprobación de una auditoría interna admite la asignación del equipo; la aprobación posterior a una reprogramación conserva el equipo y no inicia una asignación |
| Auditoría reprogramada | PRO | Publicada tras la aprobación de EVA. Se actualizan el plan y los avisos según las reglas de PRO; antes de ese evento el plan no cambia de forma definitiva |
| Auditoría suspendida | PRO | Se bloquean las operaciones y se pausan los avisos |
| Auditoría reanudada | PRO | Se habilitan las operaciones según el estado recuperado |
