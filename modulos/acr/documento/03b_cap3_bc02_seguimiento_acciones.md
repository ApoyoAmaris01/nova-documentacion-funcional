## 3.2 BC02 · Seguimiento de acciones

### 3.2.1 Descripción del dominio

- **Responsabilidad y propósito:** controlar la ejecución de cada acción del plan aprobado hasta que todas sus evidencias estén aprobadas en los niveles de revisión del origen, y producir los indicadores de avance y adherencia. [EVENTSTORMING #06 a #08]
- **Límites del contexto:** BC02 recibe las acciones de BC01 al aprobarse el plan y le informa cuando una acción se completa. No evalúa la eficacia.
- **Reglas generales:** una acción se completa solo cuando todas sus evidencias están aprobadas; una evidencia observada vuelve al responsable de esa acción y no reinicia el análisis; la fecha compromiso original de una acción se conserva siempre. [BITÁCORA FL-02, FL-03, FL-04]

### 3.2.2 Entidades principales

#### Acción

**Definición:** tarea del plan de acción vinculada a una causa, con un responsable y una fecha compromiso. En SHO se denomina también control. [EVENTSTORMING #04] [HTML V14]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Causa raíz | Referencia | Sí | Usuario | HTML V14 |
| Descripción de la acción | Texto (máximo 220 caracteres) | Sí | Usuario | HTML V14 |
| Plazo de acción | Texto: Corto, Mediano, Largo | Sí | Usuario (selección manual) | BITÁCORA TR-06 |
| Tipo de acción | Texto: Correctiva, Preventiva, Mejoramiento | Sí | Usuario | HTML V14 |
| Responsable de la acción | Referencia a Persona | Sí | Usuario | HTML V14 |
| Fecha de inicio | Fecha | Sí en SHO; No en los demás orígenes | Usuario o Sistema (fecha de la primera carga de evidencia) | DEF. ANALISTA 03/12/2026 |
| Fecha compromiso vigente | Fecha | Sí | Usuario o Sistema | HTML V14 |
| Fecha compromiso original | Fecha | Sí desde la aprobación | Sistema | HTML V14 |
| Estado de la acción | Texto: En proceso o Finalizado | Sí | Sistema | HTML V14 |
| Tipo de control (solo SHO) | Texto: EPP, Administrativo, Ingeniería, Sustitución, Eliminación | Sí en SHO | Usuario | HTML V14 |

**Identificadores:** clave primaria interna; el número de acción es secuencial dentro del expediente.

**Relaciones:** N:1 con Expediente; N:1 con Causa raíz; 1:N con Evidencia; 1:N con Reprogramación; 1:0..1 con Control SHO.

**Invariantes:**

- Al crear o editar una acción, el inicio informado es igual o anterior al compromiso. El inicio registrado automáticamente al cargar la primera evidencia puede ser posterior. (RN-ACR-16, RN-ACR-SA-26)
- La fecha compromiso original no cambia después de la aprobación. (RN-ACR-22, RN-ACR-SA-14)
- Una acción pertenece a una causa que existe en el expediente. (RN-ACR-17)

**Ciclo de vida:** el progreso de la acción se deriva de sus evidencias.

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | (ninguno) | Plan por aprobar | La acción se registra y el plan no está aprobado | RN-ACR-SA-01 |
| 2 | Plan por aprobar | Pendiente de evidencia | Se aprueba el plan | RN-ACR-22 |
| 3 | Pendiente de evidencia | Pendiente de envío | Se carga una evidencia (En preparación) | RN-ACR-SA-05 |
| 3 | Pendiente de evidencia | En revisión | Desde Mis pendientes se confirma toda la primera carga con envío directo; las evidencias quedan Pendientes de revisión | RN-ACR-SA-01, RN-ACR-SA-23, RN-ACR-SA-28 |
| 4 | Pendiente de envío | En revisión | Se envía la evidencia | RN-ACR-SA-06 |
| 5 | En revisión | Evidencia observada | Un evaluador observa la evidencia | RN-ACR-SA-10 |
| 6 | Evidencia observada | En revisión | Se subsana y se reenvía | RN-ACR-SA-11 |
| 7 | En revisión | Completada | Todas las evidencias quedan aprobadas en todos los niveles | RN-ACR-SA-02, RN-ACR-SA-08 |

Estado terminal: Completada. Una acción Completada no admite nuevas evidencias ni reprogramaciones.

![Estados de seguimiento de una acción](diagramas/drawio/03b_acr_estados_accion.png)

**Operaciones clave:** agregar, editar y retirar acción (antes de la aprobación), consultar evidencias de la acción, solicitar reprogramación.

#### Control SHO

**Definición:** control del Registro de Controles de SHO que se genera al aprobar el plan, uno por acción. La gestión independiente de controles SHO queda fuera. [BITÁCORA SHO-03, BK-04]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Acción | Referencia | Sí | Sistema | HTML V14 |
| Identificador del control | Texto `CTRL-<código ACR>-<n.º de acción>` | Sí | Sistema | HTML V14 |
| Tipo de control | Texto (copiado de la acción) | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Identificador del control`.

**Relaciones:** 1:1 con Acción (solo SHO).

**Invariantes:** se genera una sola vez por acción, al aprobar el plan (RN-ACR-SA-21).

**Ciclo de vida:** se crea al aprobar; el avance de la acción lo completa (evento Control completado).

**Operaciones clave:** generar, consultar.

#### Evidencia

**Definición:** sustento documental de la ejecución de una acción. Cada archivo cargado constituye una evidencia con sus versiones. [EVENTSTORMING #06]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Acción | Referencia | Sí | Usuario | HTML V14 |
| Título (descripción de la evidencia) | Texto largo (máximo 1000 caracteres) | Sí | Usuario | HTML V14 |
| Estado | Texto: En preparación, Pendiente de revisión, Observada, Aprobada | Sí | Sistema | HTML V14 |
| Nivel actual de revisión | Entero (posición del nivel) | No | Sistema | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Acción; 1:N con Versión de evidencia.

**Invariantes:** el estado de la evidencia coincide con el estado de su última versión (RN-ACR-SA-12); el nivel actual existe solo mientras la evidencia está Pendiente de revisión.

**Ciclo de vida:**

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | (ninguno) | En preparación | Evidencia guardada sin enviar | RN-ACR-SA-05 |
| 1 | (ninguno) | Pendiente de revisión | Evidencia guardada y enviada | RN-ACR-SA-05 |
| 2 | En preparación | Pendiente de revisión | Envío de la evidencia | RN-ACR-SA-06 |
| 3 | Pendiente de revisión | Pendiente de revisión | Aprobación de un nivel que no es el último | RN-ACR-SA-08 |
| 3 | Pendiente de revisión | Aprobada | Aprobación del último nivel | RN-ACR-SA-08 |
| 3 | Pendiente de revisión | Observada | Observación del evaluador | RN-ACR-SA-10 |
| 4 | Observada | Pendiente de revisión | Subsanación con nueva versión | RN-ACR-SA-11 |

Estado terminal: Aprobada.

**Operaciones clave:** cargar, enviar, ver detalle, revisar, observar, subsanar.

#### Versión de evidencia

**Definición:** cada presentación de una evidencia. La subsanación genera una versión nueva y conserva las anteriores. [EVENTSTORMING #07]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Evidencia | Referencia | Sí | Sistema | HTML V14 |
| Número de versión | Entero desde 1 | Sí | Sistema | HTML V14 |
| Nombre del archivo | Texto | Sí | Usuario | HTML V14 |
| Descripción | Texto largo | Sí | Usuario | HTML V14 |
| Fecha de carga | Fecha | Sí | Sistema: recepción en ACR en hora de Lima, registrada tras confirmar la carga completa | [DEF. ANALISTA 16/12/2026]; D-93 |
| Fecha de envío | Fecha | No (nulo en preparación) | Sistema | HTML V14 |
| Estado de la versión | Texto | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Evidencia` más `Número de versión`.

**Relaciones:** N:1 con Evidencia; 1:N con Decisión sobre la evidencia.

**Invariantes:** después del envío no se modifican el archivo ni la descripción. La revisión solo actualiza el estado de la versión vigente y registra nuevas decisiones (RN-ACR-SA-12).

**Ciclo de vida:** la versión vigente refleja el resultado de la revisión. Al subsanar se crea una nueva versión y la anterior conserva su archivo, descripción, último estado y decisiones.

**Operaciones clave:** crear, consultar.

#### Decisión sobre la evidencia

**Definición:** aprobación u observación de una versión de evidencia por un evaluador en un nivel. [BITÁCORA AUD-04, CAL-02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Versión de evidencia | Referencia | Sí | Sistema | HTML V14 |
| Decisión | Texto: Aprobada u Observada | Sí | Usuario | HTML V14 |
| Nivel de revisión | Texto (Local, Corporativa, Higiene Ocupacional) | Sí | Sistema | HTML V14 |
| Evaluador | Referencia a Persona | Sí | Sistema | HTML V14 |
| Fecha | Fecha | Sí | Sistema | HTML V14 |
| Comentario | Texto (máximo 600 caracteres) | Sí si es Observada | Usuario | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Versión de evidencia.

**Invariantes:** el evaluador no es el responsable de la acción (RN-ACR-SA-09); no se modifica una decisión registrada (RN-ACR-SA-12).

**Ciclo de vida:** se crea una vez; no cambia.

**Operaciones clave:** aprobar, observar.

#### Reprogramación

**Definición:** solicitud de cambio de la fecha compromiso de una acción, con su decisión. [BITÁCORA FL-04]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Acción | Referencia | Sí | Sistema | HTML V14 |
| Estado | Texto: pending, approved, rejected, cancelled (se muestra Reprogramación solicitada mientras está pendiente) | Sí | Sistema | HTML V14 |
| Fecha vigente al solicitar | Fecha | Sí | Sistema | HTML V14 |
| Fecha propuesta | Fecha | Sí | Usuario | HTML V14 |
| Motivo y sustento | Texto largo | Sí | Usuario | HTML V14 |
| Archivo de sustento (nombre) | Texto | No | Usuario | HTML V14 |
| Solicitante | Referencia a Persona | Sí | Sistema | HTML V14 |
| Fecha de solicitud | Fecha | Sí | Sistema | HTML V14 |
| Evaluador | Referencia a Persona | No | Sistema | HTML V14 |
| Fecha de decisión | Fecha | No | Sistema | HTML V14 |
| Fecha aprobada | Fecha | No | Usuario | HTML V14 |
| Comentario de la decisión | Texto largo | No | Usuario | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Acción.

**Invariantes:** una acción tiene a lo sumo una reprogramación en estado pendiente (RN-ACR-SA-13); el solicitante no evalúa su propia solicitud (RN-ACR-SA-14).

**Ciclo de vida:**

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | (ninguno) | pending | Solicitud enviada | RN-ACR-SA-13 |
| 2 | pending | approved | El Coordinador ACR aprueba con la nueva fecha | RN-ACR-SA-14 |
| 2 | pending | rejected | El Coordinador ACR rechaza | RN-ACR-SA-14 |
| 2 | pending | cancelled | La acción se completa mientras la solicitud está pendiente | RN-ACR-SA-15 |

Estados terminales: approved, rejected y cancelled.

**Operaciones clave:** solicitar, evaluar.

### 3.2.3 Objetos de valor

| Objeto de valor | Atributos | Regla |
|---|---|---|
| Fecha compromiso | Fecha vigente, fecha original | La original se conserva (RN-ACR-SA-14) |
| Nivel de revisión | Nombre, posición | Depende del origen (RN-ACR-SA-07) |
| Estado de plazo de la acción | Texto calculado | Ver RN-ACR-SA-18 |
| Indicadores del plan | Avance, adherencia, pendientes vencidas, retraso acumulado | Se calculan, no se almacenan (RN-ACR-SA-16 a RN-ACR-SA-20) |

### 3.2.4 Reglas de negocio del dominio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-ACR-SA-01 | El progreso de una acción se deriva de sus evidencias con esta prioridad: Plan por aprobar (el expediente no tiene plan aprobado); Evidencia observada (alguna evidencia Observada); Pendiente de envío (alguna En preparación); En revisión (alguna Pendiente de revisión); Completada (hay evidencias y todas Aprobadas); en otro caso, Pendiente de evidencia. En la primera carga con envío directo desde Mis pendientes, al confirmarse todos los archivos la acción pasa de Pendiente de evidencia a En revisión sin pasar por Pendiente de envío. | Cálculo | HTML V14; [DEF. ANALISTA 16/12/2026]; D-92 | Firme |
| RN-ACR-SA-02 | Una acción se completa solo cuando tiene al menos una evidencia y todas sus evidencias están Aprobadas. El estado de la acción es En proceso hasta entonces y Finalizado al completarse. | Cálculo | HTML V14; EVENTSTORMING #08 | Firme |
| RN-ACR-SA-03 | Las evidencias tienen cuatro estados: En preparación, Pendiente de revisión, Observada y Aprobada. | Política | HTML V14 | Firme |
| RN-ACR-SA-04 | Carga, envía y subsana evidencias solo el Responsable de la acción asignado, cuando el expediente está En ejecución y la acción no está Completada. El Responsable del ACR puede cumplir este rol cuando se le asigna una acción. | Validación | HTML V14; BITÁCORA FL-02 | Firme |
| RN-ACR-SA-05 | Para cargar una evidencia se requieren la acción, la descripción (máximo 1000 caracteres) y al menos un archivo ("Completa la descripción y selecciona al menos un archivo."). Cada archivo genera una evidencia con la descripción completa. Si se carga un archivo, el título coincide con la descripción. Si se cargan varios, el título agrega un espacio y el sufijo (n), numerado desde 1 según el orden de la carga, sin recortar la descripción. El título generado admite hasta 1004 caracteres y la descripción conserva su límite de 1000. La evidencia queda En preparación, o Pendiente de revisión si se elige guardar y enviar. | Validación | HTML V14; D-87 [DEF. ANALISTA 16/12/2026] | Firme |
| RN-ACR-SA-06 | Desde la pestaña Evidencias se confirma el envío individual de una evidencia En preparación. El servidor verifica la autorización y el estado antes de registrar la fecha de envío y pasar esa evidencia a Pendiente de revisión en el primer nivel del origen (RN-ACR-SA-07). No cambia el estado de otras evidencias. El progreso se recalcula según RN-ACR-SA-01; una observación vigente conserva prioridad. Enviar no equivale a aprobar ni cierra la carga. El envío directo al cargar desde Mis pendientes se mantiene según RN-ACR-SA-23. | Política | HTML V14; EVENTSTORMING #06; DEF. ANALISTA 04/12/2026; D-88 [DEF. ANALISTA 16/12/2026] | Firme |
| RN-ACR-SA-07 | Niveles de revisión por origen: SIGTASA SSOMA, dos niveles (Local y Corporativa), tanto en eventos de Seguridad como de Medio Ambiente; SIGTASA Calidad, dos niveles (Local y Corporativa); SIGTASA Auditorías, dos niveles (Local y Corporativa); SHO, un nivel (Higiene Ocupacional). Todo origen activo tiene al menos un nivel de revisión. Cada nivel lo revisa el perfil Coordinador evaluador de ese nivel; en SHO es Coordinador evaluador · Higiene Ocupacional, que la persona que coordina SHO puede tener asignado junto al de Coordinador ACR (RN-ACR-31). | Política | HTML V14; BITÁCORA AUD-04, CAL-02; DEF. ANALISTA 04/12/2026 | Firme |
| RN-ACR-SA-08 | Un evaluador aprueba la evidencia en su nivel. La aprobación pasa la evidencia al nivel siguiente; la aprobación del último nivel la deja Aprobada. Cuando todas las evidencias de la acción están Aprobadas, la acción queda Completada. | Política | HTML V14; EVENTSTORMING #07 | Firme |
| RN-ACR-SA-09 | Revisa una evidencia solo el Coordinador evaluador del nivel actual, con el expediente En ejecución y la evidencia Pendiente de revisión, y nunca la evidencia de una acción cuyo responsable es el propio evaluador. | Validación | HTML V14 | Firme |
| RN-ACR-SA-10 | Observar una evidencia exige un motivo de hasta 600 caracteres ("Escribe el motivo de la observación."). La evidencia queda Observada, vuelve al responsable de esa acción y no reinicia el análisis completo. El historial registra "Evidencia observada · <nivel>". | Validación | HTML V14; BITÁCORA FL-03 | Firme |
| RN-ACR-SA-11 | Subsanar exige un archivo corregido y una descripción; genera la versión siguiente, que vuelve al primer nivel, y conserva las versiones anteriores. El sistema informa "Nueva versión enviada a revisión <nivel>". | Validación | HTML V14; EVENTSTORMING #07 | Firme |
| RN-ACR-SA-12 | Después del envío no se modifican el archivo ni la descripción de la versión. Una aprobación intermedia mantiene la versión vigente Pendiente de revisión; una observación la deja Observada y solo la aprobación del último nivel la deja Aprobada. El estado de la evidencia es el de su última versión. La subsanación crea otra versión sin alterar las anteriores. Las decisiones registradas no se modifican. | Política | HTML V14; D-82 [DEF. ANALISTA 16/12/2026] | Firme |
| RN-ACR-SA-13 | Solo el Responsable de la acción solicita reprogramación de una acción no completada, con el expediente En ejecución. La fecha propuesta es posterior a la vigente y el motivo es obligatorio ("Indica una fecha posterior y el sustento."). El archivo de sustento es opcional. Una acción tiene a lo sumo una solicitud pendiente. | Validación | HTML V14; BITÁCORA FL-04 | Firme |
| RN-ACR-SA-14 | El Coordinador ACR del origen evalúa la solicitud con el expediente En ejecución. El solicitante puede consultar su solicitud pero no ve "Evaluar reprogramación", aunque tenga el perfil de coordinador. El servidor comprueba la identidad de la persona al abrir y al registrar una evaluación y rechaza el intento sobre su propia solicitud con "No puedes evaluar tu propia solicitud.". La decisión (Aprobar o Rechazar) exige comentario ("Registra el sustento de la decisión."). Al aprobar se indica una nueva fecha posterior a la vigente ("Indica una nueva fecha posterior a la vigente."); la fecha vigente cambia y la original se conserva. Solo en SIGTASA Calidad la nueva fecha no supera la fecha de eficacia vigente: si la reprogramación requiere una fecha posterior, el Coordinador ACR de Calidad ajusta antes la programación de eficacia (RN-ACR-25) y luego aprueba; ese ajuste no modifica automáticamente las fechas compromiso. Para SIGTASA Auditorías, ACR no solicita, consulta ni aplica la fecha de eficacia del origen. Una solicitud pendiente no cambia la fecha compromiso vigente ni la de eficacia, y se conservan las fechas originales y las aprobadas. | Validación | HTML V14; BITÁCORA FL-04, CAL-05; DECISIONES D-65 y D-66 | Firme |
| RN-ACR-SA-15 | Si la acción se completa mientras tiene una solicitud pendiente, la solicitud pasa a cancelled y se guarda en el historial de reprogramaciones. | Política | HTML V14 | Firme |
| RN-ACR-SA-16 | Avance del plan: acciones Completadas dividido por el total de acciones, expresado como porcentaje entero redondeado. No aplica si el plan no está aprobado o no tiene acciones. Con una de dos acciones completadas el avance es 50 % y el expediente sigue abierto. | Cálculo | HTML V14; EVENTSTORMING Consulta de avance; BITÁCORA FL-05 | Firme |
| RN-ACR-SA-17 | La fecha de cumplimiento de una acción Completada es la fecha de envío más reciente entre sus evidencias, siempre que todas la tengan. La fecha compromiso vence al terminar el día, con corte diario en la hora de Lima. La fecha de cumplimiento corresponde a la última presentación de evidencia requerida que finalmente obtiene las aprobaciones; una acción observada o pendiente de aprobación no se considera completada. Una solicitud de reprogramación pendiente no cambia la fecha compromiso vigente y la fecha original se conserva. | Cálculo | HTML V14; DEF. ANALISTA 04/12/2026 | Nuevo NOVA |
| RN-ACR-SA-18 | Estado de plazo de la acción: No aplica (plan sin aprobar o sin fecha); Completada en plazo (cumplimiento igual o anterior al compromiso); Completada fuera de plazo; Sin fecha de cumplimiento; Vencida (compromiso anterior al corte y no completada); Vence hoy; Dentro del plazo. | Cálculo | HTML V14 | Nuevo NOVA |
| RN-ACR-SA-19 | Todas las acciones del plan aprobado tienen fecha compromiso. Una acción cumple en plazo cuando su fecha efectiva de cumplimiento (RN-ACR-SA-17) es igual o anterior a su fecha compromiso vigente. La adherencia divide las acciones cumplidas en plazo entre las acciones evaluadas, multiplica por 100 y redondea al entero más cercano. **Expediente abierto:** evalúa solo las acciones con fecha compromiso anterior al corte de Lima. Una acción vencida y no completada entra en el denominador, pero no en el numerador. No aplica si no hay acciones exigibles al corte o si alguna acción exigible Completada no tiene fecha efectiva de cumplimiento. **Expediente Cerrado:** evalúa todas las acciones del plan aprobado, incluso las que tienen compromiso igual o posterior al corte. No aplica si el plan no tiene acciones o si alguna no tiene fecha compromiso vigente o fecha efectiva de cumplimiento. Sin plan aprobado, la adherencia no aplica en ningún estado. Un expediente abierto con diez acciones —tres cumplidas en plazo, una fuera de plazo, una pendiente vencida y cinco con compromiso futuro— tiene avance de 40 % y adherencia de 60 % (3 de 5). | Cálculo | HTML V14; BITÁCORA FL-05; DEF. ANALISTA 03/12/2026 y 04/12/2026; [DEF. ANALISTA 15/12/2026]; DECISIÓN D-74 | Nuevo NOVA |
| RN-ACR-SA-20 | Retraso de una acción: días calendario entre la fecha compromiso vigente y la fecha de cumplimiento (o el corte si no está completada); nunca es negativo. Vale 0 y no se muestra si la acción se cumplió en la fecha compromiso o antes, o si no está completada y su compromiso es igual o posterior al corte; queda sin calcular, sin mostrarse y sin sumar, si está Completada y no tiene fecha de cumplimiento o si el plan no está aprobado. El retraso acumulado suma solo los retrasos mayores que 0, y la tarjeta muestra además el mayor retraso y el número de acciones con retraso; no modifica la adherencia ni el estado de la acción. La reprogramación no borra el incumplimiento histórico porque la fecha original se conserva. | Cálculo | HTML V14; BITÁCORA FL-05 | Nuevo NOVA |
| RN-ACR-SA-21 | Al aprobar el plan de un expediente de SHO se genera un control por acción con el identificador `CTRL-<código ACR>-<n.º de acción>`. La evidencia queda asociada al control. | Política | HTML V14; BITÁCORA SHO-03 | Firme |
| RN-ACR-SA-22 | Mientras el expediente está En elaboración u Observado, el Responsable del ACR agrega, edita y retira acciones. Después de la aprobación el plan no se edita; los cambios de fecha van por reprogramación. | Validación | HTML V14 | Firme |
| RN-ACR-SA-23 | Mis pendientes del Responsable de acción lista las acciones asignadas, con filtro por origen y por vista (En seguimiento, Completadas o Todas las acciones). Para el Coordinador evaluador se llama Evidencias por revisar y lista las evidencias de su nivel. Los tres contadores son informativos, no aplican filtros y se calculan sobre los registros accesibles antes de filtrar la tabla. Para el Responsable de acción cuentan las acciones asignadas no completadas, los orígenes distintos con alguna de esas acciones y las acciones asignadas completadas. Para el evaluador cuentan las evidencias pendientes que puede revisar en su nivel, los orígenes distintos y los expedientes distintos con alguna de esas evidencias. Cada fila lleva un botón principal y botones secundarios según el progreso de la acción: Pendiente de evidencia, "Cargar evidencia", que abre el diálogo con envío directo ("Guardar y enviar a revisión") y solo si el actor puede gestionar la acción; Evidencia observada, "Subsanar evidencia"; Pendiente de envío, En revisión y Completada, "Ver seguimiento", que abre el expediente en la pestaña Evidencias filtrada por la acción; las acciones de un plan sin aprobar no se listan ni se cuentan. "Solicitar reprogramación" aparece solo si el actor puede gestionar la acción (expediente En ejecución, acción asignada a él y no Completada) y "Ver ACR" siempre. Un evaluador ve en cada fila "Revisar evidencia" y "Ver ACR", sin reprogramación. El envío de una evidencia En preparación se hace desde la pestaña Evidencias (RN-ACR-SA-06), no desde la fila. | Política | HTML V14; DECISIÓN D-63 | Firme |
| RN-ACR-SA-24 | La exportación a Excel contiene una única hoja con una fila por expediente que cumple todos los filtros vigentes (sin limitar a la página visible), con las 23 columnas Código ACR, Caso, Sistema de origen, Referencia de origen, Unidad operativa, Área, Responsable ACR, Estado, Avance (%), Adherencia (%), Gatillado, Primera asignación, Última asignación, Vencimiento ACR, Primer envío, Fecha de cierre, Cumplimiento del plazo de presentación, Enfoque, Total de acciones del plan aprobado, Acciones completadas, Acciones exigibles al corte, Acciones exigibles cumplidas en plazo y Acciones exigibles al corte completadas sin fecha efectiva de cumplimiento. La configuración de columnas de la bandeja no altera las 23 columnas del archivo. Los cinco recuentos son numéricos y se calculan al momento de la exportación sobre el plan completo de cada expediente visible. Los tres recuentos de acciones exigibles solo consideran compromisos vigentes anteriores al corte de Lima (RN-ACR-SA-19) y sirven para reproducir la adherencia consolidada (RN-ACR-SA-27), no la adherencia final de la fila. Adherencia (%) coincide con la Bandeja: al corte en abiertos y final en Cerrados. Si no hay plan aprobado los recuentos son cero y los porcentajes No aplica. El enfoque nulo se muestra como Sin enfoque informado. | Política | HTML V14; DEF. ANALISTA 03/12/2026; D-47; D-84 [DEF. ANALISTA 16/12/2026] | Firme |
| RN-ACR-SA-25 | Cuando una acción pasa a Completada, BC02 informa el evento Acción completada a BC01, que evalúa el cierre del expediente (RN-ACR-26). | Política | EVENTSTORMING Relación entre contextos | Firme |
| RN-ACR-SA-26 | La fecha de inicio de una acción es obligatoria en SHO y opcional en los demás orígenes. Si una acción de un origen distinto de SHO no tiene fecha de inicio, el sistema la completa con la fecha local de Lima en que ACR recibió la primera carga de evidencia que se guarda íntegra. La fecha solo se registra al confirmar todos los archivos; un fallo definitivo no fija el inicio, y la fecha de confirmación o aprobación no sustituye la de recepción; si ya tiene fecha de inicio, no cambia. Si la primera carga es posterior al compromiso, se permite cargar la evidencia, se registra el inicio en esa fecha y se conserva la fecha compromiso para medir el atraso. Mientras no tenga fecha de inicio, el plan muestra "—". | Política | DEF. ANALISTA 03/12/2026; DECISIÓN D-61; [DEF. ANALISTA 16/12/2026]; D-93 | Nuevo NOVA |
| RN-ACR-SA-27 | Los cuatro indicadores informativos se calculan sin metas numéricas por origen y en conjunto, sobre los expedientes visibles que cumplen los filtros de consulta, incluido el rango de fecha de gatillado (RN-ACR-33), con corte al momento de la consulta en la hora de Lima. También permiten segmentar por enfoque. Presentados en plazo: expedientes Presentado en plazo dividido por los que tienen primer envío o están Vencido. Avance consolidado: acciones Completadas dividido por todas las acciones de expedientes con plan aprobado. Adherencia consolidada: acciones exigibles al corte cumplidas en plazo dividido por acciones exigibles al corte, con el mismo criterio temporal para todos los expedientes, incluso los Cerrados. Tiempo hasta el cierre: promedio de días calendario entre la fecha de gatillado y la fecha de cierre de los expedientes Cerrados. Porcentaje de acciones con evidencia aprobada: acciones Completadas dividido por todas las acciones de expedientes con plan aprobado, que coincide con el avance consolidado. Se obtienen de la vista `vw_indicadores_origen` y se pueden reproducir en Excel con las 23 columnas de detalle (RN-ACR-SA-24). Los porcentajes consolidados se calculan sumando numeradores y denominadores, no promediando porcentajes de expedientes. Cuando el denominador es cero el indicador es No aplica. La adherencia consolidada tampoco aplica si la suma de acciones exigibles al corte completadas sin fecha efectiva de cumplimiento es mayor que cero. La omisión de la fecha efectiva no elimina el compromiso obligatorio de la acción (RN-ACR-SA-19). | Cálculo | ACR-IC Q3, Q10; DEF. ANALISTA 03/12/2026; D-47; D-84 [DEF. ANALISTA 16/12/2026] | Nuevo NOVA |
| RN-ACR-SA-28 | Todo archivo cargado en ACR, incluida la subsanación, el sustento de reprogramación y los documentos del análisis, respeta el tamaño por archivo (P-04) y los formatos (P-06). Cada acción admite hasta cinco evidencias distintas (P-23), acumuladas entre todas sus cargas y sin distinguir su estado. Cada archivo nuevo crea una evidencia; el archivo corregido crea una versión de la misma evidencia, conserva el anterior consultable y no consume otro cupo. En documentos del análisis, P-05 admite hasta cinco archivos nuevos por guardado, sumando los documentos de validación y complementarios, sin contar los adjuntos previamente guardados. Si la cantidad, el formato o el tamaño no cumplen, se rechaza la carga completa: no se crean evidencias, versiones, solicitudes ni documentos y se conserva lo ingresado; en el análisis no se guarda hasta corregir la selección. Los motivos se muestran según el Anexo D. Se valida primero la descripción y la selección cuando sean obligatorias, después la cantidad, el formato y el tamaño. El servidor aplica las mismas validaciones y no permite exceder el cupo con cargas simultáneas. Se admite un archivo exactamente en el límite. | Validación | P-04, P-05, P-06, P-23; [DEF. ANALISTA 16/12/2026]; D-77; [DEF. ANALISTA 16/12/2026]; D-97 | Nuevo NOVA |
| RN-ACR-SA-29 | No se admite adjuntar en ACR archivos que contengan información sensible. El usuario debe verificar el contenido antes de cargarlo; no se exige detección automática. ACR no requiere cifrado adicional por archivo. Esta regla no desactiva el cifrado en tránsito ni los controles del Repositorio Digital y no cambia el tratamiento de los datos personales o sensibles estructurados (B-33). | Política | [DEF. ANALISTA 16/12/2026]; D-77 | Nuevo NOVA |

**Acceso a subsanación desde Mis pendientes (RN-ACR-SA-23).** Al pulsar «Subsanar evidencia», si hay una sola evidencia Observada de la acción, se abre directamente su diálogo. Si hay varias, se abre la pestaña Evidencias filtrada por esa acción y el estado Observada, sin abrir ningún diálogo hasta que el responsable seleccione «Subsanar» en una fila. D-85 [DEF. ANALISTA 16/12/2026]

**Confirmación de la carga de archivos (RN-ACR-SA-28).** La recepción en cola no equivale a guardado. Para evidencias y documentos del análisis, ACR solo registra la carga cuando se confirman todos sus archivos y se mantiene el cupo aplicable. Si hay un fallo definitivo, no registra archivos nuevos ni modifica el cupo; los archivos anteriores conservan sus asociaciones. D-86 [DEF. ANALISTA 16/12/2026]

**Acceso al archivo durante la evaluación (RN-ACR-SA-09 y RN-ACR-SA-14).** El evaluador habilitado puede previsualizar documentos PDF o DOCX e imágenes PNG o JPG, o descargar XLSX, conforme a la sección 8.4. Consultar el archivo no modifica la evidencia ni la solicitud. D-89 [DEF. ANALISTA 16/12/2026]

### 3.2.5 Eventos del dominio

| Evento | Qué lo dispara | Consumidores | Consecuencia | Payload conceptual |
|---|---|---|---|---|
| Plan habilitado para ejecución | Aprobación del plan | BC02, EXT04 | Las acciones pasan a Pendiente de evidencia; en SHO se generan controles | Código ACR, acciones, responsables |
| Evidencia presentada | Envío de evidencia | BC02, EXT04 | La evidencia queda Pendiente de revisión | Código ACR, acción, evidencia, versión |
| Evidencia observada | Observación | BC02, EXT04 | La acción queda con Evidencia observada | Código ACR, evidencia, motivo, nivel |
| Evidencia aprobada | Aprobación en el último nivel | BC02 | La acción puede completarse | Código ACR, acción, evidencia |
| Acción completada | Todas las evidencias aprobadas | BC01 | BC01 evalúa el cierre | Código ACR, acción, fecha de cumplimiento |
| Reprogramación solicitada | Solicitud del responsable | BC02, EXT04 | El coordinador recibe un aviso | Código ACR, acción, fecha propuesta, motivo |
| Reprogramación decidida | Decisión del coordinador | BC02 | Cambia la fecha vigente si se aprueba | Código ACR, acción, decisión, fecha |
