# 3. Definición de dominios y entidades

## Convenciones del modelo lógico

- Los tipos de las tablas siguientes son lógicos: Texto, Texto largo, Entero, Fecha (sin hora), Fecha y hora, Booleano, Referencia (a otra entidad). El capítulo 6 los traduce a tipos de SQL Server según el estándar de datos de NOVA.
- Obligatorio indica si el dato debe existir cuando la entidad se crea.
- Origen del dato: Usuario (lo ingresa un perfil), Sistema (lo calcula el módulo), Catálogo (se elige de una lista controlada), Maestro compartido (referencia a las tablas generales), Seguridad (lo provee NOVA Seguridad).
- Las columnas de auditoría técnica (creado por, creado el, actualizado por, actualizado el) existen en toda entidad propia y se describen una sola vez en el capítulo 6.

## 3.1 PRO · Programa de auditorías

### 3.1.1 Descripción del dominio

- **Responsabilidad y propósito:** generar el programa anual de cada especialidad, registrar en él las auditorías internas y externas y mantener su vigencia hasta que finalizan.
- **Límites del contexto:** PRO no decide la aprobación (EVA), no conforma el equipo ni elabora el plan y el informe (PLA) y no registra hallazgos (HAL).
- **Reglas generales:** el programa es único por especialidad y año; cada auditoría tiene una sola norma; las auditorías pasan a evaluación cuando se finaliza el registro; las modificaciones quedan limitadas por la etapa de la auditoría.

### 3.1.2 Entidades principales

#### Programa de auditorías

**Definición:** agrupación anual de las auditorías de una especialidad, que se conserva para consultar los periodos históricos. [BITÁCORA 3.1] [DECISIÓN D-01]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Código de programa | Texto | Sí | Sistema | MODELO UNIFICADO; DEF. ANALISTA 22/12/2026 |
| Especialidad | Referencia a Especialidad | Sí | Catálogo | DECISIÓN D-01 |
| Año | Entero | Sí | Sistema | BITÁCORA CU-AU-01-01 |
| Estado del programa | Referencia a Estado del programa | Sí | Sistema | BITÁCORA F13-3.4.19 |
| Objetivo | Texto largo | No | Sistema (texto fijo del programa) | BITÁCORA F13-3.5.8 |
| Alcance | Texto largo | No | Usuario | MODELO UNIFICADO |

**Identificadores:** clave primaria interna; clave única de negocio `Código de programa`; clave única compuesta `Especialidad` más `Año`.

**Relaciones:**

- Con Especialidad: N:1, obligatoria.
- Con Auditoría: 1:N, opcional.

**Invariantes:**

- Existe un solo programa por especialidad y año. (RN-AU-PRO-01)
- El programa solo está Aprobado cuando tiene auditorías vigentes, todas están aprobadas y el registro se finalizó. (RN-AU-PRO-11)

**Ciclo de vida:**

El estado del programa resume el estado de evaluación de sus auditorías vigentes, es decir, las no eliminadas lógicamente. No se edita a mano.

| Código | Estado | Significado |
|---|---|---|
| CREADO | Creado | Sin auditorías vigentes, o ningún otro estado aplica. |
| OBSERVADO | Observado | Al menos una auditoría vigente está observada. |
| CORREGIDO | Corregido | Sin auditorías observadas y al menos una corregida sin nueva decisión. |
| APROBADO | Aprobado | Todas las auditorías vigentes están aprobadas y el registro se finalizó. |

El estado se vuelve a calcular cada vez que se registra, corrige o elimina una auditoría y cuando se publica una decisión de evaluación. Las condiciones se evalúan en este orden y se aplica la primera que se cumple, cualquiera que sea el estado anterior:

| Orden | Desde | Hacia | Condición sobre las auditorías vigentes | Regla |
|---|---|---|---|---|
| Inicio | Sin programa | Creado | El sistema genera el programa anual | RN-AU-PRO-01 |
| 1 | Cualquier estado | Observado | Alguna está observada | RN-AU-PRO-11 |
| 2 | Cualquier estado | Corregido | Ninguna observada y alguna corregida | RN-AU-PRO-11 |
| 3 | Cualquier estado | Aprobado | Hay al menos una, todas están aprobadas y el registro se finalizó | RN-AU-PRO-11 |
| 4 | Cualquier estado | Creado | Todo lo demás: no hay auditorías, o alguna está sin decisión y ninguna observada ni corregida | RN-AU-PRO-11 |

No tiene estado terminal: el programa permanece como histórico.

**Operaciones clave:** generar el programa anual, consultar programas vigentes e históricos, finalizar el registro de auditorías.

#### Auditoría

**Definición:** actividad de revisión de una norma en una Unidad Operativa, interna o externa, registrada en el programa anual. [BITÁCORA CU-AU-01-02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Código de auditoría | Texto | Sí | Sistema | DECISIÓN D-42 |
| Programa | Referencia a Programa de auditorías | Sí | Sistema | MODELO UNIFICADO |
| Norma | Referencia a Norma | Sí | Catálogo | BITÁCORA F13-3.5.52 |
| Unidad Operativa | Referencia a Unidad Operativa | Sí | Maestro compartido | DECISIÓN D-14 |
| Tipo interno o externo | Referencia a Tipo de auditoría | Sí | Usuario | BITÁCORA F13-3.5.51 |
| Año | Entero | Sí | Sistema (año del programa) | MODELO UNIFICADO; DECISIÓN D-88 |
| Número correlativo | Entero | Sí | Sistema | DECISIÓN D-45 |
| Fecha de inicio | Fecha | Sí | Usuario | BITÁCORA F13-3.5.53 |
| Fecha de fin | Fecha | Sí | Usuario | BITÁCORA F13-3.5.53 |
| Estado de auditoría | Referencia a Estado de auditoría | Sí | Sistema | DECISIÓN D-43 |
| Estado de evaluación | Referencia a Estado de evaluación | Sí | Sistema (decisión de EVA) | BITÁCORA F13-3.6.66 a 3.6.70 |
| Fecha de inicio de ejecución | Fecha | No | Sistema (PLA) | MODELO UNIFICADO |
| Fecha de fin de ejecución | Fecha | No | Sistema (PLA) | MODELO UNIFICADO |
| Autorizado por y autorizado el | Identificador de usuario y Fecha y hora | No | Sistema (al aprobar) | DECISIÓN D-25 |
| Eliminado por y eliminado el | Identificador de usuario y Fecha y hora | No | Sistema | DECISIÓN D-25 |

**Identificadores:** clave primaria interna; clave única de negocio `Código de auditoría`; clave única compuesta `Norma`, `Año` y `Número correlativo`. [DECISIÓN D-45]

**Relaciones:**

- Con Programa de auditorías: N:1, obligatoria, con el mismo año.
- Con Norma y Unidad Operativa: N:1, obligatorias.
- Con Evaluación de auditoría (EVA): 1:N, se conserva cada ronda.
- Con Reprogramación de auditoría y Evento de suspensión: 1:N, opcionales.
- Con Participación en el equipo, Plan e Informe (PLA): solo en auditorías internas.
- Con Hallazgo (HAL): 1:N, opcional.

**Invariantes:**

- La auditoría tiene una sola norma, que pertenece a la especialidad de su programa. (RN-AU-PRO-02)
- El año de la auditoría es el año de su programa. (RN-AU-PRO-03)
- El número correlativo es mayor que cero y no se repite para la misma norma y año. (RN-AU-PRO-04)
- La fecha de fin no es anterior a la fecha de inicio. (RN-AU-PRO-06)
- Una auditoría externa no tiene equipo, plan ni informe. (RN-AU-PRO-13)

**Ciclo de vida:**

La auditoría tiene dos estados independientes: el **estado de auditoría**, que indica en qué etapa está el trabajo, y el **estado de evaluación**, que indica la decisión sobre su programación.

Recorrido normal de una auditoría interna:

1. El Coordinador o el Propietario de la norma la registra: estado Creado y evaluación Creado.
2. Finaliza el registro y EVA la aprueba: el estado de evaluación pasa a Aprobado.
3. Con la auditoría aprobada, se asigna al Auditor Líder: estado Asignado.
4. Se guardan los datos generales y procesos del plan: estado En Atención.
5. Se finaliza el plan: estado Por Ejecutar.
6. El Auditor Líder guarda el Informe de Auditoría por primera vez: estado Ejecutada. Los guardados posteriores mantienen este estado.
7. El Auditor Líder completa el informe y pulsa «Finalizar Auditoría»: estado Finalizada.

El paso de las fechas de ejecución no cambia el estado.

Recorrido de una auditoría externa: se registra como Creado y, al aprobarse, pasa a No aplica, donde termina.

Estados de auditoría:

| Código | Estado | Significado | Efecto sobre modificaciones y avisos |
|---|---|---|---|
| CREADO | Creado | Registrada, sin equipo. | Admite modificación. |
| ASIGNADO | Asignado | Con Auditor Líder. | Admite modificación y suspensión. |
| EN_ATENCION | En Atención | Plan en elaboración. | Admite modificación y suspensión. |
| POR_EJECUTAR | Por Ejecutar | Plan finalizado. | Admite modificación y suspensión. |
| REPROGRAMADA | Reprogramada | Cambio que altera el flujo, pendiente de nueva aprobación. | Espera la decisión de EVA. |
| SUSPENDIDA | Suspendida | Actividades en pausa. | No genera avisos ni recordatorios. |
| EJECUTADA | Ejecutada | Informe guardado y sin finalizar. | Solo cambios de datos y reasignación del equipo. |
| FINALIZADA | Finalizada | Informe finalizado. | Sin modificaciones ordinarias; solo reapertura. No se elimina. |
| NO_APLICA | No aplica | Auditoría externa aprobada. | Terminal. |

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Sin auditoría | Creado | Se confirma el registro | RN-AU-PRO-04 |
| 2 | Creado | No aplica | Se aprueba una auditoría externa | RN-AU-PRO-13 |
| 3 | Creado | Asignado | Se asigna el Auditor Líder a una auditoría interna aprobada | RN-AU-PRO-19 |
| 4 | Asignado | En Atención | Se guardan los datos generales y procesos del plan | RN-AU-PRO-19 |
| 5 | En Atención | Por Ejecutar | Se finaliza el plan | RN-AU-PRO-19 |
| 6 | Por Ejecutar | Ejecutada | Primer guardado exitoso del Informe de Auditoría por el Auditor Líder | RN-AU-PRO-19 |
| 7 | Ejecutada | Finalizada | El Auditor Líder pulsa «Finalizar Auditoría» con el informe completo | RN-AU-PRO-19 |
| 8 | Creado aprobado, Asignado, En Atención, Por Ejecutar | Reprogramada | Cambio que altera el flujo | RN-AU-PRO-16 |
| 9 | Reprogramada | Creado, Asignado, En Atención o Por Ejecutar | EVA aprueba el cambio; el destino depende de su impacto sobre el plan (Anexo B, B-08) | RN-AU-PRO-16 |
| 10 | Asignado, En Atención, Por Ejecutar | Suspendida | Suspensión | RN-AU-PRO-22 |
| 11 | Suspendida | Asignado, En Atención o Por Ejecutar | Reanudación, hacia el estado que tenía antes de la suspensión | RN-AU-PRO-23 |
| 12 | Finalizada | Ejecutada | Reapertura por el Auditor Líder con motivo | RN-AU-PRO-24 |

Estado terminal: No aplica. Finalizada cierra el recorrido ordinario y solo se abandona por reapertura. La eliminación es una baja lógica y no es un estado.

```mermaid
stateDiagram-v2
    state "En Atención" as Atencion
    state "Por Ejecutar" as PorEjecutar
    state "No aplica" as NoAplica
    state retorno <<choice>>
    state reanudacion <<choice>>
    [*] --> Creado: Registro confirmado
    Creado --> NoAplica: Externa aprobada
    Creado --> Asignado: Aprobada y Auditor Líder asignado
    Asignado --> Atencion: Plan guardado
    Atencion --> PorEjecutar: Plan finalizado
    PorEjecutar --> Ejecutada: Primer guardado del informe
    Ejecutada --> Finalizada: Finalizar Auditoría
    Creado --> Reprogramada: Cambio de flujo tras aprobación
    Asignado --> Reprogramada: Cambio de flujo
    Atencion --> Reprogramada: Cambio de flujo
    PorEjecutar --> Reprogramada: Cambio de flujo
    Reprogramada --> retorno: Cambio aprobado
    retorno --> Creado: Según impacto
    retorno --> Asignado: Según impacto
    retorno --> Atencion: Según impacto
    retorno --> PorEjecutar: Según impacto
    Asignado --> Suspendida: Suspender
    Atencion --> Suspendida: Suspender
    PorEjecutar --> Suspendida: Suspender
    Suspendida --> reanudacion: Reanudar
    reanudacion --> Asignado: Estaba Asignado
    reanudacion --> Atencion: Estaba En Atención
    reanudacion --> PorEjecutar: Estaba Por Ejecutar
    Finalizada --> Ejecutada: Reapertura con motivo
    NoAplica --> [*]
    Finalizada --> [*]
```

Estados de evaluación:

| Código | Estado | Significado |
|---|---|---|
| CREADO | Creado | Sin decisión. |
| OBSERVADO | Observado | EVA pidió una corrección y registró el comentario. |
| CORREGIDO | Corregido | Corregida tras una observación, o con un cambio de flujo tras una aprobación, sin nueva decisión. |
| APROBADO | Aprobado | Conforme. |

**Operaciones clave:** registrar, corregir, reprogramar, suspender, reanudar y eliminar.

#### Reprogramación de auditoría

**Definición:** registro histórico de un cambio de fechas de una auditoría. [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Fechas de inicio y fin anteriores | Fecha | Sí | Sistema | MODELO UNIFICADO |
| Fechas de inicio y fin nuevas | Fecha | Sí | Usuario | MODELO UNIFICADO |
| Motivo | Texto largo | Sí | Usuario | DECISIÓN D-62 |
| Modificado por y fecha del cambio | Identificador de usuario y Fecha y hora | Sí | Sistema | MODELO UNIFICADO |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Auditoría. **Invariantes:** cada registro conserva las fechas anteriores, las nuevas y el motivo, y no se modifica ni se elimina. (RN-AU-PRO-17) **Ciclo de vida:** sin estados. **Operaciones clave:** registrar y consultar.

Esta entidad cubre solo los cambios de fechas. Para los demás cambios que alteran el flujo, el modelo vigente conserva lo siguiente (Anexo B, B-13):

| Cambio | Qué conserva el modelo vigente | Qué no conserva |
|---|---|---|
| Norma | Usuario y fecha de la última actualización de la auditoría | La norma anterior, el código anterior y el motivo |
| Alcance | Usuario y fecha de la última actualización | El valor anterior y el motivo |
| Unidad de negocio o Unidad Operativa | Usuario y fecha de la última actualización de la auditoría | La Unidad Operativa anterior, el código anterior y el motivo |

#### Evento de suspensión

**Definición:** registro de una suspensión o de una reanudación de una auditoría. [BITÁCORA P4-02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Evento (suspensión o reanudación) | Texto controlado | Sí | Usuario | MODELO UNIFICADO |
| Realizado por y fecha del evento | Identificador de usuario y Fecha y hora | Sí | Sistema | MODELO UNIFICADO |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Auditoría. **Invariantes:** las suspensiones y reanudaciones se alternan. (RN-AU-PRO-22) **Ciclo de vida:** sin estados. **Operaciones clave:** registrar y consultar el periodo suspendido.

### 3.1.3 Objetos de valor

| Objeto de valor | Composición | Condición |
|---|---|---|
| Periodo anual | Año | Coincide en el programa y en sus auditorías. |
| Rango de fechas | Fecha de inicio y fecha de fin | La fecha de fin no es anterior a la de inicio. |
| Código de auditoría | Norma, Unidad Operativa, tipo (I o E), número y año | Ejemplo ficticio: `BASC-TCNO-I-0001-26`. |
| Tipo interno o externo | I o E | Determina si la auditoría tiene equipo, plan e informe. |

### 3.1.4 Reglas de negocio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-AU-PRO-01 | El sistema genera automáticamente un solo programa por especialidad y año, el primer día del año en la hora de Lima. Si ya existe, se recupera el existente. El mecanismo técnico y la hora exacta los define el equipo de desarrollo y no se requiere un botón de creación manual. | Política | [SESIÓN BASC 13/07/2026, 04:08] [BITÁCORA CU-AU-01-01] [DECISIÓN D-01] | Firme |
| RN-AU-PRO-02 | Cada auditoría pertenece a un programa y tiene una sola norma, de la especialidad de ese programa, y una sola Unidad Operativa. | Validación | [BITÁCORA CU-AU-01-02] [DECISIÓN D-01] [DECISIÓN D-14] | Firme |
| RN-AU-PRO-03 | El año de la auditoría es el año de su programa. | Validación | [MODELO UNIFICADO] [DECISIÓN D-88] | Firme |
| RN-AU-PRO-04 | El sistema asigna al confirmar el registro un número correlativo mayor que cero, único por norma y año. El número de una auditoría eliminada no se reutiliza. | Cálculo | [DECISIÓN D-45] [DECISIÓN D-25] | Firme |
| RN-AU-PRO-05 | El código de auditoría se forma con norma, Unidad Operativa, tipo (I o E), número y año. | Cálculo | [DECISIÓN D-42] | Firme |
| RN-AU-PRO-06 | Las fechas de inicio y fin son obligatorias. Al registrar no pueden ser anteriores a la fecha actual de Lima y la fecha de fin no es anterior a la de inicio. | Validación | [BITÁCORA F13-3.5.53] | Firme |
| RN-AU-PRO-07 | Si en el rango de fechas elegido existe una auditoría de otra norma, el sistema lo avisa y permite continuar o cancelar. | Validación | [BITÁCORA F13-3.5.57] | Firme |
| RN-AU-PRO-08 | Solo el Coordinador o el Propietario de la norma registran, corrigen y finalizan el registro de auditorías. | Validación | [BITÁCORA CU-AU-01-02] [BITÁCORA F13-3.5.6] | Firme |
| RN-AU-PRO-09 | Las auditorías pasan a evaluación solo al finalizar el registro, que envía al Propietario el conjunto de auditorías pendientes de evaluación. | Política | [BITÁCORA F13-3.5.78] [BITÁCORA F12-3.3.2] | Firme |
| RN-AU-PRO-10 | Se admiten auditorías nuevas en un programa hasta el último día de febrero del año siguiente a las 23:59 horas de Lima. Las auditorías registradas se pueden operar hasta que finalicen. | Validación | [BITÁCORA F13-3.4.12] [BITÁCORA F13-3.4.13] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA · Supuesto B-09 |
| RN-AU-PRO-11 | El estado del programa se calcula de sus auditorías vigentes: Observado si alguna está observada; si no, Corregido si alguna está corregida; si no, Aprobado si hay al menos una, todas están aprobadas y el registro se finalizó; en otro caso, Creado. Un programa sin auditorías permanece en Creado. No existe el estado En Revisión. | Cálculo | [SESIÓN BASC 13/07/2026, 07:38 a 07:56] [BITÁCORA F13-3.4.27] [DEF. ANALISTA 22/12/2026] | Estados firmes; precedencia: Supuesto B-07 |
| RN-AU-PRO-12 | Una auditoría observada admite la corrección de sus datos editables, con las validaciones de cada campo y sin modificar los que asigna el sistema, muestra la observación recibida y al guardarse queda en evaluación Corregido. | Política | [BITÁCORA F13-3.5.46] [BITÁCORA F13-3.5.87] | Firme |
| RN-AU-PRO-13 | La auditoría externa termina en la evaluación: al aprobarse queda en No aplica, sin equipo, plan ni informe. Sus hallazgos se registran después. | Política | [DECISIÓN D-39] [BITÁCORA F13-3.5.4] | Firme |
| RN-AU-PRO-14 | Una auditoría se modifica solo en planificación o ejecución. Al finalizar el informe se bloquea toda modificación ordinaria. El envío del informe solo lo comunica y no cambia este bloqueo. | Validación | [DECISIÓN D-61] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA |
| RN-AU-PRO-15 | Los cambios solo de datos se admiten hasta antes de finalizar el informe, no exigen motivo, no afectan el flujo ni generan una nueva evaluación. Los cambios que alteran el flujo (fechas, alcance, norma, unidad de negocio o Unidad Operativa) se admiten solo en planificación o ejecución y exigen motivo: para las fechas es un requerimiento confirmado y para los demás es una definición adoptada. La reasignación del equipo no exige motivo, no altera el flujo y se rige por RN-AU-PLA-04. Toda modificación conserva su trazabilidad de usuario y fecha. | Validación | [MINUTA BASC 13/04/2026] [MINUTA ISO 9001 15/06/2026] [SESIÓN BASC 09/07/2026, 46:04 y 59:25] [DECISIÓN D-62] [DECISIÓN D-93] [DECISIÓN D-102] | Motivo en fechas: Firme; en otros cambios de flujo: Nuevo NOVA |
| RN-AU-PRO-16 | Un cambio de fechas, alcance, norma, unidad de negocio o Unidad Operativa en una auditoría aprobada se registra con su motivo y la deja en evaluación Corregido y estado Reprogramada. El plan y los avisos se actualizan solo cuando EVA aprueba el cambio. El estado de salida de Reprogramada depende del impacto del cambio sobre el plan y no es automático. La reasignación del equipo no produce este efecto (RN-AU-PLA-04). | Política | [BITÁCORA F13-3.5.89] [SESIÓN BASC 09/07/2026, 46:04] [DECISIÓN D-62] [DECISIÓN D-93] | Nuevo NOVA · Supuesto B-08 |
| RN-AU-PRO-17 | Cada cambio de fechas se conserva con las fechas anteriores y nuevas, el motivo y el usuario. | Política | [MODELO UNIFICADO] [DECISIÓN D-62] | Firme |
| RN-AU-PRO-18 | El cambio de norma se limita a una norma de la misma especialidad y asigna un nuevo número correlativo y código; el número anterior no se reutiliza. Exige conservar el código anterior, volver a validar las habilitaciones del equipo auditor y revisar la información del plan ligada a la norma original. | Cálculo | [DECISIÓN D-25] [DECISIÓN D-62] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA · Supuestos B-10 y B-13 |
| RN-AU-PRO-19 | El estado de auditoría se actualiza con los hitos: Asignado al asignar al Auditor Líder, En Atención al guardar el plan, Por Ejecutar al finalizarlo, Ejecutada con el primer guardado exitoso del Informe de Auditoría por el Auditor Líder y Finalizada cuando este completa el informe y pulsa «Finalizar Auditoría». Los guardados posteriores mantienen Ejecutada. El paso de las fechas de ejecución no cambia el estado. | Política | [BITÁCORA F13-3.6.58] [BITÁCORA F08-3.3.4] [BITÁCORA F11-3.4.32] [BITÁCORA F10-3.5.15] [DECISIÓN D-87] | Nuevo NOVA |
| RN-AU-PRO-20 | No se elimina una auditoría con informe finalizado, aunque se haya reabierto o no tenga hallazgos, ni una auditoría externa con hallazgos vinculados. | Validación | [BITÁCORA P4-01] | Firme |
| RN-AU-PRO-21 | La eliminación permitida es lógica, conserva registros y referencias y detiene los avisos. | Política | [DECISIÓN D-25] | Firme |
| RN-AU-PRO-22 | Solo el Coordinador o el Propietario de la norma suspenden una auditoría Asignada, En Atención o Por Ejecutar. La suspensión pausa actividades y avisos, y cada suspensión se cierra con una reanudación antes de admitir otra. | Política | [BITÁCORA P4-02] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA · Supuesto B-11 |
| RN-AU-PRO-23 | Al reanudar, la auditoría recupera el estado que tenía antes de la suspensión, que no es necesariamente Asignado, y conserva las fechas originales. Se emite un solo aviso con la situación actual y el periodo de suspensión; los avisos del periodo suspendido se omiten. | Política | [BITÁCORA P4-02] | Firme |
| RN-AU-PRO-24 | Solo el Auditor Líder reabre una auditoría Finalizada, con motivo registrado. La auditoría vuelve a Ejecutada y requiere «Finalizar Auditoría» de nuevo. Los hallazgos ya generados, sus expedientes ACR y las evaluaciones de auditores se conservan sin duplicarse, y el informe corregido se vuelve a enviar. | Política | [DECISIÓN D-61] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA · Supuesto B-12 |

#### Reglas de modificación

Las reglas RN-AU-PRO-14 a RN-AU-PRO-18 y RN-AU-PRO-24 son las reglas de modificación identificadas como BR-AUD-MOD. [DECISIÓN D-70] [DECISIÓN D-88]

| Tipo de cambio | Ejemplos | Hasta cuándo | Motivo | Efecto en el flujo |
|---|---|---|---|---|
| Solo de datos | Observaciones, descripción, correcciones de texto | Antes de finalizar el informe | No se exige | Ninguno; no hay nueva evaluación |
| Altera el flujo | Fechas, alcance, norma, unidad de negocio o Unidad Operativa | Planificación o ejecución | Obligatorio | Si estaba aprobada, pasa a Reprogramada y a nueva evaluación |
| Reasignación del equipo | Auditor Líder, Auditor, Observador | Hasta finalizar el informe | No se exige | Actualiza asignaciones y avisos; no cambia estados ni genera nueva evaluación |

### 3.1.5 Eventos de dominio

Eventos que publica:

| Evento | Qué lo dispara | Consumidores | Consecuencia | Payload conceptual |
|---|---|---|---|---|
| Programa generado | El sistema crea el programa anual | PRO | Se pueden registrar auditorías | Programa, especialidad, año |
| Auditoría registrada | Se guarda una auditoría nueva | PRO | Se recalcula el programa; todavía no pasa a evaluación | Auditoría, programa |
| Auditoría programada | Se finaliza el registro de auditorías | EVA | La auditoría queda disponible para decisión | Auditoría, norma, Unidad Operativa, tipo, fechas |
| Auditoría corregida | Se guarda la corrección de una auditoría observada | EVA | Nueva ronda de evaluación | Auditoría, datos cambiados |
| Modificación de auditoría solicitada | Se guarda un cambio de flujo en una auditoría aprobada | EVA | Queda Reprogramada; el plan y los avisos no cambian todavía | Auditoría, valores anteriores y nuevos, motivo |
| Auditoría reprogramada | EVA aprueba la modificación solicitada | PLA, Servicio de Comunicaciones | Se actualizan el plan y los avisos | Auditoría, valores anteriores y nuevos, motivo |
| Auditoría suspendida | Se suspende | PLA, Servicio de Comunicaciones | Se pausan actividades y avisos | Auditoría, fecha, usuario |
| Auditoría reanudada | Se reanuda | PLA, Servicio de Comunicaciones | Se emite el aviso único | Auditoría, periodo suspendido |

Eventos que consume:

| Evento | Origen | Efecto en PRO |
|---|---|---|
| Auditoría aprobada | EVA | Evaluación Aprobado; la externa pasa a No aplica; la reprogramada sale de Reprogramada; se recalcula el programa |
| Auditoría observada | EVA | Evaluación Observado; se recalcula el programa |
| Equipo asignado, con Auditor Líder | PLA | Estado Asignado |
| Plan de auditoría guardado | PLA | Estado En Atención |
| Plan de auditoría finalizado | PLA | Estado Por Ejecutar |
| Informe de auditoría guardado, primera vez | PLA | Estado Ejecutada |
| Informe de auditoría finalizado | PLA | Estado Finalizada |
| Informe de auditoría reabierto | PLA | Estado Ejecutada |
