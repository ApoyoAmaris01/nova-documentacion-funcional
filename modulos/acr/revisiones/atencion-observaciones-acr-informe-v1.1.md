# ACR · Registro de atención al informe de observaciones V1.1

**Estado:** borrador de trabajo del Analista Funcional · 28/12/2026.

**Referencia:** informe de observaciones V1.1, emitido el 25/12/2026. La versión del informe no identifica la próxima versión del documento funcional.

**Línea base contrastada:** Documento Funcional V1.0, modelo lógico V3 en DBML, Draw.io y SQL complementario de índices filtrados. La entrega fue documental: no incluyó código, una base desplegada ni integraciones ejecutadas. El modelo lógico V3 fue aprobado por el administrador de base de datos el 22/12/2026. Este registro no sustituye esa aprobación ni autoriza cambios en el modelo.

## Cómo usar este registro

- **Funcional:** alinear la especificación con decisiones vigentes, aclarar resultados observables y definir criterios de aceptación. No reabrir acuerdos sin una contradicción demostrada.
- **Negocio:** ratificar cambios en quién puede actuar, en las condiciones de cierre, en los plazos o indicadores y en el alcance acordado. Hasta entonces, no tratar la propuesta como requisito.
- **Técnico:** Arquitectura, desarrollo, Seguridad NOVA o el administrador de base de datos definen los mecanismos y controles de su competencia; Aseguramiento de Calidad verifica el comportamiento. Cuando corresponda, el responsable del origen o del Repositorio Digital valida su parte del contrato.
- **Evidencia:** si la entrega ya cubre parte del hallazgo, citar el artefacto y separar lo demostrado de lo que aún falta comprobar. Responder no equivale a cerrar.

Todas las filas comienzan **en revisión**. Las propuestas no son decisiones confirmadas hasta que el Analista Funcional, quien decide por Negocio en esta revisión, las ratifica. Al resolver cada punto, registrar el identificador ACR-AUD, la decisión o respuesta, quién la validó, la fecha, la referencia exacta a la versión y sección, y la evidencia de verificación. Al aplicar los cambios en bloque, registrar las decisiones nuevas en `decisiones.md`. Conservar la severidad original del informe.

## Matriz inicial de tratamiento

| Hallazgo | Severidad original | Lectura y tratamiento propuesto | Quién define o valida |
|---|---|---|---|
| ACR-AUD-01 | Crítica | **Precisión funcional ratificada el 28/12/2026.** RNF-ACR-25 ya exige que los cambios de circuito apliquen solo a expedientes nuevos. Incorporar el criterio acordado en la siguiente versión. El diseño de persistencia sigue pendiente. | Analista Funcional ratificó; Arquitectura y administrador de base de datos deben definir el diseño. |
| ACR-AUD-02 | Crítica | **Precisión funcional ratificada el 28/12/2026.** Aprobar o devolver solo afecta al envío revisado. Si fue reemplazado, rechazar la confirmación, dejar intacto el envío vigente e indicar que debe revisarse de nuevo. | Analista Funcional ratificó; Arquitectura define el control y Aseguramiento de Calidad verifica. |
| ACR-AUD-03 | Crítica | **Precisión funcional ratificada el 28/12/2026.** La decisión solo aplica a la versión y al nivel revisados. Si cambia cualquiera, rechazar la confirmación, dejar intacta la revisión vigente e indicar que debe abrirse de nuevo. | Analista Funcional ratificó; Arquitectura define el control y Aseguramiento de Calidad verifica. |
| ACR-AUD-04 | Alta | **Precisión funcional ratificada el 28/12/2026.** Con las últimas acciones completadas simultáneamente, el expediente queda Cerrado una sola vez y, cuando corresponda, se genera un único hito de retorno. | Analista Funcional ratificó; Arquitectura define el control y Aseguramiento de Calidad verifica. |
| ACR-AUD-05 | Alta | **Decisión de negocio ratificada el 28/12/2026.** Se puede evaluar la evidencia registrada, pero la acción no se completa mientras tenga otra carga pendiente de confirmación. | Analista Funcional ratificó; Arquitectura y Repositorio Digital definen confirmación, resolución sin respuesta y conciliación. |
| ACR-AUD-06 | Media | **Decisión de negocio ratificada el 28/12/2026.** Si la fecha de inicio está vacía, la primera carga confirmada íntegramente la fija con su propia fecha de recepción en Lima, sin esperar cargas anteriores ni modificar después la fecha. | Analista Funcional ratificó; Arquitectura garantiza que se registre una sola vez y Aseguramiento de Calidad verifica. |
| ACR-AUD-07 | Alta | **Precisión funcional ratificada el 28/12/2026.** En Calidad, si la fecha de compromiso que se intenta aprobar supera la fecha de eficacia vigente, se bloquea la aprobación, se informa el motivo y la solicitud queda pendiente sin modificar el compromiso. | Analista Funcional ratificó; Arquitectura garantiza la consistencia de ambas operaciones y Aseguramiento de Calidad verifica. |
| ACR-AUD-08 | Alta | **Precisión funcional ratificada el 28/12/2026.** Si se registra primero una decisión válida, se conserva. Si la acción se completa primero, se cancela la solicitud pendiente y se bloquea cualquier decisión posterior sin modificar el compromiso. | Analista Funcional ratificó; Arquitectura define el control y Aseguramiento de Calidad verifica. |
| ACR-AUD-09 | Alta | **Corrección documental ratificada el 28/12/2026.** Alinear CU-CD-ACR-02 y RNF-ACR-05: en Calidad, sin designación válida o sin aprobación guardada no se habilita la ejecución ni se genera el hito. | Analista Funcional ratificó; Arquitectura define el control contra guardados parciales. |
| ACR-AUD-10 | Alta | **Criterio funcional ratificado el 28/12/2026.** Para las no conformidades de Calidad y Auditorías que se derivan sin responsable, el expediente nace Pendiente de asignación. La asignación o reasignación válida de un lado se refleja en el otro sin duplicar registros ni avisos. La actualización desde Auditorías queda sujeta a homologación; la precedencia de cambios distintos que se cruzan sigue abierta. | Analista Funcional ratificó; responsables de origen y Arquitectura acuerdan el contrato y el tratamiento de cambios cruzados o atrasados. |
| ACR-AUD-11 | Alta | **Criterio funcional ratificado el 28/12/2026.** Si un emisor autorizado reenvía un gatillador con origen y referencia válidos que ACR ya procesó, ACR confirma el procesamiento previo sin crear ni modificar el expediente ni repetir las validaciones de un alta nueva. | Analista Funcional ratificó; Arquitectura y responsables de origen homologan la respuesta. |
| ACR-AUD-12 | Alta | **Aclaración funcional ratificada el 28/12/2026.** El Responsable del ACR y el Responsable de acción son roles operativos derivados de la asignación. No se exige un permiso previo de responsable ni se concede acceso general. | Analista Funcional ratificó; Seguridad NOVA y Arquitectura validan cómo aplicar el alcance. |
| ACR-AUD-13 | Alta | **Decisión de negocio ratificada el 28/12/2026.** Durante la ejecución, el Coordinador ACR del origen puede sustituir al responsable de una acción no completada si este perdió acceso, con motivo e historial y sin habilitar la edición general del plan. | Analista Funcional ratificó; Seguridad NOVA define cómo verificar la pérdida de acceso. |
| ACR-AUD-14 | Alta | **Decisión de negocio ratificada el 28/12/2026.** ACR cierra al completarse las acciones aunque el verificador de Calidad ya no esté habilitado. Conserva la última designación como antecedente e indica a Calidad que requiere ajuste. | Analista Funcional ratificó; Calidad y Arquitectura homologan la comunicación. |
| ACR-AUD-15 | Alta | **Corrección documental ratificada el 28/12/2026.** Alinear A.2.1 y sus ejemplos con A.2 y D-100: Calidad envía `unidad_operativa_id` como entero de 64 bits. ACR conserva internamente el nombre histórico. `area_responsable` y el modelo aprobado no cambian. | Analista Funcional ratificó; Calidad verifica el mapeo al homologar. |
| ACR-AUD-16 | Media | **Corrección documental ratificada el 28/12/2026.** Alinear las clasificaciones de Auditorías con B-12 y D-102: Crítica y Seria no aplican a BASC, ISO 9001 ni ISO 45001. Auditorías decide qué deriva; ACR conserva la clasificación recibida. No se agregan filtros ni se cambia Calidad. | Analista Funcional ratificó; Auditorías verifica la correspondencia al homologar. |
| ACR-AUD-17 | Alta | **Decisión de presentación ratificada el 28/12/2026.** El avance del plan muestra como máximo 99 % mientras quede alguna acción incompleta; solo muestra 100 % cuando todas están Completadas. El cierre sigue dependiendo del conteo exacto, no del porcentaje. | Analista Funcional ratificó; Aseguramiento de Calidad verifica. |
| ACR-AUD-18 | Alta | **Decisión de negocio ratificada el 28/12/2026.** Medir el tiempo hasta cierre en días calendario desde la fecha de Lima en que ACR recibió el gatillador que creó el expediente. La fecha base ajustada de Calidad sigue aplicándose al cálculo del plazo de presentación. | Analista Funcional ratificó; Arquitectura y Calidad homologan el tratamiento de la marca externa. |
| ACR-AUD-19 | Media | **Criterio funcional ratificado el 28/12/2026.** P-07 es fijo: el vencimiento comienza a las 00:00 del día siguiente a la fecha límite, en Lima. Soporte no lo modifica. El corte de las 17:00 de Calidad mantiene su función. | Analista Funcional ratificó; Arquitectura implementa y Aseguramiento de Calidad verifica el límite. |
| ACR-AUD-20 | Alta | **Corrección documental ratificada el 28/12/2026.** Alinear la sección 7.2.3 con el capítulo 6 y el DBML V3: las referencias a usuarios de Seguridad NOVA usan `bigint`, no `int`. | Analista Funcional ratificó; Arquitectura y Seguridad NOVA verifican su representación en los intercambios. |
| ACR-AUD-21 | Media | **Corrección documental ratificada el 28/12/2026.** Alinear RNF-ACR-22 y su prueba con el capítulo 6: los históricos de solo inserción registran creación; las tablas modificables registran también modificación cuando corresponde. | Analista Funcional ratificó; administrador de base de datos y Aseguramiento de Calidad verifican. |
| ACR-AUD-22 | Media | **Criterio funcional ratificado el 28/12/2026.** Excel conserva los campos de texto como texto literal y los números y fechas con su tipo correspondiente. No cambian las columnas, los filtros ni la visibilidad. | Analista Funcional ratificó; Arquitectura define la generación y Aseguramiento de Calidad verifica. |
| ACR-AUD-23 | Media | **Criterio funcional ratificado el 28/12/2026.** El Responsable de acción conserva la vista del plan y del historial general, sin acceso al detalle de evidencias de acciones que no tiene asignadas. | Analista Funcional ratificó; Seguridad NOVA y Arquitectura validan el control. |
| ACR-AUD-24 | Media | **Respuesta ratificada el 28/12/2026.** PA-01 a PA-03 existen en `pendientes.md`, sección «Prioridad alta». Según D-90, no bloquean la implementación de ACR: se atienden después y antes de activar la conexión real de cada origen. | Analista Funcional ratificó; los responsables de origen validan su homologación en el hito correspondiente. |
| ACR-AUD-25 | Alta | **Derivación técnica ratificada el 28/12/2026.** Se mantiene RNF-ACR-33 sin cambios. Queda por definir la prueba de crecimiento hasta diez veces el volumen de referencia y qué dimensiones y umbrales se verificarán. | Arquitectura y Aseguramiento de Calidad diseñan la prueba; el Analista Funcional decide si se propone cambiar el objetivo. |
| ACR-AUD-26 | Media | **Criterio funcional ratificado el 28/12/2026.** Se mantienen los valores vigentes. Los ajustes solo se aplican si respetan la capacidad del modelo y las reglas aprobadas; si no, se conserva la configuración anterior sin truncar datos. | Analista Funcional ratificó; Arquitectura y administrador de base de datos definen los rangos seguros. |
| ACR-AUD-27 | Alta | **Precisión funcional ratificada el 28/12/2026.** Toda evidencia Pendiente de revisión debe tener un nivel vigente y válido en el circuito de su expediente. Fuera de ese estado no tiene nivel actual. | Analista Funcional ratificó; Arquitectura y administrador de base de datos definen el control según ACR-AUD-01. |
| ACR-AUD-28 | Alta | **Criterio transversal ratificado el 28/12/2026.** Al guardar, enviar o confirmar una decisión basada en una vista previa, ACR verifica que la información relevante siga vigente. Si cambió, no aplica la operación, conserva lo ya registrado y pide actualizar la vista antes de volver a intentar. | Analista Funcional ratificó; Arquitectura define el control y Aseguramiento de Calidad verifica. |
| ACR-AUD-29 | Media | **Corrección documental ratificada el 28/12/2026.** Las fechas de negocio sin hora representan el día calendario de Lima y no se convierten de zona. Las marcas con fecha y hora se guardan en UTC y se convierten a Lima para mostrarlas o aplicar los cortes que correspondan. | Analista Funcional ratificó; Arquitectura valida el tratamiento. |
| ACR-AUD-30 | Media | **Corrección documental ratificada el 28/12/2026.** El cierre en ACR habilita la entrega del resultado si el destino la requiere según el contrato; no confirma su recepción. La simulación o un fallo de entrega real no revierten el cierre. | Analista Funcional ratificó; Arquitectura y responsables de origen homologan la confirmación de entrega. |
| ACR-AUD-31 | Media | **Criterio funcional ratificado el 28/12/2026.** Sin una persona autorizada, la tarea sigue pendiente y se hace visible el bloqueo para escalarlo, sin permitir autoaprobación ni autoevaluación. Cuando haya una persona elegible, puede continuar desde el estado vigente. | Analista Funcional ratificó; Seguridad NOVA y Soporte definen el escalamiento. |
| ACR-AUD-32 | Alta | **Respuesta con evidencia ratificada el 28/12/2026.** El SQL ya entregado define ambos índices. Solo se aclara la nota contradictoria del DBML en la siguiente edición controlada; la entrega no acredita ejecución. | Analista Funcional ratificó; administrador de base de datos y Aseguramiento de Calidad verifican el esquema aplicado. |
| ACR-AUD-33 | Baja | **Ajuste documental ratificado el 28/12/2026.** Completar los rótulos de Draw.io y actualizar la nota del DBML para reflejar la aprobación del modelo lógico del 22/12/2026. No cambian las restricciones ni se afirma que el esquema esté desplegado. | Analista Funcional ratificó; control documental y administrador de base de datos verifican la correspondencia. |
| ACR-AUD-34 | Alta | **Respuesta sin cambio funcional ratificada el 28/12/2026.** El origen gatilla y ACR recibe según los contratos entregados. B-95 ya recoge la trazabilidad técnica de rechazos sin expediente y de retornos reales; no es un defecto demostrado del flujo simulado. | Analista Funcional ratificó; Arquitectura y administrador de base de datos definen la trazabilidad técnica para la activación real. |
| ACR-AUD-35 | Alta | **Criterio funcional ratificado el 28/12/2026.** La SAC en Calidad es un espejo de consulta respecto de ACR; no permite operar el plan. Una entrega fuera de orden no genera otra SAC ni bloquea o reabre el cierre en ACR. | Analista Funcional ratificó; Calidad y Arquitectura definen el manejo de entregas fuera de orden. |
| ACR-AUD-36 | Alta | **Derivación técnica ratificada el 28/12/2026.** B-71, B-80 y B-89 ya recogen la homologación del Repositorio Digital. Se mantienen las reglas funcionales, incluida ACR-AUD-05. | Arquitectura y el equipo del Repositorio Digital definen y verifican el contrato antes de activar el almacenamiento real. |
| ACR-AUD-37 | Alta | **Aclaración documental ratificada el 28/12/2026.** El alcance de ACR no contempla datos sensibles ni requiere controles adicionales de confidencialidad. Aclarar B-33 sin cambiar el acceso vigente por perfil ni agregar cifrado. | Analista Funcional incorpora la precisión en la siguiente versión. |
| ACR-AUD-38 | Media | **Criterio funcional ratificado el 28/12/2026.** Mantener solo los retiros ya permitidos, sin borrado físico de registros ni archivos. El retiro de evidencias sigue fuera de esta entrega (B-92). | Analista Funcional incorpora el criterio; Arquitectura y el administrador de base de datos definen el mecanismo y la trazabilidad por entidad, con el Repositorio Digital cuando corresponda. |

## Precisiones y decisiones ratificadas

### ACR-AUD-01 · Circuito de revisión por expediente

- **Validó:** Analista Funcional, 28/12/2026.
- **Alcance:** precisión de RNF-ACR-25, no cambio de regla ni aprobación de un cambio al DBML V3.
- **Criterio de aceptación acordado:** dado un expediente A creado con el circuito vigente de su origen, cuando Soporte cambia los niveles o su orden y se crea un expediente B del mismo origen, A sigue revisando sus evidencias con los niveles y el orden originales, sin perder decisiones ya registradas, y B usa el circuito nuevo.
- **Aplicación en bloque:** incorporar el criterio en el capítulo 8 y alinear RN-ACR-SA-07 y los escenarios de envío y revisión de evidencias que correspondan.
- **Seguimiento:** pendiente de incorporar y verificar. Corresponde a Arquitectura y al administrador de base de datos definir cómo conservar el circuito de cada expediente; aún no se elige un mecanismo ni se modifica el modelo. Verificar con el escenario QA-01 del informe.

### ACR-AUD-02 · Decisión sobre el envío revisado

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio de aceptación acordado:** dado que un coordinador abrió el envío 1 y otro lo devolvió, cuando el responsable presenta el envío 2 y el primer coordinador intenta aprobar o devolver desde la pantalla anterior, ACR rechaza la operación, conserva el envío 2 pendiente de aprobación sin alterarlo e indica que debe revisarlo de nuevo.
- **Aplicación en bloque:** alinear CU-ACR-11, RN-ACR-24, los escenarios de aprobación y devolución y el Anexo D si corresponde definir un literal. No cambian los permisos ni la regla de una decisión por envío.
- **Seguimiento y correo:** precisión pendiente de incorporar y verificar con QA-02 para ambas decisiones. Derivar a Arquitectura el mecanismo que vincula la confirmación con el envío revisado y garantiza su vigencia al decidir.

### ACR-AUD-03 · Decisión sobre la versión y el nivel revisados

- **Validó:** Analista Funcional, 28/12/2026.
- **Contexto operativo informado:** en Calidad, normalmente el nivel Local lo atiende la jefatura de Calidad de la sede o unidad operativa, y el nivel Corporativo, la coordinación de la norma, de SGCI o de Saneamiento. Esto reduce la probabilidad de que una persona intervenga en ambos niveles, pero no excluye otras designaciones. No se incorpora una nueva regla de perfiles ni se modifica la severidad original.
- **Criterio acordado:** si la evidencia cambió de versión o avanzó de nivel desde que se abrió la revisión, ACR rechaza la aprobación u observación, no altera la revisión vigente e indica que debe abrirse de nuevo. Aplica aunque la persona esté autorizada en ambos niveles.
- **Aplicación en bloque y correo:** precisar CU-ACR-15 y sus escenarios, con RN-ACR-SA-09, RN-ACR-SA-12 y RNF-ACR-08 como referencias. Derivar el mecanismo a Arquitectura y verificar ambos supuestos con QA-03 y QA-04. Pendiente de incorporar y verificar.

### ACR-AUD-04 · Cierre con aprobaciones simultáneas

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** si dos aprobaciones completan simultáneamente las dos últimas acciones de un expediente, ACR no lo deja abierto ni registra dos cierres. Registra un único cierre y, cuando corresponda, un único hito de retorno. Un reintento de comunicación no constituye otro hito.
- **Aplicación en bloque y correo:** precisar CU-CD-ACR-03 y su escenario con RN-ACR-SA-25 y RN-ACR-26 como referencias; validar con QA-05. Derivar a Arquitectura la coordinación y la recuperación ante fallos entre contextos. Pendiente de incorporar y verificar.

### ACR-AUD-05 · Carga pendiente al completar una acción

- **Validó:** Analista Funcional, en representación de Negocio, 28/12/2026. Pendiente de incorporar en bloque y verificar.
- **Criterio acordado:** si la evidencia A ya está registrada y una carga distinta B sigue pendiente para la misma acción, A puede evaluarse, pero la acción no se completa hasta que se resuelva B. B no puede evaluarse mientras no esté registrada.
- **Resultado de la carga:** si B se confirma íntegramente, sigue el flujo vigente de envío y revisión; si falla definitivamente, no se incorpora ni consume cupo y ACR vuelve a evaluar si puede completar la acción con las evidencias registradas. No se reabre una acción completada.
- **Seguimiento y correo:** Arquitectura y Repositorio Digital definen cómo resolver la falta de respuesta y conciliar los archivos, sin fijar todavía un plazo (B-71 y B-89). Contrastar con QA-06.

### ACR-AUD-06 · Fecha de inicio con confirmaciones fuera de orden

- **Validó:** Analista Funcional, en representación de Negocio, 28/12/2026.
- **Criterio acordado:** para una acción sin fecha de inicio a la que aplica RN-ACR-SA-26, la primera carga confirmada íntegramente fija el inicio con su fecha de recepción en Lima, no con la fecha de confirmación. No se espera a cargas recibidas antes. Una carga fallida no fija la fecha y ninguna confirmación posterior cambia una fecha ya registrada.
- **Escenario:** A se recibe el lunes y B el martes. Si B se confirma íntegramente primero, la fecha de inicio es el martes, incluso si después se confirma A. Si B falla sin fijar la fecha y A se confirma primero, la fecha de inicio es el lunes.
- **Aplicación en bloque y correo:** precisar RN-ACR-SA-26, CU-ACR-13, la sección 8.4 y los escenarios afectados sin alterar la obligación de informar el inicio en SHO. Arquitectura define cómo impedir que confirmaciones concurrentes reescriban la fecha. Validar con QA-07. Pendiente de incorporar y verificar.

### ACR-AUD-07 · Reprogramación frente a la fecha de eficacia vigente

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** en Calidad, al confirmar una reprogramación, ACR compara la fecha de compromiso que se intenta aprobar con la fecha de eficacia vigente. Si la supera, bloquea la aprobación, informa el motivo y conserva la solicitud Pendiente y el compromiso vigente. Si son iguales, continúa con las demás validaciones. El bloqueo no equivale a rechazar la solicitud.
- **Ajuste de eficacia:** una solicitud pendiente no impide ajustar la eficacia. El ajuste se valida contra el último compromiso vigente, no contra fechas solicitadas que aún no se aprobaron.
- **Aplicación en bloque y correo:** precisar RN-ACR-25, RN-ACR-SA-14, los casos de uso y escenarios afectados. Derivar a Arquitectura el control para que ambas operaciones validen datos vigentes aunque coincidan. Contrastar con QA-08. Pendiente de incorporar y verificar.

### ACR-AUD-08 · Reprogramación al completarse la acción

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** si se registra primero una aprobación o un rechazo válido, esa decisión se conserva; si fue una aprobación, la acción se completa con el compromiso actualizado. Si la acción se completa primero, ACR cancela la solicitud que siga Pendiente, conserva el compromiso vigente y bloquea cualquier aprobación o rechazo posterior de esa solicitud. Se registra un solo resultado definitivo por solicitud.
- **Aplicación en bloque y correo:** precisar los escenarios de CU-ACR-15 y CU-ACR-18 con RN-ACR-SA-14 y RN-ACR-SA-15 como referencia. Derivar a Arquitectura el control para que ambas operaciones no registren resultados incompatibles. Verificar ambos órdenes y la simultaneidad con QA-09. Pendiente de incorporar y verificar.

### ACR-AUD-09 · Aprobación y designación de eficacia en Calidad

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** en Calidad, una designación inválida o un fallo al guardar la aprobación no habilita la ejecución ni genera el hito. Si la aprobación se guarda correctamente con designación válida, se registra el hito de aprobación; eso no exige que el origen ya lo haya recibido. No se agregan estados ni se cambia el flujo de devolución.
- **Aplicación en bloque y correo:** alinear CU-CD-ACR-02 y RNF-ACR-05 con RN-ACR-25, CU-ACR-11 y RN-ACR-IO-21. Derivar a Arquitectura el control para evitar guardados parciales y verificar los casos de aprobación de QA-10. Pendiente de incorporar y verificar.

### ACR-AUD-10 · Reflejo de asignaciones entre ACR y el origen

- **Validó:** Analista Funcional, en representación de Negocio, 28/12/2026.
- **Alcance acordado:** para las no conformidades de SIGTASA Calidad y SIGTASA Auditorías derivadas sin responsable, ACR crea el expediente Pendiente de asignación, según RN-ACR-IO-03. La primera asignación o una reasignación válida realizada en un lado debe reflejarse en el otro, sin reiniciar el plazo ni cambiar la fecha de gatillado.
- **Criterio acordado:** reflejar una asignación no significa reasignar de nuevo. Si una actualización es válida, el estado permite la operación y el responsable ya es el vigente, se confirma sin crear otro registro de asignación, cambiar fechas ni duplicar avisos.
- **Homologación y correo:** el Anexo A.4.2 ya contempla que Calidad comunica cambios a ACR y que consulta el responsable reasignado en ACR. Para Auditorías, la actualización desde el origen amplía el alcance documentado y debe homologarse antes de activar la conexión. Los responsables de origen y Arquitectura deben acordar qué cambio prevalece si llegan cambios distintos fuera de orden o se cruzan con una reasignación en ACR. No se presume que prevalece el último mensaje recibido.
- **Aplicación en bloque:** precisar el Anexo A, CU-ACR-01 y sus escenarios sin presentar la actualización desde Auditorías como un contrato ya homologado. Contrastar con QA-11. Pendiente de incorporar y verificar.

### ACR-AUD-11 · Reenvío de un gatillador ya procesado

- **Validó:** Analista Funcional, 28/12/2026.
- **Dirección del flujo:** el sistema de origen registra el hallazgo y envía el gatillador. ACR lo recibe, crea el expediente y conserva la referencia al hallazgo de origen. No hay vinculación manual desde ACR ni se modifica el hallazgo en el origen.
- **Criterio acordado:** tras validar la autorización del emisor y la identificación por origen y referencia, si ACR ya procesó ese gatillador, confirma el procesamiento previo. No crea otro expediente, no consume otro consecutivo, no modifica el expediente existente y no repite las validaciones propias de un alta nueva. Las referencias nuevas siguen sujetas a todas las validaciones de alta.
- **Escenario:** si la confirmación inicial se pierde y la unidad operativa deja de estar disponible en el maestro antes del reenvío, un emisor autorizado recibe la confirmación del procesamiento previo y el expediente se conserva sin cambios.
- **Aplicación en bloque y correo:** precisar CU-ACR-01, RNF-ACR-13, Anexo A y sus escenarios; verificar con QA-12. Homologar la respuesta con Arquitectura y los responsables de origen, sin fijar todavía el mensaje literal ni el código de respuesta. Pendiente de incorporar y verificar.

### ACR-AUD-12 · Designación operativa del responsable

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** una designación válida habilita al Responsable del ACR a elaborar el expediente asignado y al Responsable de acción a gestionar las evidencias de su acción, solo en los estados y con las operaciones permitidos. No se exige que la persona tenga de antemano un permiso de responsable ni se concede acceso a otros expedientes o acciones por la designación.
- **Controles vigentes:** se mantiene la validación de cuenta habilitada y de autorización de quien asigna. No se modifican las condiciones de autoasignación ni la separación de funciones. La pérdida posterior de acceso se trata en ACR-AUD-13.
- **Aplicación en bloque y correo:** aclarar la diferencia entre roles operativos y permisos de Seguridad NOVA en el capítulo 7 y alinear RN-ACR-02, RN-ACR-31, RN-ACR-IO-03 y los escenarios afectados. Seguridad NOVA y Arquitectura validan cómo limitar las operaciones asignadas. Verificar el supuesto de asignación de QA-13 con el criterio ratificado. Pendiente de incorporar y verificar.

### ACR-AUD-13 · Pérdida de acceso del responsable de una acción

- **Validó:** Analista Funcional, en representación de Negocio, 28/12/2026.
- **Criterio acordado:** si el responsable pierde acceso durante la ejecución y su acción aún no está Completada, el Coordinador ACR del origen puede sustituirlo. Debe registrar el motivo y conservar en el historial al responsable anterior y al nuevo. La acción mantiene su estado, su fecha de compromiso, sus evidencias y las decisiones ya registradas. El nuevo responsable continúa desde el estado vigente. La excepción solo permite cambiar al responsable; no habilita la edición general del plan.
- **Aplicación en bloque y correo:** precisar esta excepción en RN-ACR-SA-04, RN-ACR-SA-22, los permisos y los escenarios afectados. Coordinar con Seguridad NOVA cómo verificar la pérdida de acceso. Verificar el supuesto de pérdida de acceso de QA-13. La falta de evaluadores se trata en ACR-AUD-31. Pendiente de incorporar y verificar.

### ACR-AUD-14 · Verificador de Calidad no habilitado al cierre

- **Validó:** Analista Funcional, en representación de Negocio, 28/12/2026.
- **Criterio acordado:** si al completarse las acciones el verificador designado ya no está habilitado y no se ajustó la designación durante la ejecución, ACR cierra normalmente. Conserva el verificador y la fecha de la última designación como antecedente e indica a Calidad que requiere ajuste, sin presentar al verificador anterior como habilitado. Calidad resuelve el ajuste para continuar con la verificación de eficacia. No se reabre el expediente ni se edita la designación en ACR después del cierre.
- **Aplicación en bloque y correo:** alinear RN-ACR-25, RN-ACR-26, RN-ACR-IO-09, CU-ACR-20, Anexo A y los escenarios afectados. Calidad y Arquitectura acuerdan cómo comunicar la necesidad de ajuste al homologar el retorno; no se fija un campo ni un canal. Pendiente de incorporar y verificar.

### ACR-AUD-15 · Unidad operativa en la entrada de Calidad

- **Validó:** Analista Funcional, 28/12/2026.
- **Corrección acordada:** sustituir `unidad_operativa` como dato de entrada en el Anexo A.2.1 y en los ejemplos de entrada que correspondan por `unidad_operativa_id`, entero de 64 bits, según el Anexo A.2 y D-100. ACR valida el identificador en el maestro y conserva el nombre histórico al registrar el expediente. No cambia `area_responsable`, la consulta en espejo ni el modelo aprobado.
- **Aplicación en bloque y correo:** verificar el contrato de entrada con CA-ACR-01-47 y contrastar el mapeo con Calidad durante la homologación. Pendiente de incorporar y verificar.

### ACR-AUD-16 · Clasificaciones de los hallazgos de Auditorías

- **Validó:** Analista Funcional, 28/12/2026.
- **Corrección acordada:** alinear RN-ACR-IO-13, RN-ACR-IO-19 y la sección 4.3.1 con B-12 y D-102. No Conformidad Crítica y No Conformidad Seria no aplican a BASC, ISO 9001 ni ISO 45001 de Auditorías. Esta precisión no modifica las clasificaciones de Calidad.
- **Alcance y seguimiento:** Auditorías determina qué hallazgos deriva. ACR conserva la clasificación recibida y no la usa como filtro de rechazo. No se modifica el prototipo original. Pendiente de incorporar y verificar.

### ACR-AUD-17 · Avance mostrado y cierre por conteo exacto

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** para un plan aprobado con acciones, se conserva el redondeo del avance a entero, con un máximo de 99 % si falta completar alguna acción. Solo se muestra 100 % cuando todas están Completadas. No cambian la adherencia ni los casos en que el avance no aplica.
- **Escenario:** con 199 de 200 acciones completadas, el avance muestra 99 % y el expediente no cierra; al completar la última, muestra 100 % y aplica el cierre de RN-ACR-26.
- **Aplicación en bloque:** alinear RN-ACR-SA-16, las vistas que muestran el avance del plan, los escenarios y las referencias que confunden el porcentaje mostrado con la condición de cierre. Verificar con QA-15. Pendiente de incorporar y verificar.

### ACR-AUD-18 · Tiempo hasta el cierre y fecha base del plazo

- **Validó:** Analista Funcional, en representación de Negocio, 28/12/2026.
- **Criterio acordado:** para el indicador de expedientes cerrados, calcular los días calendario entre la fecha de recepción en Lima del gatillador que creó el expediente y la fecha de cierre en Lima. Un reenvío no cambia el inicio del indicador. La fecha base de Calidad ajustada por el corte de las 17:00 se mantiene para el cálculo del plazo de presentación, no para medir el tiempo hasta el cierre.
- **Escenario:** si ACR recibe el gatillador y cierra el expediente el mismo lunes, el tiempo hasta el cierre es de cero días, aunque la fecha base del plazo de Calidad sea el martes.
- **Aplicación en bloque y correo:** precisar RN-ACR-SA-27, la vista de indicadores, el detalle de exportación necesario para reproducir el cálculo y sus escenarios. No fijar tolerancias para marcas de origen futuras o inválidas: su tratamiento se acuerda por separado con Arquitectura y Calidad durante la homologación. Pendiente de incorporar y verificar.

### ACR-AUD-19 · Fin del día de vencimiento

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** P-07 fija el límite exclusivo a las 00:00 del día siguiente a la fecha límite, en hora de Lima, sin ajuste por Soporte. Una operación el lunes a las 23:59:59 sigue en plazo si vence ese lunes; desde el martes a las 00:00 ya queda fuera de plazo.
- **Distinción:** en Calidad, las 17:00 inclusive siguen determinando la fecha base del plazo. Ese corte no determina la hora de vencimiento de la fecha límite.
- **Aplicación en bloque:** alinear P-07, RNF-ACR-11, RN-ACR-IO-07, RN-ACR-SA-17 y los escenarios afectados. Contrastar el límite con QA-16. Pendiente de incorporar y verificar.

### ACR-AUD-20 · Tipo del identificador de usuario

- **Validó:** Analista Funcional, 28/12/2026.
- **Corrección acordada:** actualizar la sección 7.2.3 para indicar `bigint` en las referencias a usuarios de Seguridad NOVA, según el capítulo 6, el DBML V3 y la sección 13 del estándar de datos. No cambia el modelo aprobado ni el tipo de los demás identificadores.
- **Aplicación en bloque y correo:** Arquitectura y Seguridad NOVA verifican que no se pierda precisión en los intercambios, sin fijar todavía un formato nuevo. Contrastar con QA-14 usando un identificador que supere el rango de `int`. Pendiente de incorporar y verificar.

### ACR-AUD-21 · Auditoría de históricos

- **Validó:** Analista Funcional, 28/12/2026.
- **Corrección acordada:** distinguir el historial de hechos de negocio, que registra actor y fecha del hecho, de la auditoría técnica de las filas. Los históricos de solo inserción llevan `creado_por` y `creado_el`. Las tablas modificables conservan también los campos de modificación, según el capítulo 6 y B-35. No se modifica el DBML ni se habilita la edición de históricos de solo inserción.
- **Aplicación en bloque:** alinear RNF-ACR-22 y su criterio de verificación con el diccionario vigente. Pendiente de incorporar y verificar.

### ACR-AUD-22 · Texto literal en la exportación a Excel

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** los campos de texto se exportan como texto literal, incluso si empiezan con `=`, `+`, `-` o `@`. No se interpretan como fórmulas ni se altera su valor visible. Los números y fechas conservan el tipo que les corresponde. No cambian las columnas, los filtros ni la visibilidad.
- **Aplicación en bloque y correo:** precisar CU-ACR-03 y su criterio de aceptación; verificar con QA-18. El prototipo ya escribe texto literal; la observación no demuestra un fallo ejecutado. Arquitectura define la generación del archivo. Pendiente de incorporar y verificar.

### ACR-AUD-23 · Visibilidad de evidencias de otras acciones

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** el Responsable de acción puede consultar el historial general del expediente y el avance de las demás acciones, pero no los nombres de archivo, las descripciones, los comentarios de evaluación, los enlaces ni las descargas de evidencias de acciones que no tiene asignadas. El límite aplica en pantalla, impresión y acceso directo al archivo.
- **Aplicación en bloque y correo:** precisar el capítulo 7, CU-ACR-21 y los escenarios afectados. Seguridad NOVA y Arquitectura validan el control de acceso. Verificar con QA-17. Pendiente de incorporar y verificar.

### ACR-AUD-24 · Referencias de homologación por origen

- **Validó:** Analista Funcional, 28/12/2026.
- **Evidencia:** PA-01 (adaptación por origen), PA-02 (homologación de contratos) y PA-03 (validación con los responsables de origen) están en `modulos\acr\pendientes.md`, sección «Prioridad alta». El Anexo A los cita; el registro no formó parte de los cuatro archivos entregados.
- **Alcance acordado:** se implementa primero ACR. Estos pendientes se atienden después, antes de activar la conexión real de cada origen. No bloquean el desarrollo del módulo ni se consideran cerrados.
- **Aplicación en bloque y correo:** precisar en el Anexo A dónde se consultan los pendientes y responder al informe con la referencia y la secuencia de D-90, sin duplicar fichas. Pendiente de incorporar y verificar.

### ACR-AUD-25 · Prueba de escalabilidad

- **Validó:** Analista Funcional, 28/12/2026.
- **Tratamiento acordado:** mantener RNF-ACR-33. Su criterio actual prueba el volumen base, no el crecimiento comprometido. No se asume que expedientes, acciones por responsable y usuarios concurrentes deban crecer diez veces a la vez, ni que el umbral de tres segundos de la bandeja con volumen base aplique automáticamente a la escala mayor.
- **Derivación y correo:** solicitar a Arquitectura y Aseguramiento de Calidad las dimensiones de carga, la combinación de operaciones y los umbrales de aceptación para contrastar el volumen base y el crecimiento esperado. Usar QA-19 como referencia. Si la propuesta modifica el objetivo de negocio, debe volver al Analista Funcional para ratificación. Pendiente de definición técnica y verificación.

### ACR-AUD-26 · Límites configurables y capacidad del modelo

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** mantener los valores vigentes. Si un ajuste de longitud o cupo supera la capacidad del modelo o contradice una regla aprobada, ACR no lo aplica y conserva la configuración anterior. No se truncan datos ni se amplía el esquema automáticamente.
- **Aplicación en bloque y correo:** precisar P-20 a P-23. Arquitectura y el administrador de base de datos definen los rangos compatibles, incluido el espacio necesario para el sufijo del título de evidencia (B-79). Cualquier ampliación que cambie los límites aprobados se tramita como cambio. Verificar con QA-20. Pendiente de incorporar y verificar.

### ACR-AUD-27 · Nivel de una evidencia pendiente de revisión

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** toda evidencia Pendiente de revisión tiene un nivel actual válido en el circuito que conserva su expediente. Fuera de ese estado, el nivel actual queda vacío sin eliminar las decisiones ni los niveles registrados en el historial. Si al enviar o avanzar no se puede determinar un nivel válido, ACR no confirma la transición ni guarda un estado parcial.
- **Aplicación en bloque y correo:** precisar RN-ACR-SA-06, RN-ACR-SA-07, RN-ACR-SA-09 y los escenarios de envío y revisión. Derivar a Arquitectura y al administrador de base de datos el control de integridad junto con ACR-AUD-01, sin modificar ahora el DBML. Verificar con QA-01 y el supuesto de nivel inválido de QA-21. Pendiente de incorporar y verificar.

### ACR-AUD-28 · Validación de vigencia antes de guardar o confirmar

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio transversal acordado:** al confirmar un guardado, envío o decisión basada en información previamente mostrada, ACR verifica que los datos relevantes para esa operación sigan vigentes. Si otra operación ya los modificó, no aplica el cambio ni sobrescribe lo registrado e indica que el expediente cambió y que se debe actualizar la vista y revisar la información vigente antes de volver a confirmar. Esta indicación describe el resultado, no fija un literal de pantalla.
- **Aplicación a casos semejantes:** usar el mismo criterio para el análisis, mapa, causas y acciones en ACR-AUD-28, el envío de propuesta revisado en ACR-AUD-02 y la versión y nivel de evidencia revisados en ACR-AUD-03. No sustituye las reglas específicas de cada operación ni implica rechazar por cambios que no afectan lo que se confirma. Al enviar una propuesta, ACR comprueba además que los datos guardados cumplen las reglas vigentes.
- **Escenario:** con dos pantallas del mismo expediente, si la primera guarda una modificación que afecta lo que la segunda intenta guardar o enviar, ACR conserva lo guardado desde la primera y bloquea la operación desactualizada hasta que se revise la información vigente.
- **Aplicación en bloque y correo:** alinear los casos de uso, escenarios y mensajes afectados, incluido el Anexo D cuando se acuerde el literal. Arquitectura define cómo detectar el cambio y comprobar la vigencia al confirmar sin dejar que se sobrescriban datos. Verificar con QA-02 a QA-04 y el supuesto de edición y envío de QA-21. Pendiente de incorporar y verificar.

### ACR-AUD-29 · Fechas calendario de Lima y marcas en UTC

- **Validó:** Analista Funcional, 28/12/2026.
- **Corrección acordada:** las fechas de negocio sin hora, como compromiso y cierre, representan el día calendario de Lima y no se convierten de zona. Las marcas con fecha y hora, como recepción y auditoría, se guardan en UTC y se convierten a Lima al mostrarlas o aplicar los cortes que correspondan. No cambian el DBML ni los cortes acordados en ACR-AUD-19.
- **Aplicación en bloque:** alinear RT-03, RN-ACR-IO-17 y las convenciones del capítulo 7 con el capítulo 6. Verificar con el supuesto de fechas de QA-14, sin desplazar el día de negocio al convertir un instante cercano a medianoche. Pendiente de incorporar y verificar.

### ACR-AUD-30 · Cierre local y entrega al destino

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** ACR registra el cierre y habilita la entrega del resultado cuando el destino la requiere según el contrato correspondiente. En el alcance simulado, se registra la simulación sin afirmar que el destino recibió el resultado. Al activar la integración real, la entrega solo se confirma según el contrato del destino. Si queda pendiente o falla, el expediente permanece Cerrado.
- **Aplicación en bloque y correo:** precisar las postcondiciones de CU-ACR-20 y alinear los escenarios con RN-ACR-IO-08 y RNF-ACR-14, sin agregar estados al expediente ni cambiar los reintentos vigentes. Arquitectura y los responsables de origen homologan la confirmación de entrega. Pendiente de incorporar y verificar.

### ACR-AUD-31 · Continuidad cuando no hay una persona autorizada

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** si no hay una persona elegible para aprobar una propuesta, evaluar una reprogramación o revisar una evidencia, la tarea conserva su estado pendiente y ACR hace visible el bloqueo para que pueda escalarse. No se permite autoaprobación, autoevaluación ni otra excepción a la separación de funciones. Cuando haya una persona elegible, la tarea continúa desde su estado vigente.
- **Aplicación en bloque y correo:** precisar los escenarios de aprobación, evaluación y revisión según RN-ACR-24, RN-ACR-SA-09 y RN-ACR-SA-14. Derivar a Seguridad NOVA y Soporte la definición del destinatario, el canal y el plazo de escalamiento, sin prescribirlos. Pendiente de incorporar y verificar.

### ACR-AUD-32 · Evidencia de índices únicos filtrados

- **Validó:** Analista Funcional, 28/12/2026.
- **Evidencia:** `ACR_Indices_Filtrados_V3.sql` formó parte de la entrega original. Define una sola causa raíz por nodo no nulo y una sola reprogramación pendiente por acción. El informe declara que no tuvo ese archivo a la vista; eso no implica que faltara en la entrega.
- **Corrección acordada:** aclarar en la siguiente edición controlada la nota de cabecera del DBML que dice que `causa_nodo_id` no es único. La unicidad aplica cuando no es nulo; se siguen permitiendo causas sin nodo. No se agregan índices ni se modifica el SQL entregado.
- **Seguimiento y correo:** aportar el SQL como evidencia de diseño. El administrador de base de datos y Aseguramiento de Calidad verifican ambos índices al aplicar la migración, con QA-22 como referencia. La entrega documental no acredita su instalación. Pendiente de incorporar la aclaración y verificar.

### ACR-AUD-33 · Rótulos del diagrama y aprobación del modelo

- **Validó:** Analista Funcional, 28/12/2026.
- **Evidencia:** el DBML V3 ya declara las cuatro unicidades compuestas: nodo y expediente, causa y expediente, versión de evidencia y nivel, y origen y nivel. El Word vigente registra la aprobación del modelo lógico por el administrador de base de datos el 22/12/2026.
- **Aplicación en bloque y correo:** en la siguiente edición controlada, completar los rótulos de Draw.io y actualizar la nota de aprobación del DBML. No agregar ni modificar restricciones, no sobrescribir el paquete enviado y no presentar la aprobación lógica como evidencia de despliegue. Pendiente de incorporar y verificar.

### ACR-AUD-34 · Trazabilidad técnica de la integración real

- **Validó:** Analista Funcional, 28/12/2026.
- **Respuesta acordada:** no se cambia el flujo de negocio ni se reabren los contratos entregados por los orígenes. El origen gatilla y ACR recibe. El informe identifica una limitación de trazabilidad en el diseño, no un rechazo o una pérdida de entrega observados en una conexión real.
- **Derivación y correo:** B-95 ya recoge cómo dejar evidencia técnica de los rechazos que no crean expediente y de los intentos y resultados de retornos reales. Arquitectura y el administrador de base de datos definen cómo cubrirlo antes de la activación que corresponda, sin prescribir una tabla nueva ni trasladar la decisión técnica a Negocio. No se incorpora un requisito funcional nuevo ni se modifica el DBML V3.

### ACR-AUD-35 · Orden de aprobación y cierre en Calidad

- **Validó:** Analista Funcional, 28/12/2026.
- **Criterio acordado:** conservar el orden previsto en RN-ACR-IO-21 y el Anexo A.4.1. La aprobación habilita una única SAC en Calidad, que funciona como espejo de solo consulta respecto de ACR. Desde la SAC no se modifica el plan ni se gestionan acciones, evidencias o reprogramaciones de ACR. La verificación de eficacia sigue siendo un proceso propio de Calidad.
- **Entrega fuera de orden:** si Calidad recibe el cierre antes de procesar la aprobación, no genera otra SAC ni inicia la verificación de eficacia basándose solo en ese mensaje. El cierre local de ACR se conserva, sin bloqueo ni reapertura.
- **Derivación y correo:** Calidad y Arquitectura definen cómo ordenar o conciliar las entregas antes de activar la conexión. No se prescribe un mecanismo técnico. Contrastar con QA-23. Pendiente de incorporar y verificar.

### ACR-AUD-36 · Homologación del Repositorio Digital

- **Validó:** Analista Funcional, 28/12/2026.
- **Respuesta acordada:** no se agrega un cambio funcional. Se mantienen la carga, la consulta y la conservación de versiones acordadas, incluida la decisión sobre cargas pendientes de ACR-AUD-05.
- **Evidencia y correo:** B-71, B-80 y B-89 ya registran la identificación y recuperación del archivo y su versión, las confirmaciones tardías, los reintentos y la conciliación. Arquitectura y el equipo del Repositorio Digital deben homologar y verificar el contrato antes de activar el almacenamiento real, incluida la definición aún pendiente del sustento de reprogramación. No se fija un identificador, una tabla ni un plazo. Contrastar con QA-24.

### ACR-AUD-37 · Datos personales y datos sensibles

- **Validó:** Analista Funcional, 28/12/2026.
- **Respuesta acordada:** el alcance de ACR no contempla datos sensibles. Se mantiene el acceso vigente por perfil de RNF-ACR-21 y la exclusión de adjuntos sensibles de B-72. No se agregan requisitos de confidencialidad, cifrado ni restricciones de acceso por este hallazgo.
- **Ajuste para la siguiente versión:** aclarar B-33 para que no agrupe datos personales y sensibles como si fueran equivalentes. El diccionario documenta `reportante` como dato personal y `usuario_id` como referencia a `seguridad.ms_usuario.id`. Un identificador interno no es por sí solo un dato sensible. No se cambia el modelo.

### ACR-AUD-38 · Retiros sin borrado físico

- **Validó:** Analista Funcional, 28/12/2026.
- **Respuesta acordada:** conservar los retiros ya permitidos en el equipo, el mapa de causas, los adjuntos de validación y la documentación complementaria, y el plan de acción. Aplicar las condiciones vigentes de edición, vínculos y confirmación. El retiro quita el elemento del contenido vigente o desvincula la referencia, sin borrar físicamente registros en ACR ni archivos en el Repositorio Digital.
- **Límites:** desactivar la validación retira solo su sustento, sin afectar las evidencias del plan ni la documentación complementaria (B-58). B-92 mantiene fuera de alcance el retiro de evidencias. El retiro de una acción conserva el registro histórico ya definido en CU-ACR-08.
- **Derivación técnica:** precisar en B-94 la baja lógica o desvinculación que corresponda, la retención y la trazabilidad por entidad. No se habilitan retiros nuevos ni se prescribe un mecanismo de persistencia.

## Preparación de la siguiente versión

Los 38 hallazgos tienen tratamiento registrado en la matriz. Un mismo hallazgo puede requerir una precisión funcional y dejar su implementación a otro equipo:

| Tratamiento | Qué se hará |
|---|---|
| Incorporar en bloque | Aplicar los criterios funcionales ratificados y las precisiones documentales. Incluye el cierre con cargas pendientes, la vigencia de la información al confirmar, la aclaración de B-33 y los retiros sin borrado físico. |
| Responder con evidencia | Citar los controles y pendientes ya documentados, como PA-01 a PA-03, y los dos índices filtrados incluidos en el SQL entregado. No presentarlos como verificaciones de una implementación. |
| Derivar o mantener pendiente | Remitir a los responsables de la matriz los mecanismos de concurrencia y persistencia, los escalados de acceso y la homologación con orígenes y Repositorio Digital. No reabrir las decisiones funcionales ni dar por resueltas las dependencias. |

1. Aplicar el bloque solo con autorización del Analista Funcional. Dar prioridad a los tres críticos y a los controles del núcleo que condicionan los mismos flujos.
2. Consolidar en un solo bloque las correcciones documentales, las precisiones acordadas y las decisiones ratificadas. Aplicar cada cambio en las reglas, casos de uso, escenarios, matriz del capítulo 7, anexos, diccionario y diagramas que correspondan. Si cambia el modelo, coordinar su revisión con el administrador de base de datos antes de emitirlo.
3. Verificar consistencia, escenarios sin identificadores duplicados y correspondencia entre los artefactos afectados. Regenerar el Word y emitir la versión que se acuerde, preservando la entrega V1.0 y el paquete V3 de referencia. Registrar los pendientes por hito sin declararlos resueltos.

## Borrador de correo de retorno

**Asunto: ACR | Tratamiento de las observaciones al informe V1.1**

Hola, equipo:

Gracias por el informe. La entrega revisada comprende el Documento Funcional V1.0, el modelo lógico V3 aprobado por el administrador de base de datos, el diagrama editable y el SQL complementario de índices filtrados. No incluye una aplicación en ejecución ni un esquema desplegado.

El frente funcional ya registró el tratamiento de las 38 observaciones. Los criterios ratificados por Negocio y las precisiones documentales se incorporarán juntos en la siguiente versión. Los puntos ya cubiertos se responden con evidencia, como los dos índices filtrados incluidos en el SQL entregado.

Quedan para los responsables técnicos los mecanismos de concurrencia y persistencia, incluida la trazabilidad de los retiros sin borrado físico, y el escalado cuando no haya un actor autorizado. La homologación con cada origen y con el Repositorio Digital debe completarse antes de activar la conexión correspondiente; no condiciona el desarrollo de ACR.

El registro de atención distingue por identificador la decisión funcional, la evidencia disponible y la derivación que corresponda. Este tratamiento no acredita cambios implementados ni pruebas de ejecución.

Saludos,
