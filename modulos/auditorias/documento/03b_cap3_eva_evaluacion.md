## 3.2 EVA · Evaluación del programa

### 3.2.1 Descripción del dominio

- **Responsabilidad y propósito:** registrar la decisión del Propietario de Norma sobre cada auditoría presentada y conservar cada ronda de revisión.
- **Límites del contexto:** EVA no registra ni corrige auditorías (PRO), no conforma el equipo (PLA), no evalúa la eficacia (EFI) ni el desempeño de auditores (ADT).
- **Reglas generales:** cada auditoría tiene su propia decisión; el programa se agrupa por especialidad y los permisos se delimitan por norma; las decisiones surten efecto al pulsar «Finalizar»; una auditoría aprobada u observada no se vuelve a evaluar sin una ronda nueva.

### 3.2.2 Entidades principales

#### Evaluación de auditoría

**Definición:** ronda de decisión sobre una auditoría, en la que el Propietario de Norma la aprueba o la observa. [BITÁCORA CU-AU-02-01] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Auditoría | Referencia a Auditoría | Sí | Sistema | MODELO UNIFICADO |
| Evaluador | Identificador de usuario | Sí | Seguridad | BITÁCORA F13-3.6.39; MODELO UNIFICADO |
| Decisión (Aprobar u Observar) | Texto controlado | No, hasta decidir | Usuario | BITÁCORA CU-AU-02-01 |
| Observación | Texto largo | Sí, si la decisión es Observar | Usuario | BITÁCORA F13-3.6.94 |
| Fecha de evaluación (decisión preliminar) | Fecha y hora | No, hasta decidir | Sistema | MODELO UNIFICADO |
| Fecha de finalización | Fecha y hora | No, hasta finalizar | Sistema | SESIÓN BASC 09/07/2026, 40:46; MODELO UNIFICADO |

La fecha de evaluación registra la última decisión preliminar. La fecha de finalización registra el momento en que la decisión surte efecto y es la que se muestra como última fecha de evaluación. El evaluador de una ronda finalizada es quien la finaliza. La identificación de quien registra y de quien modifica cada decisión preliminar está por validar con el Administrador de base de datos (Anexo B, B-66).

**Identificadores:** clave primaria interna.

**Relaciones:**

- Con Auditoría (PRO): N:1, obligatoria. Cada auditoría acumula sus rondas.

**Invariantes:**

- Una decisión Observar tiene observación no vacía. (RN-AU-EVA-04)
- Una ronda finalizada tiene decisión, evaluador, fecha de evaluación y fecha de finalización, y no se modifica ni se elimina. (RN-AU-EVA-09)
- Cada auditoría tiene como máximo una ronda sin finalizar. (RN-AU-EVA-09)

**Ciclo de vida de la ronda:**

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Sin ronda | Sin finalizar | El evaluador registra una decisión sobre una auditoría presentada | RN-AU-EVA-02 |
| 2 | Sin finalizar | Sin finalizar | El evaluador cambia la decisión o la observación | RN-AU-EVA-05 |
| 3 | Sin finalizar | Finalizada | El evaluador pulsa «Finalizar» con todas las pendientes de su alcance decididas | RN-AU-EVA-05 y RN-AU-EVA-06 |

Estado terminal: Finalizada.

**Efecto de las rondas en el estado de evaluación de la auditoría:**

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Creado | Aprobado | Se finaliza la decisión Aprobar | RN-AU-EVA-05 |
| 2 | Creado | Observado | Se finaliza la decisión Observar | RN-AU-EVA-05 |
| 3 | Observado | Corregido | Se guarda la corrección en PRO | RN-AU-PRO-12 |
| 4 | Corregido | Aprobado | Se finaliza la decisión Aprobar | RN-AU-EVA-05 |
| 5 | Corregido | Observado | Se finaliza la decisión Observar | RN-AU-EVA-05 |
| 6 | Aprobado | Corregido | Cambio que altera el flujo en PRO | RN-AU-PRO-16 |

```mermaid
stateDiagram-v2
    [*] --> Creado: Auditoría registrada
    Creado --> Aprobado: Finalizar con Aprobar
    Creado --> Observado: Finalizar con Observar
    Observado --> Corregido: Corrección guardada
    Corregido --> Aprobado: Finalizar con Aprobar
    Corregido --> Observado: Finalizar con Observar
    Aprobado --> Corregido: Cambio de flujo
```

**Operaciones clave:** consultar las auditorías presentadas, aprobar, aprobar todas las pendientes, observar, finalizar y consultar el historial de rondas.

### 3.2.3 Objetos de valor

| Objeto de valor | Composición | Condición |
|---|---|---|
| Decisión de evaluación | Aprobar u Observar | Una por ronda. |
| Observación de evaluación | Texto | Obligatoria al observar; límite de 700 palabras por validar (Anexo B, B-15). |

### 3.2.4 Reglas de negocio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-AU-EVA-01 | El Propietario de Norma accede a los programas de especialidad que incluyen una norma que tiene asignada, y solo aprueba u observa las auditorías de sus normas. La habilitación en una norma no se extiende a otra del mismo programa: quien tiene solo ISO 14001 no evalúa auditorías ISO 45001. La consulta de las demás auditorías se rige por la matriz de roles de NOVA Seguridad. | Validación | [BITÁCORA CU-AU-02-01] [BITÁCORA F13-3.6.20] [DECISIÓN D-54] [DECISIÓN D-89] | Firme |
| RN-AU-EVA-02 | Se evalúan las auditorías vigentes presentadas: las de registro finalizado, las corregidas y las que tienen una modificación solicitada. | Validación | [BITÁCORA CU-AU-02-01] [BITÁCORA F13-3.5.78] | Firme |
| RN-AU-EVA-03 | Cada auditoría tiene su decisión. Se aprueba una por una o con «Aprobar todas», que aplica solo a las auditorías habilitadas para evaluación, sin decisión registrada en la ronda actual y de las normas autorizadas. No sobrescribe decisiones preliminares ni rondas anteriores. «Aprobar todas» alcanza las que cumplen los filtros aplicados, en todas las páginas. | Política | [BITÁCORA CU-X02] [BITÁCORA F13-3.6.44] [DECISIÓN D-89] [DEF. ANALISTA 22/12/2026] | Firme; alcance por filtros: Supuesto B-65 |
| RN-AU-EVA-04 | Observar exige una observación individual no vacía. Se adopta un límite de 700 palabras mientras no se valide la fuente. | Validación | [BITÁCORA F13-3.6.94] [DEF. ANALISTA 22/12/2026] | Obligatoriedad firme; límite: Supuesto B-15 |
| RN-AU-EVA-05 | Las decisiones se pueden cambiar mientras no se finalicen. Al pulsar «Finalizar» surten efecto: se actualiza la evaluación de cada auditoría y el estado del programa. | Política | [BITÁCORA F13-3.6.45] [BITÁCORA F13-3.6.105] [MODELO UNIFICADO] | Firme |
| RN-AU-EVA-06 | No se puede finalizar mientras quede sin decisión una auditoría presentada, pendiente de evaluación y de una norma autorizada al usuario; el sistema indica cuántas faltan. No bloquean la finalización las auditorías de otras normas ni las observadas que esperan corrección. | Validación | [BITÁCORA F13-3.6.90] [BITÁCORA F13-3.6.104] [DECISIÓN D-89] | Firme |
| RN-AU-EVA-07 | Una auditoría aprobada no se vuelve a evaluar. Solo un cambio que altera el flujo abre una ronda nueva; la reasignación del equipo auditor no la abre (RN-AU-PLA-04). | Validación | [BITÁCORA F13-3.6.99] [DECISIÓN D-62] [DECISIÓN D-91] | Firme |
| RN-AU-EVA-08 | Una auditoría observada no recibe una nueva evaluación hasta que se registre su corrección. | Validación | [SESIÓN BASC 09/07/2026, 18:34 y 37:16] [DECISIÓN D-89] | Firme |
| RN-AU-EVA-09 | Cada auditoría tiene como máximo una ronda sin finalizar. Las rondas finalizadas se conservan y no se modifican ni se eliminan. | Política | [MODELO UNIFICADO] [DECISIÓN D-25] | Firme |
| RN-AU-EVA-10 | Al aprobarse se registran quién autoriza y cuándo. La primera aprobación de una auditoría interna habilita la asignación del equipo y la externa pasa a No aplica. La aprobación posterior a una reprogramación aplica el retorno definido en PRO (RN-AU-PRO-16) y no inicia por sí sola una nueva conformación del equipo; la necesidad de revisar el plan o el equipo depende del impacto del cambio (Anexo B, B-08 y B-10). | Política | [MODELO UNIFICADO] [DECISIÓN D-39] [DECISIÓN D-89] | Firme |
| RN-AU-EVA-11 | Al finalizar se avisa al Coordinador de Norma con el resultado consolidado de las auditorías aprobadas y observadas en esa finalización, y no con un correo por cada auditoría. | Política | [BITÁCORA F12-3.3.4] [BITÁCORA F12-3.3.6] [DECISIÓN D-89] | Firme |
| RN-AU-EVA-12 | El listado de programas muestra el evaluador y la fecha de finalización de la última evaluación finalizada del programa. La vista de la auditoría individual no muestra quién la evaluó; el historial de rondas se conserva. | Cálculo | [SESIÓN BASC 09/07/2026, 40:46 a 42:12] [BITÁCORA F13-3.6.39] [BITÁCORA F13-3.6.40] | Firme |
| RN-AU-EVA-13 | El número de correcciones de una auditoría suma las correcciones registradas tras una observación y las modificaciones de flujo que abren una ronda nueva. Los cambios solo informativos y las reasignaciones del equipo no cuentan. El programa muestra la suma de sus auditorías vigentes. | Cálculo | [BITÁCORA F13-3.6.32] [BITÁCORA F13-3.6.38] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA · Supuesto B-17 |
| RN-AU-EVA-14 | El Propietario de Norma puede registrar y evaluar la misma auditoría si tiene los permisos. No se exige separación por persona. | Política | [DECISIÓN D-89] | Nuevo NOVA |

### 3.2.5 Eventos de dominio

Eventos que publica:

| Evento | Qué lo dispara | Consumidores | Consecuencia | Payload conceptual |
|---|---|---|---|---|
| Auditoría aprobada | Se finaliza la decisión Aprobar | PRO, PLA | PRO actualiza estados; en la primera aprobación de una auditoría interna PLA puede conformar el equipo; tras una reprogramación se aplica RN-AU-PRO-16 | Auditoría, evaluador, fecha de finalización |
| Auditoría observada | Se finaliza la decisión Observar | PRO | PRO habilita la corrección | Auditoría, observación, evaluador, fecha de finalización |

Cada auditoría produce su propio evento. El aviso al Coordinador de Norma es un envío consolidado del Servicio de Comunicaciones que se origina en la acción «Finalizar» (RN-AU-EVA-11), no en cada evento.

Eventos que consume:

| Evento | Origen | Efecto en EVA |
|---|---|---|
| Auditoría programada | PRO | La auditoría queda pendiente de decisión |
| Auditoría corregida | PRO | Queda pendiente de una ronda nueva |
| Modificación de auditoría solicitada | PRO | Queda pendiente de una ronda nueva, con los valores anteriores y nuevos |
