# 5. Especificación funcional

## 5.1 Casos de uso por dominio

### Convenciones transversales de los casos de uso

Estas convenciones se aplican a todos los casos de uso y no se repiten en cada uno.

| Convención | Definición | Fuente |
|---|---|---|
| Sesión y perfil | El usuario actúa con sus perfiles efectivos de NOVA Seguridad, considerando exclusiones y excepciones. | [DEF. ANALISTA 22/12/2026] |
| Permisos | Cada operación valida en el servidor los perfiles efectivos, las normas autorizadas, las asignaciones expresas sobre el registro y su estado. La facultad puede nacer de una asignación, como la del Auditor Líder, el Responsable de Eficacia o el Evaluador de Auditor, y en ese caso no exige además un perfil específico de norma. La matriz definitiva de permisos está pendiente (Anexo B, B-41). Sin permiso, la acción no se muestra o se rechaza con "No tiene permiso para realizar esta operación." (literal adoptado). | [DECISIÓN D-89] [DEF. ANALISTA 22/12/2026] |
| Literales de pantalla | Los literales de las pantallas P01 y P02 y de sus formularios provienen del diseño preliminar, todavía sin aprobación, y se adoptan (Anexo B, B-58). Los que no constan en el diseño ni en la bitácora se marcan como literal adoptado. | [DEF. ANALISTA 22/12/2026] |
| Campo obligatorio vacío | El formulario no se guarda, el campo se marca como inválido y el foco va al primero que falta. Los campos obligatorios llevan asterisco. | [BITÁCORA F13-3.5.59] [BITÁCORA F13-3.5.61] |
| Fallo al registrar la operación | "Error al procesar su solicitud. Intente nuevamente." (literal adoptado). La operación no se da por registrada y los datos ingresados se conservan. | [DEF. ANALISTA 22/12/2026] |
| Fallo posterior de una notificación | La operación registrada no se revierte; la notificación se reintenta sin duplicarse. | Capítulo 4, ficha 4.3.6 |
| Fallo de integración externa | La operación registrada no se revierte; el efecto pendiente se reintenta o se regulariza. | Capítulo 4, sección 4.2; Anexo B, B-54 |
| Efecto pendiente entre dominios | Se completa o regulariza sin duplicarlo y la situación pendiente se puede identificar. No se definen mecanismos técnicos de transacción. | Capítulo 4, sección 4.2 |
| Concurrencia | Si otra persona cambió el registro desde que se abrió, no se guarda y se muestra "La información fue modificada por otro usuario. Actualice la vista e intente nuevamente." (literal adoptado). | [DEF. ANALISTA 22/12/2026] |
| Repetición de la operación | Pulsar dos veces un botón de confirmación ejecuta la operación una sola vez. | [DEF. ANALISTA 22/12/2026] |
| Listados | Muestran "Registros por página" con los botones "Anterior" y siguiente; los filtros se aplican con "Criterios de búsqueda" y se vacían con "Limpiar". Sin resultados: "No se encontraron registros." | Diseño preliminar P01 y P02 |
| Fechas | Se muestran como dd/mm/aaaa en la hora de Lima; las marcas de tiempo se guardan en UTC. | [DECISIÓN D-25] |

### Catálogo de casos de uso

Los casos marcados como de sistema no tienen actor humano. El catálogo se desarrolla por dominio.

| Caso | Título | Tipo | Dominio |
|---|---|---|---|
| CU-AU-PRO-01 | Generar el programa anual | Sistema | PRO |
| CU-AU-PRO-02 | Consultar programas y auditorías | Usuario | PRO |
| CU-AU-PRO-03 | Registrar una auditoría | Usuario | PRO |
| CU-AU-PRO-04 | Finalizar el registro de auditorías | Usuario | PRO |
| CU-AU-PRO-05 | Corregir una auditoría observada | Usuario | PRO |
| CU-AU-PRO-06 | Modificar o reprogramar una auditoría | Usuario | PRO |
| CU-AU-PRO-07 | Suspender y reanudar una auditoría | Usuario | PRO |
| CU-AU-PRO-08 | Eliminar una auditoría | Usuario | PRO |
| CU-AU-PRO-09 | Reabrir una auditoría finalizada | Usuario | PRO |
| CU-AU-PRO-10 | Actualizar el estado de la auditoría por sus hitos | Sistema | PRO |
| CU-AU-EVA-01 | Consultar programas por evaluar | Usuario | EVA |
| CU-AU-EVA-02 | Evaluar y finalizar la evaluación | Usuario | EVA |
| CU-AU-PLA-01 | Asignar y reasignar el equipo auditor | Usuario | PLA |
| CU-AU-PLA-02 | Elaborar y finalizar el plan de auditoría | Usuario | PLA |
| CU-AU-PLA-03 | Enviar el plan de auditoría | Usuario | PLA |
| CU-AU-PLA-04 | Registrar y descargar la asistencia | Usuario | PLA |
| CU-AU-PLA-05 | Elaborar y finalizar el informe | Usuario | PLA |
| CU-AU-PLA-06 | Enviar o reenviar el informe | Usuario | PLA |
| CU-AU-HAL-01 | Consultar hallazgos | Usuario | HAL |
| CU-AU-HAL-02 | Registrar un hallazgo | Usuario | HAL |
| CU-AU-HAL-03 | Cargar hallazgos de forma masiva | Usuario | HAL |
| CU-AU-HAL-04 | Modificar o eliminar un hallazgo | Usuario | HAL |
| CU-AU-HAL-05 | Asignar y reasignar el responsable del hallazgo | Usuario | HAL |
| CU-AU-HAL-06 | Incorporar los hallazgos del informe | Sistema | HAL |
| CU-AU-HAL-07 | Recibir hallazgos de SIGTASA SSOMA | Sistema | HAL |
| CU-AU-HAL-08 | Derivar un hallazgo a ACR | Sistema | HAL |
| CU-AU-HAL-09 | Crear la versión sucesora de un hallazgo | Sistema | HAL |
| CU-AU-EFI-01 | Crear la verificación de eficacia al recibir el cierre | Sistema | EFI |
| CU-AU-EFI-02 | Consultar verificaciones de eficacia | Usuario | EFI |
| CU-AU-EFI-03 | Asignar responsable y fecha de la verificación | Usuario | EFI |
| CU-AU-EFI-04 | Registrar y finalizar la evaluación de eficacia | Usuario | EFI |
| CU-AU-EFI-05 | Comunicar la conclusión de la eficacia | Sistema | EFI |
| CU-AU-EFI-06 | Avisar y recordar la verificación pendiente | Sistema | EFI |
| CU-AU-ADT-01 | Consultar auditores e indicadores | Usuario | ADT |
| CU-AU-ADT-02 | Mantener la ficha y las habilitaciones | Usuario | ADT |
| CU-AU-ADT-03 | Registrar formación y experiencia | Usuario | ADT |
| CU-AU-ADT-04 | Inactivar y reactivar un auditor | Usuario | ADT |
| CU-AU-ADT-05 | Crear solicitudes de evaluación de auditores | Sistema | ADT |
| CU-AU-ADT-06 | Responder la evaluación de un auditor | Usuario | ADT |
| CU-AU-ADT-07 | Recordar y notificar evaluaciones | Sistema | ADT |

La bitácora, el análisis de causa raíz y el plan de acción se especifican en el módulo ACR y no se repiten aquí.

### Dominio PRO · Programa de auditorías – Casos de sistema

#### CU-AU-PRO-01 · Generar el programa anual

- **Actor:** Sistema.
- **Dominio:** PRO.
- **Pantallas:** ninguna; el resultado se ve en P01 «Programas de auditorías».
- **Reglas:** RN-AU-PRO-01, RN-AU-PRO-03, RN-AU-PRO-11.
- **Precondiciones:** existen las especialidades activas.
- **Flujo principal:**
  1. El primer día del año, en la hora de Lima, el sistema recorre las especialidades activas.
  2. Por cada especialidad comprueba si ya existe el programa del año.
  3. Si no existe, crea el programa con su código (especialidad y año), estado Creado y sin auditorías.
  4. El programa queda disponible para registrar auditorías y consultarse.
- **Flujos alternativos:**
  - FA-01 El programa del año ya existe: se recupera el existente y se conserva una sola cabecera.
  - FA-02 El proceso se ejecuta simultáneamente más de una vez: se crea un solo programa por especialidad y año.
- **Flujos de excepción:**
  - FE-01 La generación falla para una especialidad: las demás se generan; la pendiente se reintenta sin duplicar programas. El mecanismo, la hora exacta y el reintento son definiciones técnicas (Anexo B, B-06).
- **Postcondiciones:** existe exactamente un programa por especialidad y año.
- **Entidades involucradas:** Programa de auditorías, Especialidad.

#### CU-AU-PRO-10 · Actualizar el estado de la auditoría por sus hitos

- **Actor:** Sistema.
- **Dominio:** PRO.
- **Pantallas:** ninguna; el estado se ve en P02 «Auditorías del programa» y en «Ver auditoría».
- **Reglas:** RN-AU-PRO-11, RN-AU-PRO-13, RN-AU-PRO-19.
- **Precondiciones:** auditoría vigente.
- **Flujo principal:**
  1. PLA o EVA comunican un hito de la auditoría.
  2. El sistema aplica la transición que corresponde: Asignado al asignar al Auditor Líder, En Atención al guardar el plan, Por Ejecutar al finalizarlo, Ejecutada con el primer guardado del informe por el Auditor Líder y Finalizada con «Finalizar Auditoría».
  3. El sistema recalcula el estado del programa cuando cambia la evaluación de una auditoría.
- **Flujos alternativos:**
  - FA-01 Auditoría externa aprobada: pasa a No aplica y no tiene más hitos.
  - FA-02 Guardado posterior del informe: el estado se mantiene en Ejecutada.
  - FA-03 Hito repetido que ya se procesó correctamente, como un segundo aviso del primer guardado del plan o de la finalización del informe: no duplica efectos ni genera necesariamente una incidencia.
  - FA-04 Reasignación del equipo: no cambia el estado.
- **Flujos de excepción:**
  - FE-01 El hito es incompatible con el estado actual o llega fuera de secuencia: no cambia el estado, se registra la incidencia y se regulariza cuando corresponda.
- **Postcondiciones:** el estado de la auditoría refleja el último hito válido. El paso de las fechas de ejecución no lo cambia.
- **Entidades involucradas:** Auditoría, Programa de auditorías.

### Dominio PRO · Programa de auditorías – Casos de usuario

#### CU-AU-PRO-02 · Consultar programas y auditorías

- **Actor:** Coordinador o Propietario de la norma. Otros perfiles consultan según la matriz de NOVA Seguridad.
- **Dominio:** PRO.
- **Pantallas:** P01 «Programas de auditorías»; P02 «Auditorías del programa»; «Ver auditoría»; «Historial de la auditoría».
- **Reglas:** RN-AU-PRO-08, RN-AU-PRO-10, RN-AU-PRO-11, RN-AU-EVA-01, RN-AU-EVA-12, RN-AU-EVA-13.
- **Precondiciones:** usuario con perfil efectivo o asignación que le dé acceso a alguna norma o auditoría.
- **Flujo principal:**
  1. El usuario abre «Programas de auditorías», con el subtítulo «Programas generados automáticamente por año y especialidad», y ve los programas del año actual y del año anterior.
  2. Puede filtrar por «ID Programa», «Especialidad», «Fecha de creación desde», «Fecha de creación hasta», «Evaluador» (marcador «Buscar por nombre») y «Estado», con los estados Creado, Observado, Corregido y Aprobado.
  3. El listado muestra «ID programa», «Especialidad», «Fecha de creación», «N.º correcciones», «Evaluador», «Fecha de evaluación», «Estado» y «Acceso».
  4. Al abrir un programa, ve «Auditorías del programa» con «Programa anual · N auditorías visibles · M pendientes de decisión» y filtra por «ID Auditoría», «Unidad de Negocio», «Unidad Operativa», «Fecha desde», «Fecha hasta» y «Evaluación».
  5. El listado muestra «ID Auditoría», «Unidad de negocio», «Unidad operativa», «Fecha inicio», «Fecha fin», «Evaluación» y las acciones «Asignar», «Ver» y «Eliminar» que correspondan al perfil y al estado.
  6. Con «Ver» consulta «Datos generales» y «Equipo auditor», y con «Ver historial de la auditoría» el historial con «Fecha», «Usuario / perfil», «Operación» y «Detalle».
- **Flujos alternativos:**
  - FA-01 «Ver históricos» muestra «Programas históricos» de «Periodos anteriores a <año-1>» como «Consulta histórica», con «Volver a programas vigentes», sin opciones para crear auditorías ni modificar el programa. La antigüedad del programa no bloquea la ejecución ni la evaluación pendiente de las auditorías ya registradas (Anexo B, B-61).
  - FA-04 Programa compartido por varias normas, como SSOMA con ISO 14001 e ISO 45001: el usuario accede al programa de su especialidad, pero solo consulta y opera las auditorías de su alcance autorizado. El estado se calcula del programa completo; la exposición de «N.º correcciones», «Evaluador» y «Fecha de evaluación» que incluyan otras normas está pendiente y entre tanto se muestran como datos del programa (Anexo B, B-67). El total «auditorías visibles · pendientes de decisión» corresponde solo a lo que el usuario ve.
  - FA-02 El botón del programa vigente es «Ingresar auditorías» en el año actual, «Ver auditorías» en los demás casos y «Evaluar auditorías» para quien debe evaluar.
  - FA-03 En un programa del año anterior, el registro de auditorías nuevas se admite hasta el último día de febrero a las 23:59 horas de Lima; luego «+ Nueva auditoría» no está disponible y las auditorías registradas se siguen operando.
- **Flujos de excepción:**
  - FE-01 Rango de fechas inválido: muestra «Rango inválido» y «La fecha hasta no puede ser anterior a la fecha desde.».
  - FE-02 Sin resultados: «No se encontraron registros.».
- **Postcondiciones:** no modifica datos.
- **Entidades involucradas:** Programa de auditorías, Auditoría, Evaluación de auditoría.

#### CU-AU-PRO-03 · Registrar una auditoría

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** PRO.
- **Pantallas:** P02 «Auditorías del programa»; «Nueva auditoría».
- **Reglas:** RN-AU-PRO-02, RN-AU-PRO-03, RN-AU-PRO-04, RN-AU-PRO-05, RN-AU-PRO-06, RN-AU-PRO-07, RN-AU-PRO-08, RN-AU-PRO-10.
- **Precondiciones:** programa dentro del plazo de registro; perfil Coordinador o Propietario de la norma.
- **Flujo principal:**
  1. El usuario pulsa «+ Nueva auditoría» y ve «Datos de la auditoría» del programa.
  2. Selecciona «Unidad de Negocio *», una sola «Unidad Operativa *» de esa unidad de negocio (si tiene una sola, se asigna por defecto), «Tipo de Auditoría *» (Interna o Externa) y «Norma *» (preseleccionada si solo puede usar una). Las sedes, chatas y embarcaciones son tipos de Unidad Operativa del maestro y no tienen campos separados. La pantalla indica «Una auditoría corresponde a una sola norma.».
  3. Ingresa «Fecha Inicio *» y «Fecha Fin *», iguales o posteriores a la fecha actual de Lima. El año del código es el del programa y no cambia aunque el registro o las fechas caigan en el año siguiente (Anexo B, B-62).
  4. Pulsa «Crear».
  5. El sistema valida los campos, la norma de la especialidad, el plazo y las fechas.
  6. Muestra «Confirmar registro» con «Se guardarán los datos indicados.».
  7. Al confirmar, asigna el correlativo de la norma y año, que empieza en 0001 para cada combinación, forma el código (por ejemplo, el ficticio `BASC-TCNO-I-0001-26`), registra la auditoría con estado Creado y evaluación Creado, recalcula el programa y muestra el código con el botón «De Acuerdo».
- **Flujos alternativos:**
  - FA-01 En el paso 3 o 5 existe una auditoría de otra norma en el rango de fechas: muestra «Existe otra auditoría de distinta norma en el rango de fechas elegido. ¿Desea continuar?» (literal adoptado; alcance en Anexo B, B-60). «Continuar» sigue el flujo y «Cancelar» limpia el rango de fechas.
  - FA-02 «Cancelar» en el formulario cierra sin guardar. Los datos no se conservan para el siguiente registro.
- **Flujos de excepción:**
  - FE-01 Falta un campo obligatorio: «Complete los campos obligatorios y revise las fechas antes de guardar.», marca el campo y no guarda.
  - FE-02 La fecha de fin es anterior a la de inicio, la norma no es válida o la Unidad Operativa no corresponde: «Revise el rango de fechas, la norma y la Unidad Operativa.».
  - FE-03 La fecha de inicio es anterior a la fecha actual de Lima: «La fecha inicial no puede ser anterior a la fecha actual.» (literal adoptado).
  - FE-04 La norma no pertenece a la especialidad del programa: «La norma no pertenece a la especialidad del programa.» (literal adoptado) y no se registra.
  - FE-05 Venció el plazo de registro: «Ya no se admiten auditorías nuevas en este programa.» (literal adoptado).
- **Postcondiciones:** auditoría registrada en el programa, todavía sin enviarse a evaluación.
- **Entidades involucradas:** Programa de auditorías, Auditoría, Norma, Unidad Operativa.

#### CU-AU-PRO-04 · Finalizar el registro de auditorías

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** PRO.
- **Pantallas:** P02 «Auditorías del programa».
- **Reglas:** RN-AU-PRO-08, RN-AU-PRO-09, RN-AU-PRO-11.
- **Precondiciones:** hay al menos una auditoría vigente del ámbito del usuario pendiente de presentarse.
- **Flujo principal:**
  1. El usuario pulsa «Finalizar presentación».
  2. El sistema muestra la confirmación «Finalizar presentación» con «Se presentarán N auditorías pendientes del programa dentro de su ámbito, incluso fuera del filtro.» y el botón «Finalizar».
  3. Al confirmar, presenta las auditorías pendientes dentro del ámbito autorizado, sin volver a presentar las ya enviadas a evaluación, y notifica al Propietario de cada norma, solo por las auditorías de esa norma, con el asunto «Pendiente evaluar Auditoría».
  4. Muestra «Presentación finalizada.».
- **Flujos alternativos:**
  - FA-01 No hay auditorías pendientes: el botón está deshabilitado.
  - FA-02 Se registran más auditorías después de finalizar: requieren una nueva presentación, que incluye solo las nuevas.
  - FA-03 Programa compartido por varias normas: solo se presentan las auditorías del ámbito del usuario; las demás quedan pendientes.
  - FA-04 La confirmación se repite: la presentación ocurre una sola vez.
- **Flujos de excepción:**
  - FE-01 La notificación falla: la presentación se mantiene y la notificación se reintenta sin duplicar la presentación.
  - FE-02 Sin permiso sobre una norma: esa auditoría no se presenta.
- **Postcondiciones:** las auditorías presentadas quedan disponibles para EVA.
- **Entidades involucradas:** Auditoría, Programa de auditorías.

#### CU-AU-PRO-05 · Corregir una auditoría observada

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** PRO.
- **Pantallas:** «Ver auditoría»; «Modificar auditoría».
- **Reglas:** RN-AU-PRO-08, RN-AU-PRO-11, RN-AU-PRO-12, RN-AU-PRO-15, RN-AU-PRO-17, RN-AU-PRO-18, RN-AU-EVA-13.
- **Precondiciones:** auditoría vigente con evaluación Observado.
- **Flujo principal:**
  1. El usuario pulsa «Ver» y consulta «Última observación:» o «Pendiente de corrección.».
  2. Pulsa «Modificar»; el formulario muestra «Motivo de observación:» con la observación y los datos editables del registro. El programa, el año, el número correlativo, el código y los estados los asigna el sistema y no se editan; el tipo Interna o Externa no se ofrece (Anexo B, B-59).
  3. Cambia los datos y, si alteran el flujo, ingresa «Motivo de modificación / reprogramación *». Pulsa «Guardar cambios».
  4. El sistema valida los campos modificados con las restricciones de cada uno, como la norma de la especialidad, la correspondencia de la Unidad Operativa y las fechas, y muestra «Confirmar modificación» con «Se guardarán los datos indicados.».
  5. Al confirmar, guarda, deja la evaluación en Corregido, suma una corrección (cómputo por validar, Anexo B, B-17), recalcula el programa y deja la auditoría disponible para una ronda nueva de evaluación, sin necesidad de volver a finalizar.
- **Flujos alternativos:**
  - FA-01 Guardar la corrección no equivale a aprobarla: la decisión es de EVA.
  - FA-02 La auditoría observada está Reprogramada: conserva el estado Reprogramada y los datos anteriores del plan y los avisos hasta que EVA apruebe el cambio.
- **Flujos de excepción:**
  - FE-01 No se cambió ningún dato: «Modifique al menos un dato de la auditoría para registrar la corrección.».
  - FE-02 Datos inválidos: se aplican los mensajes de CU-AU-PRO-03.
- **Postcondiciones:** auditoría en evaluación Corregido; la observación queda en el historial de la ronda.
- **Entidades involucradas:** Auditoría, Evaluación de auditoría, Programa de auditorías.

#### CU-AU-PRO-06 · Modificar o reprogramar una auditoría

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** PRO.
- **Pantallas:** «Ver auditoría»; «Modificar auditoría».
- **Reglas:** RN-AU-PRO-08, RN-AU-PRO-14, RN-AU-PRO-15, RN-AU-PRO-16, RN-AU-PRO-17, RN-AU-PRO-18.
- **Precondiciones:** auditoría vigente en planificación o ejecución, sin informe finalizado.
- **Flujo principal:**
  1. El usuario pulsa «Modificar» y cambia uno o más datos.
  2. Si altera el flujo (fechas, alcance, norma, Unidad de Negocio o Unidad Operativa), ingresa «Motivo de modificación / reprogramación *». Para las fechas el motivo es un requerimiento confirmado, de hasta 200 caracteres, y para los demás cambios es una definición adoptada. [MINUTA BASC 13/04/2026] [MINUTA ISO 9001 15/06/2026]
  3. Pulsa «Guardar cambios» y confirma «Confirmar modificación».
  4. Si la auditoría estaba aprobada y el cambio altera el flujo, queda con evaluación Corregido y estado Reprogramada; el plan y los avisos no cambian hasta que EVA apruebe el cambio.
  5. Los cambios de fechas quedan en el historial de reprogramaciones con fechas anteriores y nuevas, motivo y usuario.
  6. Cuando EVA aprueba, PRO actualiza el plan y los avisos; el estado de salida depende del impacto sobre el plan y no es automático (Anexo B, B-08).
- **Flujos alternativos:**
  - FA-01 Cambio solo de datos (descripción, correcciones de texto): se guarda sin motivo, sin cambiar estados y sin nueva evaluación.
  - FA-02 Cambio de norma: solo a una norma de la misma especialidad; asigna nuevo correlativo y código, conserva el anterior, obliga a volver a validar las habilitaciones del equipo y a revisar la información del plan (Anexo B, B-10 y B-13).
  - FA-03 La reasignación del equipo no es una operación de PRO: corresponde a CU-AU-PLA-01, no exige motivo, no cambia estados ni genera evaluación.
  - FA-04 Cambio de flujo en una auditoría sin aprobar: se guarda con su motivo sin pasar a Reprogramada.
  - FA-05 Cambio de Unidad de Negocio o Unidad Operativa: la Unidad Operativa debe corresponder a la Unidad de Negocio. En una auditoría aprobada, el plan se conserva hasta que EVA apruebe el cambio. El impacto sobre objetivo, alcance, certificación, programación y código está por definir (Anexo B, B-08).
  - FA-06 El cambio de fechas también se inicia desde el plan habilitado y no finalizado, con los mismos permisos, motivo y efectos (CU-AU-PLA-02, FA-01).
- **Flujos de excepción:**
  - FE-01 El informe está finalizado: no se admite modificación; muestra «Informe finalizado · Edición y eliminación bloqueadas.» y solo cabe la reapertura.
  - FE-02 Falta el motivo de un cambio que altera el flujo: no guarda, marca el campo y muestra «Error! Debe Ingresar el motivo del cambio». [MINUTA BASC 13/04/2026]
  - FE-03 Sin cambios: «No se realizaron cambios en los datos de la auditoría.».
  - FE-04 Cambiar el tipo Interna o Externa no está definido y no se ofrece en ningún estado mientras no se valide (Anexo B, B-59).
  - FE-05 La Unidad Operativa no corresponde a la Unidad de Negocio: «Revise el rango de fechas, la norma y la Unidad Operativa.» y no se guarda.
- **Postcondiciones:** el cambio queda registrado con trazabilidad y, si altera el flujo de una aprobada, a la espera de EVA.
- **Entidades involucradas:** Auditoría, Reprogramación de auditoría, Evaluación de auditoría.

#### CU-AU-PRO-07 · Suspender y reanudar una auditoría

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** PRO.
- **Pantallas:** listado de auditorías en curso (sin diseño aprobado; Anexo B, B-58).
- **Reglas:** RN-AU-PRO-22, RN-AU-PRO-23.
- **Precondiciones:** usuario Coordinador o Propietario de la norma de la auditoría. Para suspender, auditoría Asignada, En Atención o Por Ejecutar (estados provisionales, Anexo B, B-11); para reanudar, Suspendida.
- **Flujo principal:**
  1. El usuario elige «Suspender auditoría» y confirma con «Suspender» el mensaje «Se pausarán actividades y avisos, sin modificar las fechas programadas.».
  2. El sistema cambia el estado a Suspendida, registra el evento y pausa actividades y avisos.
  3. Más adelante elige «Reanudar auditoría» y confirma con «Reanudar» el mensaje «Se conservarán las fechas originales y se emitirá un único aviso de reanudación.».
  4. El sistema restituye el estado anterior a la suspensión, registra el evento y emite un solo aviso con el periodo suspendido, la fecha de vencimiento original y la situación actual.
- **Flujos alternativos:**
  - FA-01 Durante la pausa vencieron varios avisos: se omiten y solo se emite el aviso actual.
  - FA-02 Mientras está suspendida, las operaciones de planificación y ejecución (asignar o reasignar el equipo, elaborar, finalizar o enviar el plan, registrar asistencia y elaborar, finalizar o enviar el informe) quedan bloqueadas.
  - FA-03 Al reanudar, solo se habilitan las operaciones que corresponden al estado recuperado.
- **Flujos de excepción:**
  - FE-01 El estado no admite suspensión: la acción no se ofrece y, si se intenta, se rechaza con «La auditoría no admite suspensión en su estado actual.» (literal adoptado).
  - FE-02 La auditoría ya está suspendida: no se admite una segunda suspensión sin reanudar.
  - FE-03 Sin permiso sobre la norma: se rechaza.
- **Postcondiciones:** suspendida sin avisos, o reanudada con las fechas originales y el periodo identificable.
- **Entidades involucradas:** Auditoría, Evento de suspensión.

#### CU-AU-PRO-08 · Eliminar una auditoría

- **Actor:** usuario con permiso de eliminación (Coordinador o Propietario de la norma, según la matriz de NOVA Seguridad).
- **Dominio:** PRO.
- **Pantallas:** P02 «Auditorías del programa».
- **Reglas:** RN-AU-PRO-11, RN-AU-PRO-20, RN-AU-PRO-21.
- **Precondiciones:** auditoría vigente y visible en el ámbito del usuario.
- **Flujo principal:**
  1. El usuario pulsa «Eliminar».
  2. El sistema comprueba el tipo, el estado del informe y los hallazgos vinculados.
  3. Muestra «Eliminar auditoría» con «<código> se retirará del listado. El registro y el historial se conservarán mediante eliminación lógica.».
  4. Al confirmar con «Eliminar», vuelve a comprobar las condiciones, marca la baja lógica, detiene los avisos y recordatorios pendientes, recalcula el programa y muestra «Auditoría eliminada del listado.».
- **Flujos alternativos:**
  - FA-01 El número correlativo de la auditoría eliminada no se reutiliza.
  - FA-02 Auditoría interna sin informe finalizado, aunque ya tenga equipo o plan: se admite eliminarla. El equipo, el plan, la evaluación y el historial se conservan como referencia, no admiten operaciones nuevas y la auditoría deja de ofrecerse para evaluación.
- **Flujos de excepción:**
  - FE-01 Informe finalizado, incluso reabierto o sin hallazgos: «Operación bloqueada» con «No se puede eliminar: informe finalizado» y botón «De acuerdo».
  - FE-02 Externa con hallazgos vinculados: «Operación bloqueada» con «No se puede eliminar: hallazgos vinculados».
  - FE-03 El estado cambió entre abrir la confirmación y confirmar, por ejemplo se finalizó el informe: no se elimina y se muestra el bloqueo correspondiente.
- **Postcondiciones:** la auditoría deja de mostrarse en los listados y se conserva con sus referencias.
- **Entidades involucradas:** Auditoría, Programa de auditorías, Hallazgo.

#### CU-AU-PRO-09 · Reabrir una auditoría finalizada

- **Actor:** Auditor Líder de la auditoría.
- **Dominio:** PRO.
- **Pantallas:** reapertura sin diseño aprobado (Anexo B, B-58).
- **Reglas:** RN-AU-PRO-24, RN-AU-PLA-20.
- **Precondiciones:** auditoría Finalizada.
- **Flujo principal:**
  1. El Auditor Líder elige «Reabrir auditoría» (literal adoptado) e ingresa el motivo, obligatorio.
  2. Confirma con «Reabrir» (literal adoptado).
  3. El sistema registra el motivo y el usuario, devuelve la auditoría a Ejecutada, conserva el informe emitido y habilita su corrección. Aquí termina el caso.
- **Flujos alternativos:**
  - FA-01 La reapertura no modifica ni duplica los hallazgos ya generados, sus expedientes ACR ni las evaluaciones de auditores.
  - FA-02 La corrección, la nueva finalización y el reenvío del informe se realizan con CU-AU-PLA-05 y CU-AU-PLA-06.
- **Flujos de excepción:**
  - FE-01 Quien lo intenta no es el Auditor Líder de la auditoría: se rechaza.
  - FE-02 Motivo vacío: no se reabre.
- **Postcondiciones:** auditoría Ejecutada e informe habilitado para corrección, con trazabilidad. Qué datos se pueden modificar cuando ya hay hallazgos, expedientes o evaluaciones es un bloqueante funcional (Anexo B, B-12), por lo que la reapertura completa no está validada.
- **Entidades involucradas:** Auditoría, Informe de auditoría.

### Dominio EVA · Evaluación del programa – Casos de usuario

#### CU-AU-EVA-01 · Consultar programas por evaluar

- **Actor:** Propietario de la norma.
- **Dominio:** EVA.
- **Pantallas:** «Evaluación de Auditorías Programadas»; «Programas históricos».
- **Reglas:** RN-AU-EVA-01, RN-AU-EVA-02, RN-AU-EVA-12, RN-AU-EVA-13, RN-AU-PRO-11.
- **Precondiciones:** usuario con perfil efectivo de Propietario de al menos una norma.
- **Flujo principal:**
  1. El usuario abre «Evaluación de Auditorías Programadas», con el subtítulo «Revisión de auditorías presentadas por especialidad y año», y ve los programas del año actual y del año anterior de las especialidades que incluyen una norma que tiene asignada.
  2. Puede filtrar por «ID Programa», «Especialidad», «Fecha de creación desde», «Fecha de creación hasta», «Evaluador» (marcador «Buscar por nombre») y «Estado», con los estados Creado, Observado, Corregido y Aprobado.
  3. El listado muestra «ID programa», «Especialidad», «Fecha de creación», «N.º correcciones», «Evaluador», «Fecha de evaluación», «Estado» y «Acceso».
  4. «N.º correcciones» suma las de las auditorías vigentes del programa. «Evaluador» es el usuario que finalizó la última evaluación del programa y «Fecha de evaluación» la fecha de esa finalización, aunque otro usuario haya registrado decisiones preliminares (Anexo B, B-63 y B-66); sin ninguna finalizada se muestran vacíos.
  5. Pulsa «Evaluar», o «Ver auditorías» si el programa está Aprobado, y el sistema abre las auditorías del programa (CU-AU-EVA-02).
- **Flujos alternativos:**
  - FA-01 «Ver históricos» muestra los programas anteriores al año previo, con «Volver a programas vigentes». La antigüedad del programa no bloquea una auditoría presentada: si está pendiente de decisión, el Propietario con permiso puede concluir su evaluación según su estado; las demás solo se consultan (Anexo B, B-61).
  - FA-02 Programa compartido por varias normas, como SSOMA: el usuario lo ve si tiene una de sus normas y solo accede a las auditorías de sus normas. El estado se calcula del programa completo. La exposición del último evaluador, la fecha y el número de correcciones que incluyan otras normas está pendiente; entre tanto se muestran como datos del programa (Anexo B, B-67).
- **Flujos de excepción:**
  - FE-01 Rango de fechas inválido: muestra «Rango inválido» y «La fecha hasta no puede ser anterior a la fecha desde.».
  - FE-02 Sin resultados: «No se encontraron registros.».
- **Postcondiciones:** no modifica datos.
- **Entidades involucradas:** Programa de auditorías, Auditoría, Evaluación de auditoría.

#### CU-AU-EVA-02 · Evaluar y finalizar la evaluación

- **Actor:** Propietario de la norma.
- **Dominio:** EVA.
- **Pantallas:** «Auditorías programadas»; «Observar auditoría».
- **Reglas:** RN-AU-EVA-01, RN-AU-EVA-02, RN-AU-EVA-03, RN-AU-EVA-04, RN-AU-EVA-05, RN-AU-EVA-06, RN-AU-EVA-07, RN-AU-EVA-08, RN-AU-EVA-09, RN-AU-EVA-10, RN-AU-EVA-11, RN-AU-EVA-13, RN-AU-EVA-14, RN-AU-PRO-11, RN-AU-PRO-16.
- **Precondiciones:**
  - Para consultar: el usuario es Propietario de una norma del programa.
  - Para «Aprobar», «Observar» y «Finalizar evaluación»: además, hay auditorías vigentes presentadas de sus normas pendientes de decisión. La antigüedad del programa no lo impide (Anexo B, B-61).
- **Flujo principal:**
  1. El sistema muestra «Auditorías programadas» con el código del programa, «N auditorías · M presentadas para decisión», los contadores «Pendientes de decisión», «Aprobaciones seleccionadas» y «Observaciones registradas» y el botón «Finalizar evaluación».
  2. El usuario puede filtrar por «ID Auditoría», «Unidad de Negocio», «Unidad Operativa», «Norma», «Tipo de Auditoría», «Fecha desde», «Fecha hasta» y «Evaluación». El listado muestra «ID Auditoría», «Unidad de negocio», «Unidad operativa», «Norma», «Tipo auditoría», «Fecha inicio», «Fecha fin», «Evaluación», «Aprobar» y «Observar».
  3. En cada auditoría habilitada marca «Aprobar», sin ingresar observación ni confirmar una por una (Anexo B, B-64). La casilla «Todos» de la columna «Aprobar» (la opción «Aprobar todas» de la bitácora) marca las auditorías pendientes de sus normas que cumplen los filtros aplicados, en todas las páginas (Anexo B, B-65), sin reemplazar observaciones preliminares ni modificar evaluaciones concluidas.
  4. Para observar, abre «Observar auditoría», completa «Ingrese la observación de la auditoría *», con el contador «N / 700 palabras», y pulsa «Guardar»; «Cerrar» vuelve sin guardar.
  5. El sistema guarda cada decisión como preliminar, muestra «Aprobación por finalizar» u «Observación por finalizar» y actualiza los contadores. El usuario puede cambiarla o retirarla con «Quitar». La decisión no cambia el estado oficial de la auditoría y se identifica quién la registra y quién la modifica (Anexo B, B-66).
  6. Pulsa «Finalizar evaluación».
  7. El sistema comprueba que no falte la decisión de ninguna auditoría presentada, pendiente y de sus normas. Los filtros y la paginación no reducen ese conjunto.
  8. Muestra «Finalizar evaluación» con «Se registrarán A aprobaciones y O observaciones del programa <especialidad> <año>. Se actualizarán las auditorías y se enviarán las notificaciones correspondientes.» (literal adoptado) y el botón «Finalizar».
  9. Al confirmar, vuelve a validar permisos, estados, decisiones y vigencia de las auditorías. Si todo se mantiene, cierra las rondas con su fecha de finalización, registra como evaluador a quien finaliza y actualiza la evaluación de cada auditoría y el estado del programa. En las aprobadas registra quién autoriza y cuándo: la primera aprobación de una interna habilita la asignación del equipo y la externa pasa a No aplica. La aprobación posterior a una reprogramación aplica el retorno de PRO, y la necesidad de revisar el plan o el equipo depende del impacto del cambio (Anexo B, B-08 y B-10). Publica el evento de cada auditoría.
  10. Envía al Coordinador de cada norma un solo aviso, solo con las auditorías aprobadas y observadas de su norma en esa finalización. Repetir o reintentar la finalización no duplica avisos.
  11. Muestra «Evaluación finalizada» con «N aprobaciones y M observaciones registradas correctamente.».
- **Flujos alternativos:**
  - FA-01 Auditoría corregida: se presenta para una ronda nueva y muestra la observación anterior.
  - FA-02 Modificación solicitada sobre una auditoría aprobada: se presenta para una ronda nueva con los valores anteriores y nuevos.
  - FA-03 El usuario sale sin finalizar: las decisiones preliminares se conservan y puede retomarlas; no surten efecto (Anexo B, B-63).
  - FA-04 El usuario registró la auditoría y además es Propietario de su norma: puede evaluarla.
  - FA-05 Programa compartido por varias normas: solo decide las auditorías de sus normas; las demás no se habilitan ni bloquean su finalización.
  - FA-06 Consulta sin decisiones pendientes: el usuario ve las auditorías y sus evaluaciones existentes; «Aprobar», «Observar» y «Finalizar evaluación» no están habilitados y se muestra «No hay auditorías presentadas pendientes de decisión. Los registros se mantienen disponibles para consulta.».
  - FA-08 Varios Propietarios de la misma norma (definición por validar, Anexo B, B-63): comparten las decisiones preliminares. Un usuario no sobrescribe en silencio la decisión que otro modificó, y después de que uno finaliza, los demás no pueden cambiar las decisiones concluidas ni finalizarlas otra vez.
  - FA-07 Auditoría aprobada, observada en espera de corrección o sin presentar: «Aprobar» y «Observar» no están habilitados; la no presentada se marca «Sin presentar».
- **Flujos de excepción:**
  - FE-01 Observación vacía: «Ingrese el motivo de observación.»; no se guarda.
  - FE-02 Observación de más de 700 palabras: «La observación no puede superar 700 palabras.» (Anexo B, B-15).
  - FE-03 Faltan decisiones: «Existen auditorías pendientes» y «Quedan N auditoría(s) por evaluar. Por favor, revise y complete la evaluación: <códigos>.»; no se finaliza.
  - FE-04 Al confirmar, una auditoría o una decisión cambió, se eliminó o ya fue finalizada: no se finaliza ninguna y se muestra el mensaje de concurrencia. Las decisiones que siguen siendo válidas se conservan; las de registros modificados vuelven a quedar pendientes y se registran de nuevo.
  - FE-07 Al guardar una decisión preliminar, otro usuario la cambió o la finalizó desde que se abrió: no se guarda y se muestra el mensaje de concurrencia.
  - FE-08 El usuario ya no tiene permiso sobre una auditoría al confirmar: «No tiene permiso para realizar esta operación.» y no se finaliza ninguna.
  - FE-05 El programa no tiene auditorías para evaluar: «ERROR! No se encontraron auditorias asociadas al programa».
  - FE-06 Falla el aviso: la evaluación finalizada se mantiene y el aviso se reintenta sin duplicarse.
- **Postcondiciones:** las rondas quedan finalizadas e inmutables y cada auditoría decidida queda Aprobada u Observada.
- **Entidades involucradas:** Evaluación de auditoría, Auditoría, Programa de auditorías.

### Dominio PLA · Planificación, ejecución e informe – Casos de usuario

Las auditorías externas no tienen equipo, plan ni informe. Con la auditoría Suspendida no se realiza ninguna operación de planificación ni de ejecución (RN-AU-PRO-22 y RN-AU-PRO-23); la consulta de lo ya registrado sigue disponible según las facultades de cada usuario.

#### CU-AU-PLA-01 · Asignar y reasignar el equipo auditor

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** PLA.
- **Pantallas:** «Asignar equipo auditor»; «Ficha del auditor»; «Confirmar asignación».
- **Reglas:** RN-AU-PLA-01, RN-AU-PLA-02, RN-AU-PLA-03, RN-AU-PLA-04.
- **Precondiciones:** auditoría interna aprobada, sin informe finalizado y no Suspendida.
- **Flujo principal:**
  1. El usuario pulsa «Designar» en la auditoría. [BITÁCORA F13-3.5.91]
  2. El sistema muestra «Asignar equipo auditor», «Selección de participantes», «Un líder obligatorio · Auditores y observadores opcionales» y las columnas «Auditor Líder *», «Auditor» y «Observador». Para Auditor Líder y Auditor ofrece los auditores activos y habilitados en la norma y en la función; para Observador ofrece trabajadores, sin exigir ficha ni habilitación (Anexo B, B-53).
  3. El usuario puede abrir la «Ficha del auditor» desde el nombre y usar «Quitar selección».
  4. Selecciona un único Auditor Líder y, de forma opcional, Auditores y Observadores. Una persona ocupa una sola función.
  5. Pulsa «Asignar equipo» y confirma «Confirmar asignación», «Se guardará el equipo de <código>.», con «Confirmar».
  6. El sistema guarda el equipo, muestra «Equipo asignado. Auditoría habilitada para planificación.», la auditoría pasa a Asignado y avisa a cada integrante con su función. [BITÁCORA F12-3.3.7]
- **Flujos alternativos:**
  - FA-01 Reasignación: desde la asignación inicial hasta la finalización del informe, sin motivo. No cambia el estado de la auditoría ni del plan ni genera evaluación, conserva la trazabilidad y avisa los cambios.
  - FA-02 Se reemplaza al Auditor Líder: las actividades no ejecutadas pasan al entrante y las ejecutadas conservan a quien participó. El entrante asume las facultades operativas y el saliente pierde las que derivaban de esa asignación; no cambian la autoría histórica de planes, informes o actividades ni los documentos ya enviados.
  - FA-03 Se retira a un Auditor con actividades: el tratamiento de esas actividades está por definir (Anexo B, B-24).
  - FA-04 Reasignación con el informe abierto y sin finalizar: se permite con las mismas reglas.
  - FA-05 La reasignación con la auditoría Reprogramada está por definir (Anexo B, B-68).
- **Flujos de excepción:**
  - FE-01 Sin Auditor Líder o con más de uno: «Seleccione exactamente un Auditor Líder.».
  - FE-02 Sin candidatos habilitados para Auditor Líder o Auditor: «Sin candidatos habilitados.».
  - FE-04 Usuario sin permiso: la acción no se muestra o se rechaza.
  - FE-03 Auditoría externa, sin aprobar, Suspendida o con informe finalizado: la asignación no está disponible.
- **Postcondiciones:** equipo vigente con un Auditor Líder; historial de participaciones conservado.
- **Entidades involucradas:** Auditoría, Participación en el equipo, Auditor.

#### CU-AU-PLA-02 · Elaborar y finalizar el plan de auditoría

- **Actor:** Auditor Líder de la auditoría, que elabora, guarda y finaliza el plan. El Coordinador y el Propietario de la norma lo consultan y cambian las fechas de ejecución (RN-AU-PLA-22), sin elaborar el plan. El historial se consulta según las facultades de cada uno.
- **Dominio:** PLA.
- **Pantallas:** «Listado de Auditorías»; «Plan de Auditoría»; «Cambiar fecha de ejecución»; «Historial de ejecución».
- **Reglas:** RN-AU-PLA-05, RN-AU-PLA-06, RN-AU-PLA-07, RN-AU-PLA-09, RN-AU-PLA-16, RN-AU-PLA-19, RN-AU-PLA-22.
- **Precondiciones:** auditoría interna con equipo asignado y no Suspendida.
- **Flujo principal:**
  1. El Auditor Líder abre «Listado de Auditorías», que le muestra solo sus auditorías, y entra al «Plan de Auditoría» en «Modo edición», con las pestañas «Datos Principales», «Programación» y «Resultados», esta última deshabilitada.
  2. En «Datos Principales» revisa «Objetivo *» y «Alcance de la Auditoría *». En BASC vienen precargados según la Unidad Operativa y la certificación y son de solo lectura; en ISO 9001, ISO 14001 e ISO 45001 su contenido, precarga y edición están pendientes (Anexo B, B-23). Revisa el equipo asignado, con el aviso «Los observadores no se asignan a requisitos dentro de la programación.».
  3. En «Programación» elige «Cargar procesos de la norma <norma>», que ofrece los de la norma de la auditoría, selecciona uno a uno o con «Seleccionar todos» y pulsa «Cargar procesos». Volver a cargar no duplica procesos. El contenido de las plantillas está pendiente (Anexo B, B-21).
  4. Para cada actividad define fecha y horas dentro del periodo de ejecución y sus auditores, que son el Líder, por defecto, o los Auditores vigentes del equipo.
  5. El sistema propone las reuniones: apertura el día de inicio, 15 minutos antes de la primera actividad de ese día y de 15 minutos; cierre el día de fin, desde la mayor hora de fin de ese día y de 15 minutos. Si ese día no tiene actividades, el cálculo está pendiente (Anexo B, B-70). Programar una reunión no acredita asistencia.
  6. Pulsa «Guardar(Preliminar)»: admite información incompleta, pero no valores inválidos; el plan queda En elaboración, la auditoría Asignada pasa a En Atención y se muestra «Plan preliminar guardado.».
  7. Pulsa «Finalizar Plan» y confirma el aviso «El plan quedará finalizado y se abrirá la vista previa para su envío.».
  8. El sistema guarda y finaliza el plan, la auditoría pasa a Por Ejecutar, se muestra «Plan finalizado. Proceda con el envío.» y se abre la vista previa del plan.
- **Flujos alternativos:**
  - FA-01 Cambiar fecha de ejecución: desde que se habilita el plan, incluso antes de su primer guardado, y hasta que se finaliza, el Coordinador o el Propietario de la norma pulsa «Cambiar fecha de Ejecución», completa la nueva fecha de inicio, desde la fecha actual de Lima, la nueva fecha de fin, no anterior a la de inicio, y «Motivo de Cambio», de hasta 200 caracteres, y pulsa «Modificar». Se aplica CU-AU-PRO-06: la auditoría queda Corregido y Reprogramada y el plan conserva su programación hasta que EVA apruebe (Anexo B, B-08). El Auditor Líder no ejecuta esta acción.
  - FA-02 El Líder, el Coordinador o el Propietario consultan «Ver historial de ejecución», con «Fecha», «Quién modificó», «Anterior», «Nuevo» y «Motivo».
  - FA-03 El Auditor Líder ajusta fechas, horas o auditores de las actividades dentro del periodo de ejecución: no necesita motivo ni nueva evaluación.
  - FA-04 El Líder adjunta un archivo complementario al plan, distinto del documento del sistema, de hasta 10 MB, solo para consulta; no se envía (propuesta, Anexo B, B-25).
  - FA-05 Una modificación aprobada invalida un plan Finalizado: vuelve a En elaboración y el Líder lo completa y lo finaliza de nuevo (Anexo B, B-08).
  - FA-06 La auditoría está Reprogramada y pendiente de EVA: el plan se consulta y admite guardados preliminares de lo que no dependa de lo pendiente, sin usar como definitivas las fechas, la norma ni la Unidad Operativa solicitadas y sin cambiar el estado (Anexo B, B-08 y B-68).
- **Flujos de excepción:**
  - FE-01 Al finalizar, faltan objetivo, alcance o actividades: «Complete objetivo, alcance y al menos un requisito.».
  - FE-02 Al guardar o finalizar, hay un valor inválido, como una fecha fuera del periodo, una hora de fin anterior a la de inicio o un auditor no válido: «Revise fechas, horas y auditores de la programación.».
  - FE-06 Al finalizar, una actividad está incompleta: se muestra el mismo mensaje y no se finaliza.
  - FE-07 Se intenta finalizar con la auditoría Reprogramada o se opera con la auditoría Suspendida: la acción no está disponible.
  - FE-03 Al finalizar, las reuniones están incompletas: «Complete las reuniones de apertura y cierre.».
  - FE-04 Falta el motivo del cambio de fecha: «Error! Debe Ingresar el motivo del cambio» y no se guarda.
  - FE-05 Usuario distinto del Auditor Líder intenta elaborar o finalizar el plan: se rechaza.
- **Postcondiciones:** plan En elaboración o Finalizado, con actividades, reuniones programadas y trazabilidad.
- **Entidades involucradas:** Plan de auditoría, Actividad del plan, Reunión, Auditoría.

#### CU-AU-PLA-03 · Enviar el plan de auditoría

- **Actor:** Auditor Líder de la auditoría.
- **Dominio:** PLA.
- **Pantallas:** «Enviar Plan».
- **Reglas:** RN-AU-PLA-08, RN-AU-PLA-17, RN-AU-PLA-18.
- **Precondiciones:** plan Finalizado; auditoría no Suspendida ni Reprogramada.
- **Flujo principal:**
  1. El Auditor Líder pulsa «Enviar Plan».
  2. En «Destinatarios» agrega personas con «Seleccionar persona» y «+ Agregar»; puede quitarlas con «Eliminar».
  3. Pulsa «Enviar».
  4. El sistema genera el documento del plan, lo envía a los destinatarios, lo conserva tal como se envió y muestra «Plan enviado. Continúe desde Ver Informe.».
- **Flujos alternativos:**
  - FA-01 Reenvío del mismo documento: se permite, no cambia estados y conserva su fecha de elaboración.
  - FA-02 El plan volvió a finalizarse después de una modificación aprobada: la nueva versión no reemplaza a las enviadas antes. Su fecha de elaboración está pendiente (Anexo B, B-26).
  - FA-03 Después del envío, el plan Finalizado se sigue consultando, pero no se edita salvo que una modificación aprobada lo reabra.
- **Flujos de excepción:**
  - FE-01 Sin destinatarios: «Agregue al menos un destinatario.».
  - FE-02 El plan no está Finalizado, o la auditoría está Reprogramada o Suspendida: el envío no está disponible.
  - FE-03 Falla la notificación: se reintenta el mismo envío, sin crear otro documento ni duplicar avisos.
- **Postcondiciones:** documentos comunicados conservados; estados sin cambio. El envío lleva solo el documento del sistema.
- **Entidades involucradas:** Plan de auditoría, Documento de auditoría.

#### CU-AU-PLA-04 · Registrar y descargar la asistencia

- **Actor:** Auditor Líder de la auditoría. El Coordinador y el Propietario de la norma consultan y descargan.
- **Dominio:** PLA.
- **Pantallas:** «Listado de Asistentes», sin diseño aprobado (Anexo B, B-58).
- **Reglas:** RN-AU-PLA-09, RN-AU-PLA-21.
- **Precondiciones:** para consultar y descargar, auditoría interna con asistencia o reuniones registradas y usuario autorizado, incluso con la auditoría Suspendida (Anexo B, B-27). Para registrar o corregir, además, Auditor Líder de la auditoría, informe sin finalizar y auditoría no Suspendida.
- **Flujo principal:**
  1. El Auditor Líder abre «Listado de Asistentes» y ve solo las auditorías que tiene asignadas.
  2. Elige la auditoría y la reunión de apertura o de cierre.
  3. Agrega trabajadores del catálogo o externos con su nombre y, si la conoce, su organización.
  4. Pulsa «Guardar» (literal adoptado).
  5. Genera y descarga el listado de la reunión con «Descargar» (literal adoptado).
- **Flujos alternativos:**
  - FA-01 El Auditor Líder corrige la asistencia mientras el informe no está finalizado (Anexo B, B-27).
  - FA-02 El Coordinador o el Propietario de la norma consultan y descargan la asistencia de las auditorías de su norma, sin modificarla.
- **Flujos de excepción:**
  - FE-01 Lista vacía: «Seleccione al menos un asistente.» (literal adoptado).
  - FE-02 Persona repetida en la reunión: «La persona ya está registrada en esta reunión.» (literal adoptado).
  - FE-03 Externo sin nombre: se marca el campo y no se guarda.
  - FE-04 Informe finalizado o auditoría Suspendida: la asistencia queda en solo lectura.
  - FE-05 Usuario sin facultad de consulta sobre la auditoría: no accede a la asistencia.
  - La asistencia durante una reprogramación pendiente está por definir (Anexo B, B-68).
- **Postcondiciones:** asistencias vinculadas a la reunión. La reunión programada no acredita asistencia.
- **Entidades involucradas:** Reunión, Asistencia, Trabajador.

#### CU-AU-PLA-05 · Elaborar y finalizar el informe

- **Actor:** Auditor Líder de la auditoría.
- **Dominio:** PLA.
- **Pantallas:** «Ver Informe»; «Detalle del hallazgo»; «Adjuntar Informe».
- **Reglas:** RN-AU-PLA-10, RN-AU-PLA-11, RN-AU-PLA-12, RN-AU-PLA-13, RN-AU-PLA-16, RN-AU-PLA-20.
- **Precondiciones:** plan Finalizado, aunque no se haya enviado; auditoría no Suspendida ni Reprogramada (Anexo B, B-68).
- **Flujo principal:**
  1. El Auditor Líder abre «Ver Informe» y pulsa «Modificar».
  2. Puede ajustar las actividades dentro del periodo de ejecución, sin cargar nuevos procesos y sin modificar el documento del plan ya enviado.
  3. En «Resultados» revisa «Resultados por requisito», donde cada resultado nace como Conformidad, y clasifica los que correspondan con los tipos configurados para la norma de la auditoría (Anexo B, B-32).
  4. Para un resultado distinto de Conformidad registra la descripción en «Detalle del hallazgo» y pulsa «Guardar cambios».
  5. Completa «Descripción breve de los resultados»; «Resumen de Auditoría» muestra la cantidad por tipo.
  6. Puede adjuntar un archivo con «Adjuntar Informe», de hasta 10 MB.
  7. Pulsa «Guardar (Preliminar)»: el primer guardado deja la auditoría Ejecutada, los posteriores no cambian el estado y se muestra «Informe guardado.».
  8. Pulsa «Finalizar Auditoría» y confirma «Se consolidarán los resultados y los hallazgos. El informe quedará bloqueado para edición.» con «Finalizar».
  9. El sistema guarda y finaliza el informe, la auditoría pasa a Finalizada, y HAL incorpora un hallazgo inicial por cada resultado distinto de Conformidad (CU-AU-HAL-06), identificado por su resultado de origen. Confirmados los vínculos, se muestra «Auditoría finalizada. Hallazgos vinculados: N».
- **Flujos alternativos:**
  - FA-01 Agregar un resultado a partir de una actividad: la fila nueva nace con tipo «Selecciona», exige tipo para guardar o finalizar y se puede eliminar.
  - FA-02 El plan conserva el estado Finalizado, no se reenvía y el documento enviado se mantiene como programación comunicada (Anexo B, B-19).
  - FA-03 Informe reabierto (CU-AU-PRO-09): se corrige y se finaliza de nuevo sin duplicar hallazgos ni modificar hallazgos, expedientes ACR o evaluaciones ya gestionados; el informe emitido antes se conserva. Qué ocurre con el hallazgo de un resultado modificado, conservarlo o reemplazarlo, está pendiente (Anexo B, B-12).
- **Flujos de excepción:**
  - FE-01 Falta clasificar un resultado o describir un hallazgo: «Clasifique todos los resultados y complete la descripción de los hallazgos.» y se indica qué completar.
  - FE-02 Hallazgo sin descripción en su detalle: «Ingrese la descripción del hallazgo.».
  - FE-03 Archivo mayor a 10 MB: no se adjunta y se muestra «El archivo no puede superar 10 MB.» (literal adoptado).
  - FE-04 Usuario distinto del Auditor Líder: se rechaza.
  - FE-05 Fallo al incorporar los hallazgos en HAL: la finalización se mantiene, la incorporación queda identificada como pendiente de completar o regularizar, sin duplicar, y se muestra «Auditoría finalizada. La incorporación de hallazgos está pendiente.» (literal adoptado) en lugar de la cantidad vinculada.
  - FE-06 Auditoría Reprogramada o Suspendida: el informe no se elabora ni se finaliza.
  - FE-07 Informe finalizado sin reapertura: no se modifica.
- **Postcondiciones:** informe En elaboración y auditoría Ejecutada, o informe Finalizado y auditoría Finalizada, con sus hallazgos vinculados o su incorporación pendiente.
- **Entidades involucradas:** Informe de auditoría, Resultado de auditoría, Actividad del plan, Auditoría, Hallazgo.

#### CU-AU-PLA-06 · Enviar o reenviar el informe

- **Actor:** Auditor Líder de la auditoría.
- **Dominio:** PLA.
- **Pantallas:** «Enviar Informe».
- **Reglas:** RN-AU-PLA-14, RN-AU-PLA-15, RN-AU-PLA-17, RN-AU-PLA-18.
- **Precondiciones:** informe Finalizado.
- **Flujo principal:**
  1. El Auditor Líder pulsa «Enviar» en el informe. En el primer envío la modalidad con evaluación del equipo es obligatoria; el informe solo no permite completarlo.
  2. En «Destinatarios» agrega personas. Las que solo reciben el informe no se marcan; a cada evaluador lo marca con «Evaluación» y en «Evaluar participación de» le asocia una o varias participaciones efectivas de Auditor Líder o Auditor, nunca de Observador ni la propia (Anexo B, B-69 y B-51).
  3. Pulsa «Enviar».
  4. El sistema genera y conserva el documento del informe, lo envía con su anexo, si lo tiene, comunica a ADT las solicitudes de evaluación y muestra «Informe enviado.» (literal adoptado). ADT las registra y avisa a cada evaluador (CU-AU-ADT-05); PLA no envía ese aviso.
- **Flujos alternativos:**
  - FA-01 Reenvío: no exige evaluación. Si incluye una solicitud Pendiente del mismo evaluador sobre la misma participación, ADT avisa otra vez sin crear otro registro; una Finalizada no se reactiva ni genera recordatorios.
  - FA-02 Se elige otro evaluador sobre la misma participación (Anexo B, B-52): con una solicitud Pendiente, está por definir si se adiciona o sustituye; con una evaluación Finalizada, esta no se reemplaza, elimina ni reactiva, y está por definir si se admite otra independiente.
  - FA-03 El informe reabierto y finalizado de nuevo se envía como nueva versión, sin reemplazar la anterior (fecha de elaboración: Anexo B, B-26).
- **Flujos de excepción:**
  - FE-01 Sin destinatarios: «Agregue al menos un destinatario.».
  - FE-02 Primer envío sin al menos una solicitud válida: «Seleccione al menos una evaluación para el primer envío.».
  - FE-03 Informe no finalizado o auditoría Suspendida: el envío no está disponible.
  - FE-04 Falla la notificación: se reintenta sin duplicar avisos ni solicitudes.
  - FE-05 Evaluador marcado sin participación asociada: se marca el campo y no se envía.
- **Postcondiciones:** documento enviado conservado; solicitudes comunicadas sin duplicados; estados sin cambio.
- **Entidades involucradas:** Informe de auditoría, Documento de auditoría, Evaluación de auditor.

### Dominio HAL · Hallazgos – Casos de usuario

#### CU-AU-HAL-01 · Consultar hallazgos

- **Actor:** Usuario con acceso al módulo.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** listado y detalle de Hallazgos.
- **Reglas:** RN-AU-HAL-12, RN-AU-HAL-08, RN-AU-HAL-14, RN-AU-HAL-16, RN-AU-HAL-17.
- **Precondiciones:** el usuario tiene acceso al módulo. No se exige que existan hallazgos dentro de su alcance.
- **Flujo principal:**
  1. El usuario abre Hallazgos.
  2. El sistema aplica su alcance, que puede nacer de su perfil efectivo o de una asignación expresa sobre un hallazgo (Anexo B, B-41):
     - por perfil: el Propietario y el Coordinador, los hallazgos de sus normas; el Responsable Local, los de su Unidad Operativa en sus normas;
     - por asignación: cualquier usuario, incluido el Usuario Básico, los hallazgos que tiene asignados.
  3. El usuario filtra, pagina y abre el detalle de un hallazgo.
  4. El sistema muestra código, norma, procedencia, fuente, tipo, estado, responsable, Unidad Operativa, fecha de registro, fecha de detección, descripción y documentos propios del hallazgo, con su consulta y descarga (Anexo B, B-31).
  5. Si existe expediente ACR, el sistema consulta al módulo ACR y muestra, sin copiarlo ni permitir gestionarlo, lo que entrega el contrato vigente: estado, responsable del ACR, causas, plan de acción, resumen de evidencias y resultados, sin archivos.
- **Flujos alternativos:**
  - FA-01 Derivación pendiente de regularización: el Coordinador y el Propietario ven «Derivación pendiente de regularización» con los datos faltantes o el motivo (Anexo B, B-56).
  - FA-02 Hallazgo sin expediente ACR, porque su tratamiento no lo requiere o todavía no se solicitó: el detalle no muestra datos de expediente.
  - FA-03 El hallazgo tiene versiones: se muestran el original, las anteriores y la vigente, cada una con su código, responsable, expediente ACR y resultado de eficacia cuando apliquen. Los datos de una versión no se presentan como de otra.
  - FA-04 El responsable del hallazgo y el responsable del ACR se muestran como responsabilidades distintas.
- **Flujos de excepción:**
  - FE-01 Acceso a un hallazgo fuera del alcance: «No tiene permiso para realizar esta operación.».
  - FE-02 Sin hallazgos en el alcance o sin resultados: listado vacío con «No se encontraron registros.».
  - FE-03 ACR no disponible: se informa que la información del expediente no está disponible; los datos propios del hallazgo se consultan igualmente y no se muestra una copia.
- **Postcondiciones:** la consulta no modifica datos ni estados.
- **Entidades involucradas:** Hallazgo, Documento del hallazgo.

#### CU-AU-HAL-02 · Registrar un hallazgo

- **Actor:** Propietario de Norma o Coordinador.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** registro de hallazgo.
- **Reglas:** RN-AU-HAL-01, RN-AU-HAL-02, RN-AU-HAL-04, RN-AU-HAL-07, RN-AU-HAL-08, RN-AU-HAL-09.
- **Precondiciones:** el usuario tiene una norma autorizada con fuentes y tipos habilitados.
- **Flujo principal:**
  1. El usuario pulsa registrar hallazgo.
  2. Selecciona la norma autorizada, la fuente y el tipo habilitados para ella, la Unidad de Negocio, la Unidad Operativa y el Área, según las configuraciones compartidas. La Unidad Operativa se habilita después de elegir la Unidad de Negocio.
  3. Ingresa la fecha de detección (Anexo B, B-29), la descripción (obligatoriedad y límite por validar, Anexo B, B-28), el responsable y el reportante si corresponden, y los documentos propios del hallazgo (Anexo B, B-31).
  4. Guarda.
  5. El sistema valida, genera el código único, registra la fecha de registro y la procedencia que corresponde a la vía de ingreso, que el usuario no elige, y deja el hallazgo Asignado si tiene responsable, o Pendiente si no.
- **Flujos alternativos:**
  - FA-01 Fuente Auditoría externa: se elige una auditoría externa aprobada, no eliminada, de la norma y Unidad Operativa autorizadas. De la auditoría se recuperan la norma, la Unidad de Negocio, la Unidad Operativa y la referencia de origen; el usuario completa el tipo, el Área, la fecha de detección, la descripción, el responsable y el reportante. El Reportante externo es opcional y no se ofrece para ISO 45001. No se generan equipo, plan ni informe, y la auditoría no cambia de estado.
  - FA-02 Se selecciona un responsable, usuario activo e identificado en NOVA Seguridad: se asigna y se le notifica. El correo sirve para buscarlo y avisarle, no lo identifica.
  - FA-03 Propuesta pendiente: si el correo ingresado no corresponde a un usuario reconocido, el hallazgo se registra sin responsable (Anexo B, B-41).
  - FA-04 Sin responsable: queda Pendiente y se avisa al Coordinador.
- **Flujos de excepción:**
  - FE-01 Falta un dato obligatorio: se señalan los campos y no se registra.
  - FE-02 Norma, fuente, tipo, Unidad Operativa o auditoría no válida: no se registra.
- **Postcondiciones:** hallazgo creado con su procedencia; los estados de la auditoría no cambian. Quien registra, el reportante, el Reportante externo y el responsable son datos distintos. La falta de datos que exija ACR no impide el registro.
- **Entidades involucradas:** Hallazgo, Documento del hallazgo, Auditoría.

#### CU-AU-HAL-03 · Cargar hallazgos masivamente

- **Actor:** Propietario de Norma o Coordinador.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** Carga Masiva y Confirmar Carga Masiva de Hallazgos.
- **Reglas:** RN-AU-HAL-01, RN-AU-HAL-02, RN-AU-HAL-05, RN-AU-HAL-07, RN-AU-HAL-09.
- **Precondiciones:** el usuario descargó la plantilla vigente del módulo.
- **Flujo principal:**
  1. El usuario pulsa «Descargar Plantilla», la completa y pulsa «Carga Masiva».
  2. Selecciona el archivo Excel.
  3. El sistema valida obligatorios, norma autorizada, compatibilidad de tipo, fuente y Unidad Operativa, y duplicados (Anexo B, B-33).
  4. Muestra la vista previa en «Confirmar Carga Masiva de Hallazgos». La vista previa no genera registros, códigos definitivos ni avisos.
  5. El usuario pulsa «Confirma y Cargar».
  6. El sistema revalida datos y permisos, registra todos los hallazgos con códigos en el orden del archivo y notifica a los responsables asignados.
- **Flujos alternativos:**
  - FA-01 El usuario pulsa «Cancelar»: el sistema pide confirmación «Sí» o «No»; «Sí» vuelve a la pantalla principal sin registrar y «No» regresa a la vista previa.
  - FA-02 Filas con responsable quedan Asignadas y filas sin responsable quedan Pendientes.
- **Flujos de excepción:**
  - FE-01 Archivo que no es la plantilla Excel o que no tiene filas de datos: se rechaza.
  - FE-02 Fila de otra norma: «La norma a la que estas asociada no corresponde y el archivo que está cargando del hallazgo corresponde a otra norma, corregir o no se le permitirá el registro».
  - FE-03 Filas incompletas, incompatibles o duplicadas: se identifican por fila y no se registra ningún hallazgo.
  - FE-04 Los datos o los permisos cambiaron entre la validación y la confirmación: no se registra si ya no es válido.
  - FE-05 Falla el registro: no queda ningún hallazgo parcial.
  - FE-06 Falla un aviso después del registro: la carga no se revierte.
- **Postcondiciones:** el lote completo queda registrado o no se registra nada.
- **Entidades involucradas:** Hallazgo.

#### CU-AU-HAL-04 · Modificar o eliminar un hallazgo

- **Actor:** Propietario de Norma o Coordinador de la norma del hallazgo (Anexo B, B-37).
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** detalle y edición del hallazgo.
- **Reglas:** RN-AU-HAL-13, RN-AU-HAL-02.
- **Precondiciones:** hallazgo dentro del ámbito autorizado.
- **Flujo principal (modificar):**
  1. El usuario abre el hallazgo y modifica los campos editables según su procedencia y sus dependencias. Puede incorporar o retirar documentos propios del hallazgo (Anexo B, B-31).
  2. El sistema valida y guarda.
- **Flujos alternativos:**
  - FA-01 Eliminar, operación independiente de la modificación: se ofrece solo para hallazgos de registro manual, de auditoría externa o de carga masiva, sin expediente ACR, sin derivación solicitada, sin verificación de eficacia y sin versión sucesora. El usuario confirma; el sistema revalida estas condiciones y elimina lógicamente.
  - FA-02 Hallazgo generado desde un informe o recibido de SIGTASA SSOMA: los datos del origen son de solo lectura.
  - FA-03 Hallazgo con expediente ACR: desde HAL no se cambian los datos del expediente; qué más puede modificarse está por validar (Anexo B, B-37).
- **Flujos de excepción:**
  - FE-01 Hallazgo generado, integrado o con expediente: la eliminación no se ofrece mientras no se defina (Anexo B, B-37).
  - FE-02 Al confirmar la eliminación apareció una verificación de eficacia, una versión sucesora o un expediente: no se elimina y se informa.
  - FE-03 Usuario no autorizado: «No tiene permiso para realizar esta operación.».
- **Postcondiciones:** cambio guardado o hallazgo eliminado lógicamente. La eliminación conserva la trazabilidad, no libera el código, no genera asignaciones ni derivaciones, detiene los avisos pendientes propios del hallazgo y no modifica expedientes ACR.
- **Entidades involucradas:** Hallazgo, Documento del hallazgo.

#### CU-AU-HAL-05 · Asignar o reasignar el responsable

- **Actor:** Propietario de Norma o Coordinador.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** detalle del hallazgo, opción «Ver».
- **Reglas:** RN-AU-HAL-09, RN-AU-HAL-10, RN-AU-HAL-11, RN-AU-HAL-16.
- **Precondiciones:** hallazgo en estado Pendiente (asignación inicial) o Asignado (reasignación), dentro del ámbito autorizado.
- **Flujo principal (asignación inicial):**
  1. El usuario abre el hallazgo con «Ver» y pulsa modificar responsable.
  2. Selecciona un usuario activo de NOVA Seguridad con acceso a SIGTASA.
  3. Guarda.
  4. El sistema cambia el estado de Pendiente a Asignado y notifica al responsable.
- **Flujos alternativos:**
  - FA-01 Reasignación de un hallazgo Asignado: no cambia el estado, se sustituye al responsable vigente, se conserva el anterior en el historial y se notifica al nuevo. Registrar un motivo está por definir (Anexo B, B-71).
  - FA-02 Hallazgo con expediente ACR: no cambia al Responsable del ACR, no reinicia sus plazos, no modifica sus estados ni reasigna acciones (Anexo B, B-40).
- **Flujos de excepción:**
  - FE-01 Usuario inactivo o sin acceso: no se asigna.
  - FE-02 Versión Cerrada: la reasignación no se ofrece mientras no se defina (Anexo B, B-71).
  - FE-03 Conflicto de concurrencia: se aplica la convención general.
- **Comportamiento automático asociado:** sin intervención del usuario, el sistema avisa al Coordinador cuando un hallazgo nace sin responsable y, aparte, genera la alerta cuando sigue Pendiente vencido el plazo de dos días. No alerta por hallazgos asignados o eliminados. El cómputo, los destinatarios y la periodicidad están por definir (Anexo B, B-36).
- **Postcondiciones:** un solo responsable vigente.
- **Entidades involucradas:** Hallazgo.

### Dominio HAL · Hallazgos – Casos de sistema

#### CU-AU-HAL-06 · Incorporar hallazgos del informe

- **Actor:** Sistema.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** no aplica.
- **Reglas:** RN-AU-HAL-03, RN-AU-HAL-07, RN-AU-HAL-02.
- **Precondiciones:** PLA finalizó un informe.
- **Flujo principal:**
  1. HAL recibe los resultados del informe finalizado.
  2. Recorre todos los resultados. Por cada uno distinto de Conformidad y sin hallazgo crea un hallazgo Pendiente con fuente Auditoría interna. Hereda de PRO y PLA la norma, la Unidad Operativa, la auditoría, el resultado, el tipo y la descripción.
  3. Confirma a PLA el resultado global: los vínculos creados, los ya existentes y los pendientes.
- **Flujos alternativos:**
  - FA-01 El resultado ya tiene hallazgo: no se crea otro. La identidad del resultado de origen es distinta del código del hallazgo.
  - FA-02 Informe sin resultados distintos de Conformidad: no se crea ningún hallazgo.
  - FA-03 Informe reabierto con un resultado modificado que ya tiene hallazgo: comportamiento por definir (Anexo B, B-12).
- **Flujos de excepción:**
  - FE-01 La incorporación falla total o parcialmente: se muestra «Auditoría finalizada. La incorporación de hallazgos está pendiente.» y se recuperan solo los resultados pendientes, sin duplicar los registrados.
- **Postcondiciones:** un hallazgo inicial por resultado distinto de Conformidad, o los faltantes identificados como pendientes.
- **Entidades involucradas:** Hallazgo, Informe de auditoría.

#### CU-AU-HAL-07 · Recibir un hallazgo de SIGTASA SSOMA

- **Actor:** Sistema (SIGTASA SSOMA como origen).
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** no aplica.
- **Reglas:** RN-AU-HAL-06, RN-AU-HAL-07, RN-AU-HAL-02.
- **Precondiciones:** SIGTASA SSOMA comunica un evento elegible según las reglas y la clasificación homologadas (Anexo B, B-02). No todo incidente o accidente genera un hallazgo.
- **Flujo principal:**
  1. HAL valida el evento, la norma (ISO 45001 o ISO 14001) y sus datos.
  2. Crea un hallazgo inicial que conserva el código original del evento (Anexo B, B-03), la procedencia SIGTASA SSOMA y su norma.
  3. Aplica asignación y notificaciones según las reglas.
- **Flujos alternativos:**
  - FA-01 Recepción repetida: se devuelve el hallazgo inicial ya creado; no se crea otro ni una versión sucesora.
  - FA-02 Evento válido que no requiere derivación según SIGTASA SSOMA: no se crea hallazgo y no es un error.
- **Flujos de excepción:**
  - FE-01 Evento inválido, por datos o norma no admitida: no se crea y queda para regularización (Anexo B, B-54).
  - FE-02 Falla transitoria: se reintenta sin duplicar.
- **Postcondiciones:** un hallazgo inicial por evento elegible. En Medio Ambiente puede tener versiones sucesoras.
- **Entidades involucradas:** Hallazgo.

#### CU-AU-HAL-08 · Derivar un hallazgo al módulo ACR

- **Actor:** Sistema.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** no aplica; la condición se informa en el detalle del hallazgo.
- **Reglas:** RN-AU-HAL-15, RN-AU-HAL-16, RN-AU-HAL-17, RN-AU-HAL-02.
- **Precondiciones:** hallazgo registrado cuyo tratamiento, configurado por norma, tipo y procedencia, requiere análisis de causa raíz, y ha llegado el momento de derivarlo. Ese momento está por definir (Anexo B, B-38); el registro no implica derivación inmediata.
- **Flujo principal:**
  1. HAL verifica que dispone de los datos obligatorios del contrato ACR, distintos de los obligatorios de HAL.
  2. Solicita la derivación a ACR.
  3. ACR responde Expediente creado, o Ya vinculado, que solo se acepta si corresponde inequívocamente a ese hallazgo o versión.
  4. HAL vincula el expediente y lo consulta por origen y referencia cuando se necesita.
- **Flujos alternativos:**
  - FA-01 El tratamiento no requiere análisis: no se deriva.
  - FA-02 No hay responsable asignado: la derivación no se condiciona a la asignación.
- **Flujos de excepción:**
  - FE-01 Faltan datos contractuales: no se solicita la derivación; el hallazgo sigue registrado y queda «Derivación pendiente de regularización», sin datos ficticios (Anexo B, B-39 y B-56).
  - FE-02 ACR rechaza: se conserva el hallazgo y queda «Derivación pendiente de regularización» con el motivo.
  - FE-03 Versión sucesora de SIGTASA SSOMA en Medio Ambiente: no se solicita con la misma identidad contractual del expediente anterior. Queda pendiente hasta homologar la identidad por versión (Anexo B, B-39).
  - FE-04 Respuesta Ya vinculado que apunta al expediente de otra versión: no se vincula y queda para regularización.
  - FE-05 Falla transitoria: se reintenta sin duplicar expedientes.
- **Postcondiciones:** expediente vinculado o derivación pendiente de regularización. El código del evento SIGTASA SSOMA se conserva separado de la identidad de cada versión.
- **Entidades involucradas:** Hallazgo.

#### CU-AU-HAL-09 · Crear la versión sucesora

- **Actor:** Sistema.
- **Dominio:** HAL · Hallazgos.
- **Pantallas:** no aplica.
- **Reglas:** RN-AU-HAL-14, RN-AU-HAL-07, RN-AU-HAL-10.
- **Precondiciones:** EFI comunica la conclusión, Eficaz o No eficaz, de la verificación de la versión vigente.
- **Flujo principal (No eficaz):**
  1. HAL cierra la versión evaluada.
  2. Crea una sola versión sucesora enlazada a la anterior, en estado Asignado, con el responsable vigente (Anexo B, B-35).
  3. La sucesora conserva norma, Unidad Operativa, Área, tipo, fuente, descripción, fecha de detección, procedencia original, referencia de origen y auditoría y resultado de origen. Tiene propios su código con sufijo correlativo, su fecha de registro, su historial de asignación y, cuando corresponda, su expediente ACR y su verificación de eficacia.
  4. La derivación de la sucesora se rige por CU-AU-HAL-08. La precarga de su expediente pertenece a ACR (Anexo B, B-38).
- **Flujos alternativos:**
  - FA-01 Resultado Eficaz: la versión conserva su estado y registra la conclusión; no se cierra ni se crea otra. Su estado final está por definir (Anexo B, B-35).
  - FA-02 El responsable anterior está inactivo, sin acceso o no es elegible: propuesta pendiente de crear la sucesora Pendiente para una nueva asignación (Anexo B, B-35).
- **Flujos de excepción:**
  - FE-01 Conclusión repetida o de una versión anterior: no cierra ni crea versiones sobre la vigente.
  - FE-02 Falla la creación de la sucesora después de cerrar la anterior: queda identificado como efecto pendiente, que se completa o regulariza sin duplicar.
- **Postcondiciones:** con No eficaz, versión anterior Cerrada y una sola sucesora, o su creación pendiente identificada; con Eficaz, versión sin cambio de estado y con la conclusión registrada. La versión anterior conserva su resultado, evidencias de eficacia y expediente; la sucesora no hereda código de expediente, estados ni resultado.
- **Entidades involucradas:** Hallazgo.

### Dominio EFI · Eficacia – Casos de usuario

#### CU-AU-EFI-02 · Consultar verificaciones de eficacia

- **Actor:** Propietario o Coordinador de Norma, o Responsable de Eficacia asignado.
- **Dominio:** EFI · Eficacia.
- **Pantallas:** listado y detalle de Evaluación de eficacia.
- **Reglas:** RN-AU-EFI-11, RN-AU-EFI-13, RN-AU-EFI-08.
- **Precondiciones:** el usuario tiene acceso al módulo. No se exige que existan verificaciones en su alcance.
- **Flujo principal:**
  1. El usuario abre Evaluación de eficacia.
  2. El sistema aplica su alcance: por perfil, el Propietario y el Coordinador consultan las verificaciones de sus normas; por asignación expresa, el Responsable de Eficacia consulta las que tiene asignadas, sin requerir un perfil de la norma. La limitación por norma es provisional (Anexo B, B-41).
  3. El usuario filtra por hallazgo, tipo de hallazgo, norma, Unidad Operativa, responsable y estado (Eficaz, No eficaz o Pendiente), y pagina.
  4. El sistema muestra cada verificación con su estado y, en las Pendientes con fecha programada, el semáforo en días calendario de Lima: verde si faltan más de 14, amarillo si faltan entre 0 y 14 y rojo si la fecha venció.
  5. El usuario abre el detalle con «Ver». Consulta el hallazgo y su versión, la fecha programada, el responsable y, si está concluida, el resultado, la fecha de evaluación, el detalle, las evidencias, quién finalizó y la fecha y hora de finalización.
  6. El sistema consulta al módulo ACR, dentro del contrato vigente, las causas, el plan de acción, el resumen de evidencias y los resultados del expediente de la versión evaluada, sin copiarlos, modificarlos ni gestionar el expediente.
- **Flujos alternativos:**
  - FA-01 Verificación concluida: solo consulta y descarga; muestra su resultado, sin semáforo.
  - FA-02 El hallazgo tiene versiones: cada verificación muestra su versión, su expediente y su resultado; los de una versión anterior no se presentan como vigentes.
  - FA-03 Verificación Pendiente sin fecha programada: se muestra sin semáforo.
- **Flujos de excepción:**
  - FE-01 Verificación fuera del alcance: «No tiene permiso para realizar esta operación.».
  - FE-02 Sin verificaciones o sin resultados: listado vacío con «No se encontraron registros.».
  - FE-03 ACR no disponible: se informa que el expediente no está disponible; los datos propios de la verificación se consultan igualmente.
- **Postcondiciones:** la consulta no modifica datos ni estados, y una vencida sigue Pendiente. Una asignación no da acceso a otras verificaciones de la norma. El acceso del responsable anterior tras una reasignación o la conclusión, y las facultades del Responsable Local y del Usuario Básico, están por definir (Anexo B, B-41).
- **Entidades involucradas:** Verificación de eficacia, Asignación de verificador, Evidencia de eficacia, Hallazgo.

#### CU-AU-EFI-03 · Asignar responsable y fecha de la verificación

- **Actor:** Coordinador o Propietario de la norma.
- **Dominio:** EFI · Eficacia.
- **Pantallas:** detalle de la verificación.
- **Reglas:** RN-AU-EFI-03, RN-AU-EFI-05, RN-AU-EFI-12.
- **Precondiciones:** verificación Pendiente de una norma del usuario.
- **Flujo principal:**
  1. El usuario abre la verificación y selecciona al Responsable de Eficacia. Debe ser un usuario activo de NOVA Seguridad, condición necesaria pero no suficiente: el Auditor Líder y el Responsable del ACR evalúan solo si se les designa expresamente (RN-AU-EFI-03). Si puede designarse a otros usuarios, y con qué condiciones, está por definir (Anexo B, B-41).
  2. Indica la fecha programada.
  3. Confirma con «Enviar Evaluación».
  4. El sistema revalida el estado y los permisos, y registra la asignación vigente y la fecha. Los avisos corresponden a CU-AU-EFI-06.
- **Flujos alternativos:**
  - FA-01 Reasignar: cierra la asignación anterior y conserva el historial; no cambia la fecha programada.
  - FA-02 Reprogramar: cambia la fecha sin crear asignaciones y conserva la fecha anterior, la nueva, quién y cuándo (Anexo B, B-46).
  - FA-03 Cambiar a la vez responsable y fecha: se conservan el historial de la asignación y el de la fecha.
- **Flujos de excepción:**
  - FE-01 Falta el responsable o la fecha: se señalan los campos.
  - FE-02 Usuario inactivo: no se designa.
  - FE-03 Verificación concluida: no se cambian responsable ni fecha.
  - FE-04 Usuario no autorizado: «No tiene permiso para realizar esta operación.».
- **Postcondiciones:** un solo Responsable de Eficacia vigente y una fecha programada; no cambian la identidad de la verificación, el código del expediente ni el estado Pendiente. La designación no asigna perfiles de NOVA Seguridad. No se imponen otros límites a la fecha programada. Exigir un motivo al cambiar está por definir (Anexo B, B-44).
- **Entidades involucradas:** Verificación de eficacia, Asignación de verificador.

#### CU-AU-EFI-04 · Registrar y finalizar la evaluación de eficacia

- **Actor:** Responsable de Eficacia vigente, o Coordinador o Propietario de la norma.
- **Dominio:** EFI · Eficacia.
- **Pantallas:** detalle de la verificación.
- **Reglas:** RN-AU-EFI-04, RN-AU-EFI-05, RN-AU-EFI-06, RN-AU-EFI-07, RN-AU-EFI-08.
- **Precondiciones:** verificación Pendiente, plan de acción ejecutado y revisado, cierre comunicado por ACR, Responsable de Eficacia vigente, fecha programada y usuario facultado.
- **Flujo principal:**
  1. El usuario abre la verificación y consulta el expediente en ACR.
  2. Responde «¿Fue eficaz?», indica la fecha efectiva de evaluación y escribe el detalle.
  3. Adjunta con «Adjuntar Eficacia» entre uno y cinco archivos Word, PowerPoint, Excel, PDF, JPG o PNG, de hasta 10 MB cada uno. Se almacenan en el Repositorio Digital, aparte de los documentos del hallazgo y de las evidencias de ACR, y solo cuentan los de incorporación confirmada.
  4. Pulsa «Finalizar».
  5. El sistema revalida el estado, la habilitación, los permisos y la asignación vigente.
  6. Registra la conclusión Eficaz o No eficaz y conserva por separado el Responsable de Eficacia designado, el usuario que finaliza, la fecha efectiva de evaluación y la fecha y hora de finalización.
  7. El sistema comunica la conclusión (CU-AU-EFI-05).
- **Flujos alternativos:**
  - FA-01 Mientras la verificación esté Pendiente, se pueden retirar archivos adjuntados. Adjuntar o retirar un archivo no guarda un borrador de la evaluación.
  - FA-02 Finaliza un Coordinador o Propietario autorizado distinto del asignado: se conserva quién finalizó.
  - FA-03 La fecha de evaluación es anterior o posterior a la programada, sin superar la fecha actual de Lima: se admite.
  - FA-04 ACR no está disponible tras un cierre ya registrado: no se exige consultarlo para finalizar; hacerlo obligatorio está por validar (Anexo B, B-44).
- **Flujos de excepción:**
  - FE-01 Falta el resultado, la fecha, el detalle o la evidencia: se indica qué completar y sigue Pendiente.
  - FE-02 Fecha de evaluación posterior a la fecha actual de Lima o detalle de más de 1000 palabras: no finaliza.
  - FE-03 Archivo de otro formato, de más de 10 MB o sexto archivo: se rechaza.
  - FE-04 Falla la incorporación de un archivo: no cuenta como evidencia; sin al menos una confirmada no se finaliza.
  - FE-05 Falta el responsable o la fecha, o el usuario ya no tiene la asignación o el permiso al confirmar: no se permite.
  - FE-06 La verificación ya fue concluida por otro usuario: no se genera otra conclusión.
- **Postcondiciones:** verificación Eficaz o No eficaz, de solo consulta: no se agregan, sustituyen ni retiran evidencias, ni se corrige, elimina o reabre. No existen estados intermedios. Guardar sin finalizar y lo que se conserva al salir sin finalizar están por definir (Anexo B, B-44).
- **Entidades involucradas:** Verificación de eficacia, Evidencia de eficacia.

### Dominio EFI · Eficacia – Casos de sistema

#### CU-AU-EFI-01 · Crear la verificación de eficacia al recibir el cierre

- **Actor:** Sistema, a partir del módulo ACR.
- **Dominio:** EFI · Eficacia.
- **Pantallas:** ninguna.
- **Reglas:** RN-AU-EFI-01, RN-AU-EFI-02, RN-AU-EFI-10, RN-AU-EFI-15.
- **Precondiciones:** ACR comunica el cierre funcional de un expediente de un hallazgo de Auditorías o de SIGTASA SSOMA, que acredita el plan de acción ejecutado por completo y las revisiones concluidas. La aprobación del plan, una aprobación parcial de evidencias o el registro de una acción ejecutada no son ese cierre.
- **Flujo principal:**
  1. EFI identifica inequívocamente el hallazgo y su versión.
  2. Comprueba que el código del expediente no esté vinculado a otra versión.
  3. Determina, según la norma, el tipo y la procedencia, si el tratamiento exige eficacia.
  4. Crea la verificación Pendiente, vinculada al código del expediente y a la versión del hallazgo.
- **Flujos alternativos:**
  - FA-01 El tratamiento no exige eficacia: no se crea. En BASC exigen eficacia las no conformidades, no las observaciones ni las oportunidades de mejora; en SIGTASA SSOMA aplica en Medio Ambiente y no en Seguridad y Salud en el Trabajo, exclusión que no se extiende a los hallazgos de auditorías ISO 45001. Las demás configuraciones están pendientes (Anexo B, B-32).
  - FA-02 Cierre repetido, antes o después de asignar o de concluir: se conserva la verificación con su asignación, fecha, resultado y estado; una concluida no se reactiva.
  - FA-03 Versión sucesora: su expediente genera una verificación nueva; la anterior no cambia.
  - FA-04 Cierre de una versión anterior: solo afecta a su propia verificación, sin efectos en la vigente.
- **Flujos de excepción:**
  - FE-01 No se identifica el hallazgo o la versión, o el código del expediente está vinculado a otra versión: no se crea ni se asocia por aproximación; la incidencia se registra para regularizarla (Anexo B, B-54).
  - FE-02 Falla transitoria: se reintenta sin duplicar.
- **Postcondiciones:** como máximo una verificación por código de expediente y por versión. Crearla no habilita por sí sola la evaluación. La identidad del expediente de una sucesora de SIGTASA SSOMA sigue pendiente (Anexo B, B-39).
- **Entidades involucradas:** Verificación de eficacia, Hallazgo.

#### CU-AU-EFI-05 · Comunicar la conclusión de la eficacia

- **Actor:** Sistema, al finalizar la evaluación.
- **Dominio:** EFI · Eficacia.
- **Pantallas:** ninguna.
- **Reglas:** RN-AU-EFI-09, RN-AU-EFI-12, RN-AU-EFI-14.
- **Precondiciones:** verificación recién concluida.
- **Flujo principal:**
  1. Con la conclusión ya registrada de forma definitiva, EFI publica una sola conclusión con la verificación, el hallazgo, su versión, el código del expediente, el resultado, la fecha de evaluación y quién finalizó.
  2. Cesan de inmediato los recordatorios y el Coordinador de la norma recibe el resultado (CU-AU-EFI-06), sin esperar a HAL.
  3. HAL aplica su efecto: si es Eficaz, la registra en la versión evaluada; si es No eficaz, cierra esa versión y crea una sola sucesora (CU-AU-HAL-09).
- **Flujos alternativos:**
  - FA-01 Hallazgo de SIGTASA SSOMA en Medio Ambiente: ningún resultado cierra ni modifica el incidente o accidente. La comunicación o consulta del resultado es una propuesta sin contrato homologado (Anexo B, B-45).
  - FA-02 No eficaz: la sucesora tendrá su propio expediente y, cuando corresponda, su propia verificación; la anterior conserva conclusión, evidencias y trazabilidad (Anexo B, B-35, B-38 y B-39).
- **Flujos de excepción:**
  - FE-01 Comunicación repetida: no duplica la conclusión ni la sucesora y no afecta a la versión vigente.
  - FE-02 HAL no puede completar su efecto: la verificación sigue concluida; el efecto queda identificado como pendiente para completarlo o regularizarlo, y los avisos no lo presentan como completado.
  - FE-03 Falla un aviso: no revierte la conclusión ni detiene el efecto en HAL.
- **Postcondiciones:** el resultado queda registrado una sola vez y la verificación no vuelve a Pendiente. EFI no modifica estados de HAL ni crea expedientes ACR.
- **Entidades involucradas:** Verificación de eficacia, Hallazgo.

#### CU-AU-EFI-06 · Avisar y recordar la verificación pendiente

- **Actor:** Sistema.
- **Dominio:** EFI · Eficacia.
- **Pantallas:** ninguna.
- **Reglas:** RN-AU-EFI-12, RN-AU-EFI-13.
- **Precondiciones:** asignación, reasignación, reprogramación o conclusión registrada, o recordatorio que corresponde emitir. Es el único caso que genera los avisos de eficacia.
- **Flujo principal:**
  1. Aviso de asignación inicial al responsable.
  2. Recordatorio periódico al responsable vigente mientras la verificación esté Pendiente; su inicio y periodicidad están por definir (Anexo B, B-43).
  3. Antes de enviar o reintentar un aviso al responsable, comprueba que la verificación sigue Pendiente y que el destinatario sigue siendo el responsable vigente.
- **Flujos alternativos:**
  - FA-01 Reasignación: avisa al nuevo responsable; el anterior deja de recibir recordatorios.
  - FA-02 Reprogramación: actualiza los avisos con la nueva fecha.
  - FA-03 Conclusión: cesan de inmediato los recordatorios, aunque HAL tenga efectos pendientes, y el Coordinador de la norma recibe el aviso del resultado.
- **Flujos de excepción:**
  - FE-01 Falla un envío: no cambia la verificación.
  - FE-02 Reintento de un recordatorio tras concluir o reasignar: no se envía.
- **Postcondiciones:** ningún estado cambia. Los límites del semáforo no determinan los envíos.
- **Entidades involucradas:** Verificación de eficacia, Asignación de verificador.

### Dominio ADT · Auditores – Casos de usuario

#### CU-AU-ADT-01 · Consultar auditores e indicadores

- **Actor:** Coordinador o Propietario de Norma.
- **Dominio:** ADT · Auditores.
- **Pantallas:** listados de Gestión de Auditores y de Evaluación de auditores, y perfil del auditor.
- **Reglas:** RN-AU-ADT-15, RN-AU-ADT-14, RN-AU-ADT-17, RN-AU-ADT-13.
- **Precondiciones:** el usuario tiene acceso al módulo. No se exige que existan auditores o evaluaciones en su alcance.
- **Flujo principal:**
  1. El usuario abre Gestión de Auditores o Evaluación de auditores.
  2. El sistema muestra lo correspondiente a sus normas autorizadas.
  3. El usuario filtra y pagina.
  4. El sistema distingue, sin contadores manuales:
     - auditores activos por norma: fichas Activas con habilitación Vigente en la norma, cada persona una sola vez aunque sea Auditor Líder y Auditor;
     - auditorías de cada auditor: auditorías distintas con participación efectiva, que no aumentan por recibir más de una evaluación sobre la misma;
     - evaluaciones pendientes y finalizadas, y resultados de desempeño.
  5. El usuario abre el perfil: ficha, habilitaciones, certificados, experiencia declarada y auditorías finalizadas, obtenidas de PLA.
- **Flujos alternativos:**
  - FA-01 Auditor inactivo: se consulta con su historial y evaluaciones.
  - FA-02 Evaluación desaprobada: queda en el historial, visible para el Coordinador y el Propietario.
- **Flujos de excepción:**
  - FE-01 Norma no autorizada: «No tiene permiso para realizar esta operación.».
  - FE-02 Sin resultados: listado vacío con «No se encontraron registros.».
  - FE-03 PLA no disponible: se informa que las participaciones no están disponibles; los datos de la ficha se consultan igualmente.
- **Postcondiciones:** la consulta no modifica datos. El número de auditorías no equivale al de evaluaciones y la experiencia declarada no cuenta como participación registrada en NOVA. No se define otra fórmula de desempeño (Anexo B, B-48). Las solicitudes pendientes no tienen semáforo definido (Anexo B, B-49).
- **Entidades involucradas:** Auditor, Habilitación, Formación, Experiencia, Solicitud de evaluación, Evaluación de auditor.

#### CU-AU-ADT-02 · Mantener la ficha y las habilitaciones

- **Actor:** Coordinador o Propietario de Norma (provisional, Anexo B, B-47).
- **Dominio:** ADT · Auditores.
- **Pantallas:** registro y modificación de la ficha del auditor.
- **Reglas:** RN-AU-ADT-01, RN-AU-ADT-02, RN-AU-ADT-03, RN-AU-ADT-17.
- **Precondiciones:** la persona es un trabajador de TASA registrado en Tablas generales.
- **Flujo principal (crear una ficha):**
  1. El usuario busca y selecciona a un trabajador sin ficha.
  2. El sistema muestra nombres, cargo y Unidad Operativa del maestro de trabajadores como datos de consulta; la Unidad Operativa es informativa.
  3. El usuario agrega una o más habilitaciones por norma y función (Auditor Líder o Auditor), solo de sus normas.
  4. Guarda. El sistema registra la ficha Activa y sus habilitaciones Vigentes.
- **Flujos alternativos:**
  - FA-01 Agregar habilitaciones a una ficha existente: se abre la misma y no se crea otra. El estado de la ficha no cambia: una ficha Inactiva no se reactiva.
  - FA-02 Retirar una habilitación: afecta solo esa norma y función; no inactiva al auditor ni toca las demás habilitaciones.
  - FA-03 El auditor trabaja en otra Unidad Operativa: no restringe su participación.
- **Flujos de excepción:**
  - FE-01 Falta un campo obligatorio, señalado con «*», o la habilitación: se indica cuál.
  - FE-02 Misma función en la misma norma ya vigente: no se repite.
  - FE-03 Habilitación de una norma no autorizada al usuario: no se permite modificarla.
  - FE-04 Persona que no es trabajador de TASA: no se puede registrar.
- **Postcondiciones:** una sola ficha por persona. El trabajador, su usuario de NOVA Seguridad, la ficha profesional, las habilitaciones y las participaciones en auditorías son conceptos distintos; registrar una ficha no crea usuarios ni perfiles. El Observador no requiere ficha ni habilitación (Anexo B, B-53). Están por definir el retiro de la última habilitación vigente, sin efecto automático sobre el estado de la ficha; la recuperación de una habilitación retirada, y la administración de los datos generales compartidos y la información de otras normas que se muestra (Anexo B, B-47).
- **Entidades involucradas:** Auditor, Habilitación.

#### CU-AU-ADT-03 · Registrar formación y experiencia

- **Actor:** Coordinador o Propietario de Norma (provisional, Anexo B, B-47).
- **Dominio:** ADT · Auditores.
- **Pantallas:** ficha del auditor, certificados y experiencia.
- **Reglas:** RN-AU-ADT-05, RN-AU-ADT-06, RN-AU-ADT-17.
- **Precondiciones:** existe la ficha. El permiso para registrar, modificar o dar de baja un certificado o una experiencia considera su norma.
- **Flujo principal:**
  1. El usuario agrega un certificado con norma, curso (Interpretación de la norma o Auditor interno), tipo (Capacitación o Actualización), fecha de inicio, fecha de fin y documento en foto o PDF, de hasta 10 MB.
  2. El sistema guarda el documento en el Repositorio Digital y registra el certificado.
  3. El usuario lo consulta con «Ver certificado» y puede descargarlo.
- **Flujos alternativos:**
  - FA-01 Registrar experiencia, que es opcional: norma, función desempeñada, fecha de inicio, fecha de fin y documento de sustento de hasta 10 MB (Anexo B, B-50).
  - FA-02 Dar de baja un certificado o una experiencia: baja lógica que conserva el documento y el historial.
- **Flujos de excepción:**
  - FE-01 Falta un dato obligatorio o la fecha de fin es anterior a la de inicio: se señala.
  - FE-02 Archivo de otro formato en el certificado o de más de 10 MB: se rechaza.
  - FE-03 Falla la carga del documento: no se registra el certificado ni la experiencia.
  - FE-04 Certificado o experiencia de una norma no autorizada al usuario: no se permite registrarlo, modificarlo ni darlo de baja.
- **Postcondiciones:** la experiencia declarada no altera el historial de auditorías de NOVA. La baja conserva la trazabilidad y no modifica las habilitaciones. Los formatos foto o PDF corresponden al certificado; los del documento de experiencia no están establecidos (Anexo B, B-50). La administración de la información compartida entre normas está por definir (Anexo B, B-47).
- **Entidades involucradas:** Formación, Experiencia, Auditor.

#### CU-AU-ADT-04 · Inactivar y reactivar un auditor

- **Actor:** Coordinador o Propietario de Norma (provisional, Anexo B, B-47).
- **Dominio:** ADT · Auditores.
- **Pantallas:** listado y ficha del auditor.
- **Reglas:** RN-AU-ADT-04, RN-AU-ADT-17.
- **Precondiciones:** existe la ficha y sus habilitaciones son de una sola norma, autorizada al usuario. La inactivación es global sobre la ficha y es distinta del retiro de una habilitación (CU-AU-ADT-02).
- **Flujo principal:**
  1. El usuario elige inactivar una ficha Activa.
  2. Escribe el motivo y confirma.
  3. El sistema la deja Inactiva y deja de ofrecerla para nuevas asignaciones.
- **Flujos alternativos:**
  - FA-01 Reactivar: la ficha vuelve a Activa y se ofrece según sus habilitaciones vigentes; las retiradas no se restablecen.
  - FA-02 Auditor con auditorías en curso: no cambian sus participaciones ni se reasigna automáticamente; advertir al Coordinador es una propuesta (Anexo B, B-51).
- **Flujos de excepción:**
  - FE-01 Sin motivo: no se inactiva.
  - FE-02 Usuario sin facultad: «No tiene permiso para realizar esta operación.».
  - FE-03 Ficha habilitada en varias normas: la inactivación y la reactivación globales permanecen restringidas; tener autorizada una de las normas no las concede (Anexo B, B-47).
- **Postcondiciones:** se conservan historial, participaciones, evaluaciones y solicitudes, incluidas las pendientes.
- **Entidades involucradas:** Auditor, Habilitación.

#### CU-AU-ADT-06 · Responder la evaluación de un auditor

- **Actor:** Evaluador de Auditor designado; Coordinador o Propietario de Norma, solo para consultar.
- **Dominio:** ADT · Auditores.
- **Pantallas:** mis evaluaciones y formulario de evaluación.
- **Reglas:** RN-AU-ADT-08, RN-AU-ADT-09, RN-AU-ADT-10, RN-AU-ADT-11, RN-AU-ADT-14, RN-AU-ADT-16.
- **Precondiciones:**
  - Para responder y finalizar: solicitud Pendiente que designa al usuario. No se requiere un perfil de la norma.
  - Para consultar, descargar o imprimir: evaluación Finalizada y usuario que fue su evaluador designado, o Coordinador o Propietario de la norma.
- **Flujo principal (responder):**
  1. El evaluador abre sus evaluaciones desde el módulo y selecciona una.
  2. El sistema muestra la auditoría, el evaluado y el cuestionario de la versión asociada a la solicitud, con la escala validada para su norma.
  3. El evaluador califica cada criterio y puede comentar.
  4. Pulsa «Finalizar».
  5. El sistema revalida la designación y el estado, suma el puntaje y determina el resultado. El umbral aplica solo a BASC e ISO 9001: Aprobado con 42 o más y Desaprobado con 41 o menos.
  6. Registra la evaluación, deja la solicitud Finalizada y comunica el hecho (CU-AU-ADT-07).
- **Flujos alternativos:**
  - FA-01 Guardar sin finalizar (propuesta, Anexo B, B-72): conserva el avance, la solicitud sigue Pendiente y no se publica nada.
  - FA-02 Consultar, descargar o imprimir una finalizada: no permite modificarla; el documento conserva el año de la evaluación y el nombre del archivo.
  - FA-03 ISO 14001 o ISO 45001 sin umbral validado: no se usa el de 42 puntos ni se determina Aprobado o Desaprobado; la forma de concluirlas está por definir (Anexo B, B-48).
- **Flujos de excepción:**
  - FE-01 Criterios sin responder o puntaje fuera de límites: se indican y no finaliza.
  - FE-02 Resultado Desaprobado sin comentario: no finaliza, porque el comentario es obligatorio.
  - FE-03 Usuario no designado, incluido el Coordinador o el Propietario que no lo esté: no puede responder.
  - FE-04 La solicitud ya se finalizó o cambió la asignación antes de confirmar: no se registra.
- **Postcondiciones:** como máximo una evaluación por solicitud. El puntaje, el resultado de la evaluación y el estado de la solicitud son independientes. Una desaprobación no inactiva al auditor ni retira habilitaciones. Impedir la autoevaluación es una propuesta (Anexo B, B-51).
- **Entidades involucradas:** Solicitud de evaluación, Evaluación de auditor, Cuestionario, Criterio, Respuesta.

### Dominio ADT · Auditores – Casos de sistema

#### CU-AU-ADT-05 · Crear solicitudes de evaluación de auditores

- **Actor:** Sistema, a partir de PLA.
- **Dominio:** ADT · Auditores.
- **Pantallas:** ninguna.
- **Reglas:** RN-AU-ADT-07, RN-AU-ADT-08, RN-AU-ADT-16.
- **Precondiciones:** PLA comunica «Evaluación de auditor solicitada» al enviar el informe.
- **Flujo principal:**
  1. ADT identifica la participación evaluada y el evaluador, que debe ser un usuario identificable; su autorización para responder nace de esta asignación expresa.
  2. Comprueba que la participación sea efectiva, de Auditor Líder o Auditor, y que el evaluador no sea la persona evaluada (provisional, Anexo B, B-51).
  3. Crea la solicitud Pendiente y le asocia la versión vigente del cuestionario (Anexo B, B-48).
  4. Comunica la solicitud (CU-AU-ADT-07).
- **Flujos alternativos:**
  - FA-01 Auditor reasignado antes del envío: se evalúa si tuvo participación efectiva (Anexo B, B-24).
  - FA-02 Reenvío intencional del informe al mismo evaluador sobre la misma participación: no crea otra solicitud; si sigue Pendiente, se le vuelve a avisar, y si está Finalizada no se reactiva.
  - FA-03 Reenvío sin evaluación: no crea solicitudes.
  - FA-04 Reintento técnico de la misma operación: no duplica solicitudes ni avisos.
- **Flujos de excepción:**
  - FE-01 Observador, integrante sin participación efectiva o autoevaluación: no se crea la solicitud.
  - FE-02 Otro evaluador sobre la misma participación (Anexo B, B-52): si hay una solicitud Pendiente, adicionar o sustituir está por definir; si hay una evaluación Finalizada, no se reemplaza, elimina ni reactiva, y está por definir si se admite otra independiente.
  - FE-03 Falla transitoria: se completa sin duplicar y sin volver a enviar el informe.
  - FE-04 Sin cuestionario aplicable a la norma: no se usa el de otra; el efecto queda identificado como pendiente para regularizarlo y completarlo sin exigir un nuevo envío del informe (Anexo B, B-48 y B-54).
  - FE-05 Evaluador no identificable: el efecto queda pendiente para su regularización (Anexo B, B-54).
- **Postcondiciones:** una solicitud por participación efectiva y evaluador designado (Anexo B, B-52 y B-69), o el efecto identificado como pendiente. PLA no envía el aviso de evaluación.
- **Entidades involucradas:** Solicitud de evaluación, Cuestionario.

#### CU-AU-ADT-07 · Recordar y notificar evaluaciones

- **Actor:** Sistema; Coordinador de Norma en el recordatorio manual.
- **Dominio:** ADT · Auditores.
- **Pantallas:** listado de Evaluación de auditores, para el recordatorio manual.
- **Reglas:** RN-AU-ADT-12, RN-AU-ADT-13, RN-AU-ADT-07, RN-AU-ADT-17.
- **Precondiciones:** solicitud registrada, reenviada, pendiente de recordar o finalizada. Es el único caso que genera los avisos de evaluación de auditores.
- **Flujo principal:**
  1. Aviso inicial: informa al evaluador de su solicitud.
  2. Recordatorio automático: mientras siga Pendiente, le recuerda cada mes (provisional, Anexo B, B-05) con el código y la fecha de la auditoría.
  3. Antes de enviar o reintentar, comprueba que la solicitud sigue Pendiente.
- **Flujos alternativos:**
  - FA-01 Aviso por reenvío: tras un reenvío intencional del informe, se vuelve a avisar si la solicitud sigue Pendiente.
  - FA-02 Recordatorio manual: el sistema valida que la solicitud sea de una norma autorizada al Coordinador y lo envía; si el Propietario puede hacerlo está por confirmar (Anexo B, B-05).
  - FA-03 Aviso del resultado: al finalizar, cesan los recordatorios y el Coordinador de la norma recibe el resultado, en verde si aprobó y en rojo si desaprobó, con evaluador, evaluado, Unidad Operativa (la «planta» que pide la bitácora), auditoría, fecha de auditoría y fecha de evaluación.
- **Flujos de excepción:**
  - FE-01 Falla un envío: no cambia la solicitud ni la evaluación. Si falla el aviso del resultado, los recordatorios cesan igualmente.
  - FE-02 Recordatorio de una solicitud ya finalizada: no se envía.
  - FE-03 Recordatorio manual sobre una norma no autorizada: «No tiene permiso para realizar esta operación.».
  - FE-04 Reintento técnico de un aviso ya enviado: no se duplica.
- **Postcondiciones:** ningún estado cambia. Los colores de Aprobado y Desaprobado expresan el resultado y no son un semáforo de plazo; no hay semáforo temporal ni estado Vencido (Anexo B, B-49).
- **Entidades involucradas:** Solicitud de evaluación, Evaluación de auditor.

## 5.2 Diagramas de flujo

### Dominio PRO

#### CU-AU-PRO-01 · Generar el programa anual

```mermaid
flowchart TD
    A([Primer día del año]) --> B[Recorrer especialidades]
    B --> C{¿Existe el programa del año?}
    C -- Sí --> D[Conservar el existente]
    C -- No --> E[Crear programa en Creado]
    E --> F{¿Falló?}
    F -- Sí --> G[Reintentar sin duplicar]
    F -- No --> H([Programa disponible])
    D --> H
    G --> C
```

#### CU-AU-PRO-02 · Consultar programas y auditorías

```mermaid
flowchart TD
    A([Abrir Programas de auditorías]) --> B{¿Ver históricos?}
    B -- Sí --> C[Programas anteriores: sin crear ni modificar el programa]
    C --> K[Las auditorías pendientes se operan según estado y permisos]
    B -- No --> D[Programas del año actual y anterior]
    D --> E{¿Filtros válidos?}
    E -- No --> F[Rango inválido]
    E -- Sí --> G{¿Hay resultados?}
    G -- No --> H[No se encontraron registros]
    G -- Sí --> I[Abrir programa]
    I --> J[Listar las auditorías del ámbito autorizado, detalle e historial]
```

#### CU-AU-PRO-03 · Registrar una auditoría

```mermaid
flowchart TD
    A([Nueva auditoría]) --> B{¿Dentro del plazo?}
    B -- No --> X[No se admiten auditorías nuevas]
    B -- Sí --> C[Ingresar datos y pulsar Crear]
    C --> D{¿Datos válidos?}
    D -- No --> E[Mostrar error y conservar datos]
    E --> C
    D -- Sí --> F{¿Coincide con otra norma en las fechas?}
    F -- Sí --> G{¿Continuar?}
    G -- No --> H[Limpiar rango de fechas]
    H --> C
    G -- Sí --> I{¿Confirmar registro?}
    F -- No --> I
    I -- No --> C
    I -- Sí --> J[Asignar correlativo y código]
    J --> K([Auditoría en Creado])
```

#### CU-AU-PRO-04 · Finalizar el registro

```mermaid
flowchart TD
    A{¿Hay auditorías pendientes?} -- No --> B[Botón deshabilitado]
    A -- Sí --> C[Finalizar presentación]
    C --> D{¿Confirmar?}
    D -- No --> E([Sin cambios])
    D -- Sí --> F[Presentar las pendientes del ámbito y enviarlas a EVA]
    F --> G{¿Notificación enviada?}
    G -- No --> H[Reintentar sin duplicar]
    G -- Sí --> I([Presentación finalizada])
    H --> I
```

#### CU-AU-PRO-05 · Corregir una auditoría observada

```mermaid
flowchart TD
    A([Auditoría observada]) --> B[Ver observación y modificar]
    B --> C{¿Cambió algún dato?}
    C -- No --> D[Exigir al menos un cambio]
    D --> B
    C -- Sí --> E{¿Datos modificados válidos?}
    E -- No --> B
    E -- Sí --> F[Confirmar modificación]
    F --> G[Evaluación Corregido y sumar corrección]
    G --> I{¿Estaba Reprogramada?}
    I -- Sí --> J[Conservar Reprogramada y plan hasta aprobar]
    I -- No --> H([Disponible para nueva ronda])
    J --> H
```

#### CU-AU-PRO-06 · Modificar o reprogramar

```mermaid
flowchart TD
    A([Modificar]) --> B{¿Informe finalizado?}
    B -- Sí --> X[Edición bloqueada]
    B -- No --> C{¿Altera el flujo?}
    C -- No --> D[Guardar sin motivo ni nueva evaluación]
    C -- Sí --> E{¿Motivo ingresado?}
    E -- No --> F[Exigir motivo]
    F --> E
    E -- Sí --> G{¿Estaba aprobada?}
    G -- No --> H[Guardar con motivo]
    G -- Sí --> I[Corregido y Reprogramada]
    I --> J{¿EVA aprueba?}
    J -- Sí --> K[Actualizar plan y avisos según impacto]
    J -- No --> L[Observado: corregir según CU-AU-PRO-05]
```

#### CU-AU-PRO-07 · Suspender y reanudar

```mermaid
flowchart TD
    P{¿Coordinador o Propietario de la norma?} -- No --> R[Rechazar]
    P -- Sí --> A{¿Suspendida?}
    A -- No --> B{¿Asignada, En Atención o Por Ejecutar?}
    B -- No --> X[No admite suspensión]
    B -- Sí --> C[Confirmar suspensión]
    C --> D([Suspendida: sin avisos, planificación y ejecución bloqueadas])
    A -- Sí --> E[Confirmar reanudación]
    E --> F[Restituir estado anterior y fechas originales]
    F --> G([Habilitar lo que corresponde al estado y emitir un solo aviso])
```

#### CU-AU-PRO-08 · Eliminar

```mermaid
flowchart TD
    A([Eliminar]) --> B{¿Informe finalizado?}
    B -- Sí --> X[Operación bloqueada]
    B -- No --> C{¿Externa con hallazgos?}
    C -- Sí --> Y[Operación bloqueada]
    C -- No --> D{¿Confirmar?}
    D -- No --> E([Sin cambios])
    D -- Sí --> R{¿Las condiciones se mantienen?}
    R -- No --> X
    R -- Sí --> F[Baja lógica, detener avisos y conservar referencias]
    F --> G([Recalcular programa])
```

#### CU-AU-PRO-09 · Reabrir

```mermaid
flowchart TD
    A([Reabrir auditoría]) --> B{¿Es el Auditor Líder?}
    B -- No --> X[Rechazar]
    B -- Sí --> C{¿Motivo ingresado?}
    C -- No --> D[Exigir motivo]
    D --> C
    C -- Sí --> E([Ejecutada, informe habilitado para corrección])
```

#### CU-AU-PRO-10 · Actualizar estado por hitos

```mermaid
flowchart TD
    A([Hito recibido]) --> R{¿Ya se procesó?}
    R -- Sí --> S([Sin efectos adicionales])
    R -- No --> B{¿Compatible con el estado actual?}
    B -- No --> C[Registrar incidencia y regularizar sin cambiar estado]
    B -- Sí --> D{¿Externa aprobada?}
    D -- Sí --> E([No aplica])
    D -- No --> F[Aplicar transición]
    F --> G([Estado actualizado])
```

### Dominio EVA

#### CU-AU-EVA-01 · Consultar programas por evaluar

```mermaid
flowchart TD
    A([Abrir Evaluación de Auditorías Programadas]) --> B[Mostrar programas de las especialidades del Propietario]
    B --> C{¿Ver históricos?}
    C -- Sí --> D[Mostrar programas históricos]
    C -- No --> E[Filtrar y revisar el listado]
    D --> E
    E --> F([Abrir programa: Evaluar o Ver auditorías])
```

#### CU-AU-EVA-02 · Evaluar y finalizar la evaluación

```mermaid
flowchart TD
    A([Abrir auditorías del programa]) --> P{¿Hay presentadas pendientes de sus normas?}
    P -- No --> N([Solo consulta: sin Aprobar, Observar ni Finalizar])
    P -- Sí --> B{¿Qué acción realiza?}
    B -- Aprobar o Todos --> D[Guardar decisión preliminar]
    B -- Observar --> C{¿Observación vacía o mayor a 700 palabras?}
    C -- Sí --> C1[Mostrar error y no guardar]
    C1 --> B
    C -- No --> D
    D --> S{¿Qué sigue?}
    S -- Otra decisión --> B
    S -- Salir sin finalizar --> T([Conservar decisiones preliminares, sin efecto])
    S -- Finalizar evaluación --> F{¿Faltan decisiones de sus normas?}
    F -- Sí --> G[Indicar cuántas y cuáles faltan]
    G --> B
    F -- No --> J{¿Confirma?}
    J -- No --> B
    J -- Sí --> H{¿Permisos, estados y decisiones siguen válidos?}
    H -- No --> I([No finalizar y revisar lo modificado])
    H -- Sí --> K[Cerrar rondas y actualizar auditorías y programa]
    K --> L[Publicar eventos y aplicar efectos de la aprobación]
    L --> M([Avisar una vez a cada Coordinador y mostrar resultado])
```

### Dominio PLA

#### CU-AU-PLA-01 · Asignar y reasignar el equipo auditor

```mermaid
flowchart TD
    A([Designar en auditoría interna aprobada]) --> P{¿Coordinador o Propietario de la norma y no Suspendida?}
    P -- No --> X([No disponible])
    P -- Sí --> B[Mostrar auditores habilitados y, para Observador, trabajadores]
    B --> C[Seleccionar Líder y, si corresponde, Auditores y Observadores]
    C --> D{¿Un solo Líder y una función por persona?}
    D -- No --> E[Mostrar error]
    E --> C
    D -- Sí --> F{¿Confirma?}
    F -- No --> C
    F -- Sí --> G{¿Es la asignación inicial?}
    G -- Sí --> H[Guardar equipo y pasar a Asignado]
    G -- No --> I[Guardar cambios sin motivo ni cambio de estado]
    H --> J([Avisar a cada integrante])
    I --> J
```

#### CU-AU-PLA-02 · Elaborar y finalizar el plan de auditoría

```mermaid
flowchart TD
    A([Abrir Plan de Auditoría]) --> Z{¿Suspendida?}
    Z -- Sí --> Y([Solo consulta])
    Z -- No --> Q{¿Qué acción?}
    Q -- Cambiar fecha, Coordinador o Propietario, plan no finalizado --> R[Ingresar fechas y motivo]
    R --> S([Reprogramada hasta aprobación de EVA])
    Q -- Elaborar, Auditor Líder, plan no finalizado --> B[Objetivo y alcance según norma, procesos y actividades]
    B --> C{¿Guardar o finalizar?}
    C -- Guardar --> D{¿Valores válidos?}
    D -- No --> E[Mostrar error]
    E --> B
    D -- Sí --> F([Plan En elaboración])
    C -- Finalizar --> R2{¿Reprogramada?}
    R2 -- Sí --> Y2([Finalización no disponible])
    R2 -- No --> G{¿Completo y válido?}
    G -- No --> E
    G -- Sí --> H{¿Confirma?}
    H -- No --> B
    H -- Sí --> I([Plan Finalizado, Por Ejecutar y vista previa])
```

#### CU-AU-PLA-03 · Enviar el plan de auditoría

```mermaid
flowchart TD
    A([Enviar Plan]) --> P{¿Finalizado y no Reprogramada ni Suspendida?}
    P -- No --> X([Envío no disponible])
    P -- Sí --> B[Agregar destinatarios]
    B --> C{¿Hay al menos uno?}
    C -- No --> D[Mostrar error]
    D --> B
    C -- Sí --> E[Generar y conservar el documento]
    E --> F([Enviar sin cambiar estados])
```

#### CU-AU-PLA-04 · Registrar y descargar la asistencia

```mermaid
flowchart TD
    A([Abrir Listado de Asistentes]) --> P{¿Auditor Líder asignado, o Coordinador o Propietario de la norma?}
    P -- No --> X([Sin acceso])
    P -- Sí --> B[Elegir auditoría y reunión]
    B --> C{¿Es Auditor Líder, informe sin finalizar y no Suspendida?}
    C -- No --> D([Consultar y descargar])
    C -- Sí --> E[Agregar trabajadores o externos]
    E --> F{¿Vacío o repetido?}
    F -- Sí --> G[Mostrar error]
    G --> E
    F -- No --> H[Guardar asistencia]
    H --> D
```

#### CU-AU-PLA-05 · Elaborar y finalizar el informe

```mermaid
flowchart TD
    A([Abrir informe]) --> P{¿Plan Finalizado y no Reprogramada ni Suspendida?}
    P -- No --> X([Elaboración no disponible])
    P -- Sí --> Q{¿Informe finalizado?}
    Q -- Sí --> Y([Solo consulta salvo reapertura])
    Q -- No --> B[Ajustar actividades dentro del periodo]
    B --> C[Clasificar resultados y describir hallazgos]
    C --> D{¿Guardar o finalizar?}
    D -- Guardar --> E([Informe En elaboración y auditoría Ejecutada])
    D -- Finalizar --> F{¿Resultados completos?}
    F -- No --> G[Indicar lo que falta]
    G --> C
    F -- Sí --> H{¿Confirma?}
    H -- No --> C
    H -- Sí --> I[Finalizar informe y auditoría]
    I --> J{¿HAL confirma los vínculos?}
    J -- Sí --> K([Mostrar hallazgos vinculados])
    J -- No --> L([Incorporación pendiente de completar])
```

#### CU-AU-PLA-06 · Enviar o reenviar el informe

```mermaid
flowchart TD
    A([Enviar Informe finalizado]) --> C[Agregar destinatarios y, para evaluadores, participaciones]
    C --> D{¿Hay destinatarios y cada evaluador tiene participación válida?}
    D -- No --> E[Mostrar error]
    E --> C
    D -- Sí --> F{¿Primer envío sin solicitud de evaluación?}
    F -- Sí --> E
    F -- No --> G[Generar, conservar y enviar el documento]
    G --> H([Comunicar solicitudes a ADT, que registra y avisa])
```

### Dominio HAL

#### CU-AU-HAL-01 · Consultar hallazgos

```mermaid
flowchart TD
    A([Abrir Hallazgos]) --> B[Aplicar alcance por perfil y por asignación]
    B --> C[Filtrar y paginar]
    C --> D{¿Hay resultados?}
    D -- No --> E([Listado vacío])
    D -- Sí --> F[Abrir detalle]
    F --> G{¿Dentro del alcance?}
    G -- No --> H([No tiene permiso])
    G -- Sí --> I[Mostrar datos, documentos y versiones]
    I --> J{¿Expediente o derivación?}
    J -- Sin expediente --> K([Solo datos del hallazgo])
    J -- Pendiente de derivar --> L([Mostrar motivo a Coordinador y Propietario])
    J -- Con expediente --> M{¿ACR disponible?}
    M -- No --> N([Informar no disponible y conservar la consulta])
    M -- Sí --> O([Mostrar resumen del contrato ACR])
```

#### CU-AU-HAL-02 · Registrar un hallazgo

```mermaid
flowchart TD
    A([Registrar hallazgo]) --> B[Ingresar datos de la norma autorizada]
    B --> C{¿Datos completos y catálogos habilitados?}
    C -- No --> D[Señalar campos]
    D --> B
    C -- Sí --> K{¿Auditoría externa como fuente?}
    K -- Sí --> L{¿Aprobada, no eliminada y compatible?}
    L -- No --> D
    L -- Sí --> E{¿Responsable reconocido y activo?}
    K -- No --> E
    E -- Sí --> F[Crear Asignado y notificar al responsable]
    E -- No o sin responsable --> G[Crear Pendiente y avisar al Coordinador, propuesta B-41]
    F --> H([Hallazgo registrado])
    G --> H
```

#### CU-AU-HAL-03 · Cargar hallazgos masivamente

```mermaid
flowchart TD
    A([Carga Masiva]) --> B{¿Plantilla Excel con filas?}
    B -- No --> C([Rechazar archivo])
    B -- Sí --> D[Validar filas]
    D --> E{¿Norma, tipos, Unidad Operativa, completas y sin duplicados?}
    E -- No --> F([Informar filas y no registrar])
    E -- Sí --> G[Vista previa]
    G --> H{¿Confirma y Cargar?}
    H -- Cancelar --> P{¿Confirma cancelar?}
    P -- No --> G
    P -- Sí --> I([Salir sin registrar])
    H -- Confirmar --> J{¿Datos y permisos vigentes?}
    J -- No --> F
    J -- Sí --> K{¿Registro correcto?}
    K -- No --> M([No queda ningún hallazgo])
    K -- Sí --> N([Lote registrado y avisos])
```

#### CU-AU-HAL-04 · Modificar o eliminar un hallazgo

```mermaid
flowchart TD
    A([Abrir hallazgo]) --> B{¿Propietario o Coordinador de la norma?}
    B -- No --> C([No tiene permiso])
    B -- Sí --> D{¿Operación elegida?}
    D -- Modificar --> E{¿Dato editable según procedencia y dependencias?}
    E -- No --> F([Dato de solo lectura])
    E -- Sí --> G([Guardar datos o documentos])
    D -- Eliminar --> H{¿Registro manual, externa o carga y sin expediente, derivación, eficacia ni sucesora?}
    H -- No --> I([No se ofrece eliminar, B-37])
    H -- Sí --> K[Confirmar]
    K --> L{¿Las condiciones siguen vigentes?}
    L -- No --> M([No eliminar e informar])
    L -- Sí --> J([Eliminación lógica])
```

#### CU-AU-HAL-05 · Asignar o reasignar el responsable

```mermaid
flowchart TD
    A([Ver hallazgo]) --> P{¿Pendiente o Asignado?}
    P -- No --> Q([No se ofrece reasignar, B-71])
    P -- Sí --> B[Modificar responsable]
    B --> C{¿Usuario activo con acceso?}
    C -- No --> D([No asignar])
    C -- Sí --> E{¿Estado?}
    E -- Pendiente --> F[Asignar y pasar a Asignado]
    E -- Asignado --> G[Sustituir sin cambiar estado y conservar el anterior]
    F --> H([Notificar al responsable])
    G --> H
    R([Proceso del sistema]) --> S{¿Sigue Pendiente vencido el plazo?}
    S -- Sí --> T([Alertar al Coordinador, B-36])
    S -- No --> U([Sin alerta])
```

#### CU-AU-HAL-06 · Incorporar hallazgos del informe

```mermaid
flowchart TD
    A([Informe finalizado]) --> B{¿Quedan resultados por recorrer?}
    B -- No --> J{¿Alguno falló?}
    B -- Sí --> C{¿Es Conformidad?}
    C -- Sí --> D[Omitir]
    C -- No --> E{¿Ya tiene hallazgo?}
    E -- Sí --> K[Conservar vínculo existente]
    E -- No --> F[Crear hallazgo Pendiente o marcar pendiente si falla]
    D --> B
    K --> B
    F --> B
    J -- Sí --> H([Incorporación pendiente de regularizar])
    J -- No --> I([Confirmar resultado global a PLA])
```

#### CU-AU-HAL-07 · Recibir un hallazgo de SIGTASA SSOMA

```mermaid
flowchart TD
    A([Evento de SIGTASA SSOMA]) --> B{¿Datos y norma válidos?}
    B -- No --> C([Dejar para regularización])
    B -- Sí --> H{¿Elegible según SIGTASA SSOMA?}
    H -- No --> I([Sin hallazgo, no es un error])
    H -- Sí --> D{¿El evento ya tiene hallazgo inicial?}
    D -- Sí --> E([Devolver el inicial, sin crear sucesora])
    D -- No --> F[Crear hallazgo inicial con el código del evento]
    F --> G([Asignar y notificar según las reglas])
```

#### CU-AU-HAL-08 · Derivar un hallazgo al módulo ACR

```mermaid
flowchart TD
    A([Hallazgo registrado]) --> B{¿Tratamiento por norma, tipo y procedencia requiere análisis?}
    B -- No --> C([Sin derivación])
    B -- Sí --> M{¿Llegó el momento de derivar, B-38?}
    M -- No --> N([Aún no se deriva])
    M -- Sí --> P{¿Sucesora de SSOMA Medio Ambiente sin identidad homologada, B-39?}
    P -- Sí --> E([Derivación pendiente de regularización])
    P -- No --> D{¿Datos del contrato ACR completos?}
    D -- No --> E
    D -- Sí --> F[Solicitar derivación a ACR]
    F --> G{¿Respuesta?}
    G -- Rechazo --> E
    G -- Falla transitoria --> H[Reintentar]
    H --> F
    G -- Expediente creado --> I([Vincular expediente])
    G -- Ya vinculado --> Q{¿Corresponde a este hallazgo o versión?}
    Q -- Sí --> I
    Q -- No --> E
```

#### CU-AU-HAL-09 · Crear la versión sucesora

```mermaid
flowchart TD
    A([Eficacia concluida]) --> P{¿Versión vigente y conclusión no procesada?}
    P -- No --> E([No modificar ni crear versiones])
    P -- Sí --> B{¿No eficaz?}
    B -- No --> C([Conservar estado y registrar conclusión])
    B -- Sí --> F[Cerrar la versión]
    F --> G{¿Responsable anterior elegible?}
    G -- Sí --> H[Crear sucesora Asignada]
    G -- No --> I[Propuesta B-35: crear sucesora Pendiente]
    H --> J{¿Creación correcta?}
    I --> J
    J -- No --> K([Efecto pendiente, completar sin duplicar])
    J -- Sí --> L([Derivar según CU-AU-HAL-08])
```

### Dominio EFI

#### CU-AU-EFI-01 · Crear la verificación de eficacia

```mermaid
flowchart TD
    A([Cierre funcional del expediente ACR]) --> B{¿Hallazgo y versión identificados?}
    B -- No --> C([Registrar incidencia para regularizar])
    B -- Sí --> X{¿Código vinculado a otra versión?}
    X -- Sí --> C
    X -- No --> F{¿Ya existe la verificación?}
    F -- Sí --> G([Conservarla sin reactivar ni reiniciar])
    F -- No --> D{¿Exige eficacia por norma, tipo y procedencia?}
    D -- No --> E([Sin verificación])
    D -- Sí --> H([Crear Pendiente, evaluación aún no habilitada])
```

#### CU-AU-EFI-02 · Consultar verificaciones de eficacia

```mermaid
flowchart TD
    A([Abrir Evaluación de eficacia]) --> B[Aplicar alcance por perfil y por asignación]
    B --> C{¿Hay resultados?}
    C -- No --> D([Listado vacío])
    C -- Sí --> E[Mostrar estado y semáforo de Pendientes con fecha]
    E --> F[Ver detalle]
    F --> G{¿Dentro del alcance?}
    G -- No --> H([No tiene permiso])
    G -- Sí --> I{¿ACR disponible?}
    I -- No --> J([Mostrar datos de EFI e informar])
    I -- Sí --> K([Mostrar datos de EFI y el expediente de la versión evaluada])
```

#### CU-AU-EFI-03 · Asignar responsable y fecha

```mermaid
flowchart TD
    A([Abrir verificación]) --> B{¿Pendiente y Coordinador o Propietario?}
    B -- No --> C([No se permite])
    B -- Sí --> D[Elegir responsable y fecha]
    D --> E{¿Datos completos y usuario activo?}
    E -- No --> D
    E -- Sí --> R{¿Sigue Pendiente y con permiso al confirmar?}
    R -- No --> C
    R -- Sí --> F{¿Qué cambia?}
    F -- Primera asignación --> G[Registrar asignación y fecha]
    F -- Solo responsable --> H[Cerrar la anterior y asignar]
    F -- Solo fecha --> I[Reprogramar y conservar historial]
    F -- Responsable y fecha --> K[Reasignar, reprogramar y conservar ambos historiales]
    G --> J([Sigue Pendiente, avisos según CU-AU-EFI-06])
    H --> J
    I --> J
    K --> J
```

#### CU-AU-EFI-04 · Registrar y finalizar la evaluación

```mermaid
flowchart TD
    A([Abrir verificación]) --> B{¿Habilitada y usuario facultado?}
    B -- No --> C([No se permite])
    B -- Sí --> D[Resultado, fecha y detalle]
    D --> M[Adjuntar o retirar evidencias]
    M --> N{¿Incorporación confirmada?}
    N -- No --> O[Informar, el archivo no cuenta]
    O --> M
    N -- Sí --> E[Finalizar]
    E --> F{¿Datos válidos y de 1 a 5 evidencias?}
    F -- No --> D
    F -- Sí --> G{¿Sigue Pendiente?}
    G -- No --> H([No generar otra conclusión])
    G -- Sí --> P{¿Conserva permiso y asignación?}
    P -- No --> C
    P -- Sí --> I{¿Fue eficaz?}
    I -- Sí --> J([Eficaz, solo consulta])
    I -- No --> K([No eficaz, solo consulta])
```

#### CU-AU-EFI-05 · Comunicar la conclusión

```mermaid
flowchart TD
    A([Conclusión registrada de forma definitiva]) --> B[Publicar una sola conclusión]
    B --> R([Cesar recordatorios])
    B --> S([Avisar el resultado al Coordinador])
    B --> C{¿Resultado?}
    C -- Eficaz --> D[HAL registra la conclusión]
    C -- No eficaz --> E[HAL cierra la versión y crea la sucesora]
    D --> F{¿Efecto en HAL completado?}
    E --> F
    F -- No --> G([Efecto pendiente, completar sin duplicar])
    F -- Sí --> H([Fin])
```

#### CU-AU-EFI-06 · Avisar y recordar la verificación pendiente

```mermaid
flowchart TD
    A([Hecho que genera aviso]) --> B{¿Cuál?}
    B -- Conclusión --> K([Cesar recordatorios y avisar al Coordinador])
    B -- Asignación o reasignación --> P[Preparar aviso al responsable vigente]
    B -- Reprogramación --> F[Actualizar avisos con la nueva fecha]
    B -- Recordatorio o reintento --> P
    F --> P
    P --> C{¿Sigue Pendiente y es el responsable vigente?}
    C -- No --> D([No enviar])
    C -- Sí --> E([Enviar, periodicidad por definir en B-43])
```

### Dominio ADT

#### CU-AU-ADT-01 · Consultar auditores e indicadores

```mermaid
flowchart TD
    A([Abrir Gestión o Evaluación de auditores]) --> B[Aplicar normas autorizadas]
    B --> C{¿Hay resultados?}
    C -- No --> D([Listado vacío])
    C -- Sí --> E[Mostrar listado e indicadores]
    E --> F[Abrir perfil]
    F --> G{¿PLA disponible?}
    G -- No --> H([Mostrar la ficha e informar])
    G -- Sí --> I([Mostrar ficha y auditorías finalizadas])
```

#### CU-AU-ADT-02 · Mantener la ficha y las habilitaciones

```mermaid
flowchart TD
    A([Seleccionar trabajador]) --> B{¿Trabajador de TASA?}
    B -- No --> C([No se registra])
    B -- Sí --> D{¿Ya tiene ficha?}
    D -- Sí --> E[Abrir la existente]
    D -- No --> F[Preparar ficha]
    E --> G{¿Operación?}
    G -- Retirar habilitación --> S{¿Norma autorizada?}
    S -- No --> T([No se permite])
    S -- Sí --> R([Retirar solo esa norma y función])
    G -- Agregar --> H[Elegir norma y función]
    F --> H
    H --> I{¿Norma autorizada, datos completos y sin duplicado?}
    I -- No --> H
    I -- Sí --> U{¿Fue retirada antes?}
    U -- Sí --> V([Por definir, B-47])
    U -- No --> J([Guardar sin cambiar el estado de una ficha existente])
```

#### CU-AU-ADT-03 · Registrar formación y experiencia

```mermaid
flowchart TD
    A([Abrir la ficha]) --> P{¿Norma autorizada?}
    P -- No --> Q([No se permite])
    P -- Sí --> B{¿Operación?}
    B -- Dar de baja --> C([Baja lógica, habilitaciones sin cambio])
    B -- Certificado o experiencia --> D[Completar datos y adjuntar]
    D --> E{¿Datos, fechas y archivo válidos?}
    E -- No --> D
    E -- Sí --> F{¿Carga confirmada?}
    F -- No --> G([Informar y no registrar])
    F -- Sí --> H([Registrar])
```

#### CU-AU-ADT-04 · Inactivar y reactivar un auditor

```mermaid
flowchart TD
    A([Abrir la ficha]) --> P{¿Usuario facultado en la norma?}
    P -- No --> Q([No se permite])
    P -- Sí --> M{¿Habilitada en varias normas?}
    M -- Sí --> N([Operación restringida, B-47])
    M -- No --> B{¿Estado?}
    B -- Activa --> C[Ingresar motivo]
    C --> D{¿Tiene motivo?}
    D -- No --> C
    D -- Sí --> E([Inactiva, sin nuevas asignaciones, conserva historial])
    B -- Inactiva --> F([Reactivar sin restablecer habilitaciones retiradas])
```

#### CU-AU-ADT-06 · Responder la evaluación de un auditor

```mermaid
flowchart TD
    A([Abrir evaluación]) --> K{¿Finalizada?}
    K -- Sí --> L{¿Fue su evaluador o gestiona la norma?}
    L -- No --> C([No se permite])
    L -- Sí --> M([Solo consultar, descargar o imprimir])
    K -- No --> B{¿Evaluador designado?}
    B -- No --> C
    B -- Sí --> D[Calificar criterios]
    D --> E{¿Guardar o finalizar?}
    E -- Guardar, propuesta B-72 --> F([Sigue Pendiente])
    E -- Finalizar --> G{¿Criterios completos y válidos?}
    G -- No --> D
    G -- Sí --> N{¿Norma con umbral validado?}
    N -- No --> O([Por definir, B-48])
    N -- Sí --> H{¿Desaprobado sin comentario?}
    H -- Sí --> D
    H -- No --> I{¿Sigue designado y Pendiente?}
    I -- No --> C
    I -- Sí --> J([Finalizada, solo consulta])
```

#### CU-AU-ADT-05 · Crear solicitudes de evaluación

```mermaid
flowchart TD
    A([Evaluación solicitada desde PLA]) --> K{¿Reintento técnico ya procesado?}
    K -- Sí --> L([No duplicar solicitud ni aviso])
    K -- No --> M{¿Evaluador identificable?}
    M -- No --> N([Pendiente de regularizar])
    M -- Sí --> B{¿Participación efectiva y no es autoevaluación?}
    B -- No --> C([No crear])
    B -- Sí --> D{¿Existe para esa participación y evaluador?}
    D -- Sí --> E{¿Pendiente?}
    E -- Sí --> F([Volver a avisar])
    E -- No --> G([Conservar Finalizada])
    D -- No --> P{¿Hay otro evaluador para la participación?}
    P -- Sí --> Q([Por definir, B-52])
    P -- No --> H{¿Hay cuestionario aplicable?}
    H -- No --> I([Efecto pendiente de regularizar])
    H -- Sí --> J([Crear Pendiente y avisar])
```

#### CU-AU-ADT-07 · Recordar y notificar evaluaciones

```mermaid
flowchart TD
    A([Hecho que genera aviso]) --> B{¿Cuál?}
    B -- Finalización --> C[Cesar recordatorios]
    C --> G([Enviar resultado al Coordinador])
    B -- Recordatorio manual --> H{¿Norma autorizada al Coordinador?}
    H -- No --> I([No se permite])
    H -- Sí --> D
    B -- Inicial, reenvío o recordatorio automático --> D{¿Sigue Pendiente?}
    D -- No --> E([No enviar])
    D -- Sí --> F([Enviar al evaluador sin duplicar por reintento])
```
