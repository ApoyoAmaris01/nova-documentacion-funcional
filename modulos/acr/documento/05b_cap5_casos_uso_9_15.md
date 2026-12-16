#### CU-ACR-09 · Designar y modificar el verificador de eficacia (SIGTASA Calidad)
- **Actor:** Coordinador ACR de SIGTASA Calidad. El Responsable del ACR, el Coordinador ACR global y los coordinadores de otros orígenes no designan ni modifican.
- **Dominio:** BC01.
- **Pantallas:** M07 Revisar y aprobar propuesta (designación al aprobar), P04 Plan de acción (panel Programación de verificación de eficacia), M12 Modificar designación de eficacia.
- **Consulta del panel:** P04 muestra el estado calculado de la designación según RN-ACR-25, también cuando el expediente está Cerrado y la designación es de solo lectura. No muestra el resultado de eficacia ni la recepción del retorno.
- **Reglas:** RN-ACR-25, RN-ACR-SA-14, RN-ACR-IO-09, RN-ACR-IO-10, RN-ACR-IO-21.
- **Precondiciones:** el origen es SIGTASA Calidad y el plan tiene al menos una acción (RN-ACR-17). La designación inicial ocurre con el expediente Pendiente de aprobación, como parte de la aprobación (CU-ACR-11). La modificación ocurre con el expediente En ejecución.
- **Flujo principal (modificación durante la ejecución):**
  1. El actor abre el panel Programación de verificación de eficacia y pulsa "Modificar designación".
  2. El sistema muestra el diálogo con Verificador de eficacia (usuarios habilitados del directorio, sin los ejecutores del plan), Fecha de eficacia (mínimo la última fecha compromiso vigente) y Motivo del cambio (obligatorio).
  3. El actor elige el verificador, indica la fecha, escribe el motivo y pulsa "Guardar designación".
  4. El sistema valida las reglas de la designación (RN-ACR-25).
  5. El sistema guarda el verificador y la fecha vigentes, conserva en el historial de la designación los valores anteriores y los nuevos, el usuario, la fecha y el motivo, registra en el historial del expediente "Designación de eficacia modificada" e informa "Designación de eficacia guardada".
- **Flujos alternativos:**
  - FA-01 Designación inicial al aprobar. En CU-ACR-11 el sistema pide el verificador y la fecha sin motivo y los guarda con el historial "Verificador de eficacia designado".
  - FA-02 Expediente Cerrado. La designación queda solo para consulta y el panel mantiene el valor de "Estado de la designación" calculado según RN-ACR-25. Este campo no indica recepción del retorno ni resultado de eficacia.
  - FA-03 Expediente Cerrado. El panel muestra la designación solo para consulta y no ofrece "Modificar designación".
  - FA-04 Estado o perfil sin autorización. El panel no ofrece la designación ni la modificación.
- **Flujos de excepción:**
  - FE-01 Plan sin acciones. No ocurre en el flujo normal porque RN-ACR-17 exige acciones para enviar; si el plan no tiene acciones, el sistema muestra "Registra las acciones antes de designar al verificador." y no guarda.
  - FE-02 Verificador fuera del directorio o sin elegir. El sistema muestra "Selecciona un verificador del directorio.".
  - FE-03 Verificador que ejecuta una acción. El sistema muestra "El verificador debe ser distinto de todos los ejecutores del plan.".
  - FE-04 Fecha anterior a la última fecha compromiso vigente. El sistema muestra "La fecha de eficacia debe ser igual o posterior al último compromiso de las acciones.".
  - FE-05 Motivo vacío en una modificación. El sistema muestra "Registra el motivo del cambio.".
  - FE-06 Sin cambios. El sistema muestra "No se identificaron cambios en la designación." y no registra una modificación.
  - FE-07 Cambio de estado o pérdida de autorización durante la operación. El sistema rechaza el guardado, conserva la designación vigente y muestra "La designación ya no puede modificarse desde el ACR.".
- **Postcondiciones:** el plan tiene un verificador y una fecha de eficacia vigentes; la modificación no reabre ni vuelve a aprobar el ACR y no cambia las fechas compromiso ni la fecha de presentación; la verificación de eficacia queda en Calidad.
- **Entidades involucradas:** Programación de eficacia, Acción, Evento del historial.
#### CU-ACR-10 · Enviar la propuesta

- **Actor:** Responsable del ACR.
- **Dominio:** BC01.
- **Pantallas:** P03 Detalle del ACR, M14 Confirmación y avisos de envío.
- **Reglas:** RN-ACR-17, RN-ACR-18, RN-ACR-19, RN-ACR-20, RN-ACR-24, RN-ACR-25.
- **Precondiciones:** el actor es el responsable asignado y el expediente está En elaboración u Observado.
- **Flujo principal:**
  1. El actor pulsa "Enviar propuesta" (o "Reenviar propuesta" si fue devuelta).
  2. El sistema comprueba que no haya cambios sin guardar en el mapa, las causas, el análisis ni los complementos.
  3. El sistema comprueba la completitud: 5W + 1H y descripción guardados, fecha de inicio del análisis registrada, mapa completo, al menos una causa no descartada, al menos una acción por cada causa no descartada con responsable y fecha y, en SHO, tipo de control e inicio.
  4. El sistema muestra el diálogo "Enviar propuesta" con los coordinadores habilitados según RN-ACR-24: si es uno, "<Coordinador ACR> recibirá un aviso y la propuesta aparecerá entre sus pendientes de aprobación."; si son varios, "<Lista de coordinadores ACR> recibirán un aviso y la propuesta aparecerá entre sus pendientes de aprobación."; si no hay ninguno, "La propuesta quedará pendiente de aprobación.". El actor pulsa "Enviar propuesta".
  5. El sistema registra la fecha de envío, fija la fecha del primer envío si es el primero, pasa el expediente a Pendiente de aprobación y registra el historial "Propuesta enviada".
  6. El sistema avisa a los coordinadores habilitados según RN-ACR-24, resueltos al confirmar el envío. La bandeja y las notificaciones reflejan la autorización vigente mientras la propuesta esté Pendiente de aprobación.
- **Flujos alternativos:**
  - FA-01 Reenvío tras una devolución. El sistema conserva la fecha del primer envío y limpia el motivo de devolución anterior al reenviar.
  - FA-02 SIGTASA Calidad. El Responsable del ACR envía la propuesta sin designar al verificador; la designación la hace el Coordinador ACR de Calidad al aprobar (RN-ACR-25).
- **Flujos de excepción:**
  - FE-01 Cambios del mapa sin guardar. El sistema muestra el diálogo "Cambios del mapa sin guardar" y no envía.
  - FE-02 Cambios de causas sin guardar. El sistema muestra "Cambios de causas sin guardar".
  - FE-03 Análisis sin guardar. El sistema muestra "Análisis sin guardar".
  - FE-04 Complementos sin guardar. El sistema muestra "Complementos sin guardar".
  - FE-05 Propuesta incompleta. El sistema muestra "Completar la propuesta" con el detalle de lo que falta.
- **Postcondiciones:** el expediente está Pendiente de aprobación y el análisis es de solo lectura.
- **Entidades involucradas:** Expediente ACR, Envío de propuesta, Evento del historial.

#### CU-ACR-11 · Revisar la propuesta: aprobar o devolver

- **Actor:** Coordinador ACR de origen habilitado según RN-ACR-24. En SIGTASA Calidad, el Coordinador ACR de Calidad designa además el verificador de eficacia.
- **Dominio:** BC01.
- **Pantallas:** P03 Detalle del ACR, M07 Revisar y aprobar propuesta (en Calidad con Verificador de eficacia y Fecha de eficacia), M08 Devolver propuesta.
- **Reglas:** RN-ACR-21, RN-ACR-22, RN-ACR-23, RN-ACR-24, RN-ACR-25, RN-ACR-31, RN-ACR-SA-21, RN-ACR-IO-21.
- **Precondiciones:** el expediente está Pendiente de aprobación y el actor está habilitado según RN-ACR-24 y no es el responsable del análisis.
- **Flujo principal:**
  1. El actor abre la propuesta desde la bandeja con "Revisar propuesta".
  2. El sistema muestra el Formato ACR completo y el plan de acción en solo lectura.
  3. El actor pulsa "Revisar propuesta" y, en el diálogo "Revisar y aprobar propuesta", completa en SIGTASA Calidad el Verificador de eficacia y la Fecha de eficacia, obligatorios para aprobar, y pulsa "Aprobar y habilitar ejecución".
  4. El sistema valida que el expediente siga Pendiente de aprobación, que el actor esté habilitado según RN-ACR-24, que no sea el responsable y, en Calidad, que la designación de eficacia sea válida (RN-ACR-25).
  5. Solo si todas las validaciones se cumplen, el sistema registra el aprobador y la fecha, guarda en Calidad la designación con el historial "Verificador de eficacia designado", fija la fecha original de cada acción, pasa el expediente a En ejecución y limpia el motivo de devolución.
  6. En SHO, el sistema genera un control por acción y registra "Controles vinculados a SHO · Simulación".
  7. El sistema registra "Plan aprobado · Ejecución habilitada", muestra el panel Plan de acción e informa "Plan aprobado · ACR en ejecución".
  8. En Calidad, el sistema pone a disposición de SIGTASA Calidad el plan aprobado con el verificador y la fecha de eficacia (RN-ACR-IO-21) y registra "Plan aprobado · Retorno a Calidad simulado".
- **Flujos alternativos:**
  - FA-01 Devolver. El actor pulsa "Devolver propuesta" en el diálogo; el sistema muestra "Devolver propuesta" con el campo Motivo de la observación (obligatorio, máximo 600 caracteres); al pulsar "Devolver propuesta" el sistema vuelve a validar el estado Pendiente de aprobación, la autorización según RN-ACR-24 y que el actor no sea el responsable; solo si se cumplen pasa el expediente a Observado, guarda el motivo y avisa al responsable. En Calidad no se exige la designación del verificador al devolver y la devolución no genera la puesta a disposición del plan.
- **Flujos de excepción:**
  - FE-01 Propuesta ya procesada. El sistema muestra "La propuesta ya fue procesada.".
  - FE-02 Aprobador es el responsable. El sistema muestra "No puedes aprobar tu propio análisis.".
  - FE-05 Actor sin autorización vigente. El sistema muestra "No tienes autorización para revisar esta propuesta.", rechaza la aprobación o devolución y conserva el expediente.
  - FE-03 Devolución sin motivo. El sistema muestra "Escribe el motivo de devolución.".
  - FE-04 Designación de eficacia inválida o incompleta en Calidad. El sistema muestra "Completar programación de eficacia" con el motivo de la designación (los mensajes de RN-ACR-25), no aprueba y deja el expediente Pendiente de aprobación.
- **Postcondiciones:** el expediente está En ejecución (aprobada) u Observado (devuelta); en SHO existen los controles vinculados; en Calidad existe la designación del verificador y el plan aprobado está disponible para Calidad.
- **Entidades involucradas:** Decisión sobre la propuesta, Expediente ACR, Acción, Control SHO, Programación de eficacia, Retorno al origen, Evento del historial.

#### CU-ACR-12 · Consultar Mis pendientes y las notificaciones

- **Actor:** Responsable de acción, Responsable del ACR y Coordinador evaluador (pantalla Mis pendientes o Evidencias por revisar); todos los perfiles, incluido el Coordinador ACR de origen y el global (notificaciones).
- **Dominio:** BC02 (Mis pendientes) y BC01 (notificaciones).
- **Pantallas:** P02 Mis pendientes o Evidencias por revisar, M13 Notificaciones pendientes.
- **Reglas:** RN-ACR-SA-23, RN-ACR-30.
- **Precondiciones:** el usuario tiene un perfil efectivo. La pantalla Mis pendientes existe solo para quien tiene acciones asignadas o un nivel de revisión; el Coordinador ACR de origen y el global no la tienen y atienden sus pendientes en la bandeja (RN-ACR-32).
- **Flujo principal:**
  1. El actor abre "Mis pendientes" en el menú (para el Coordinador evaluador la pantalla se llama "Evidencias por revisar"). El menú no ofrece esa entrada a un usuario que solo tiene el perfil de Coordinador ACR.
  2. El sistema muestra los tres contadores de RN-ACR-SA-23 por perfil: acciones en seguimiento, orígenes con pendientes y acciones completadas (para el evaluador: evidencias por revisar, orígenes con pendientes y expedientes). Cuenta orígenes y expedientes distintos, y los filtros de la tabla no cambian esos valores.
  3. El sistema lista, por cada acción o evidencia: acción o control, expediente, origen y referencia, fecha compromiso, cumplimiento de plazo, seguimiento y acceso.
  4. El actor filtra por Origen y por Mostrar (En seguimiento, Completadas o Todas las acciones; el evaluador no tiene este filtro).
  5. El actor pulsa el botón de la fila según el progreso de la acción (RN-ACR-SA-23): "Cargar evidencia" en Pendiente de evidencia, "Subsanar evidencia" en Evidencia observada, "Ver seguimiento" en Pendiente de envío, En revisión y Completada, y "Revisar evidencia" para el evaluador. Si la acción tiene una sola evidencia Observada, "Subsanar evidencia" abre su diálogo; si tiene varias, abre Evidencias filtrada por la acción y el estado Observada (CU-ACR-16). En Pendiente de envío el envío se hace desde la pestaña Evidencias (CU-ACR-14).
  6. El actor pulsa el indicador de notificaciones de la barra superior; el sistema muestra el diálogo "Notificaciones pendientes" con las tareas y avisos del perfil y el botón "Abrir" de cada uno.
  7. El actor pulsa "Abrir". El sistema comprueba el acceso, abre el destino del aviso con el filtro indicado en el Anexo D y, cuando corresponde y la operación sigue habilitada, muestra el diálogo de revisión o subsanación. No ejecuta la tarea.
- **Flujos alternativos:**
  - FA-01 "Solicitar reprogramación" en la fila inicia CU-ACR-17; aparece solo si el actor puede gestionar la acción y no en una acción Completada ni para el evaluador.
  - FA-02 "Ver ACR" abre el expediente.
  - FA-03 Solo notificaciones. Un usuario con solo el perfil de Coordinador ACR realiza únicamente el paso 6: abre las notificaciones desde la barra superior y sus tareas pendientes de expedientes están en la bandeja.
  - FA-04 Varios perfiles. Un usuario con el perfil de Coordinador ACR y también el de Coordinador evaluador o el de Responsable de acción ve la pantalla por ese segundo perfil (RN-ACR-31).
- **Flujos de excepción:**
  - FE-01 Sin resultados. El sistema muestra "Sin resultados para esta vista" con la sugerencia de consultar los demás orígenes o cambiar el filtro.
  - FE-02 Sin avisos. El sistema muestra "Este perfil no tiene avisos pendientes.".
- **Postcondiciones:** ninguna modificación.
- **Entidades involucradas:** Acción, Evidencia, Expediente ACR.

### Dominio BC02 · Seguimiento de acciones – Casos de usuario

#### CU-ACR-13 · Cargar una evidencia

- **Actor:** Responsable de acción.
- **Dominio:** BC02.
- **Pantallas:** P05 Evidencias, M02 Cargar evidencia.
- **Archivo de evidencia:** aplica la ficha del Repositorio Digital de la sección 8.4.
- **Reglas:** RN-ACR-SA-01, RN-ACR-SA-03, RN-ACR-SA-04, RN-ACR-SA-05, RN-ACR-SA-26, RN-ACR-SA-28, RN-ACR-SA-29.
- **Precondiciones:** el expediente está En ejecución y el actor tiene una acción asignada no completada.
- **Flujo principal:**
  1. El actor abre la pestaña Evidencias y pulsa "Cargar evidencia" o, en Mis pendientes, pulsa "Cargar evidencia" en la fila de una acción en Pendiente de evidencia, que abre el diálogo con envío directo.
  2. El sistema muestra el diálogo con Acción del plan, Descripción de la evidencia (obligatoria, máximo 1000 caracteres) y Archivos de sustento (obligatorio, múltiple). En SHO la descripción indica que el archivo se asocia al control vinculado.
  3. El actor completa los datos y pulsa "Guardar evidencia" (desde la pestaña Evidencias).
  4. Cuando se confirma el guardado de todos los archivos, el sistema crea juntas las evidencias En preparación, una por archivo, y registra el historial "Evidencia registrada". El título usa la descripción completa; si hay varios archivos, agrega un espacio y el sufijo (n), sin recortar el texto (RN-ACR-SA-05).
  5. Si la acción no tiene fecha de inicio, el sistema la completa al confirmar todos los archivos, con la fecha de recepción en ACR, en hora de Lima, de esta primera carga.
  6. El sistema informa "Evidencia guardada en preparación".
- **Flujos alternativos:**
  - FA-01 Guardar y enviar. El diálogo se abre con envío directo solo desde el botón "Cargar evidencia" de Mis pendientes, que usa quien tiene la acción asignada (el Responsable de acción o el Responsable del ACR con una acción asignada). Al pulsar "Guardar y enviar a revisión", el sistema espera la confirmación de todos los archivos antes de registrar las evidencias Pendientes de revisión e informar "Evidencia enviada a revisión". En la primera carga, la acción pasa directamente de Pendiente de evidencia a En revisión.
  - FA-02 Carga pendiente de confirmación. ACR informa "Carga recibida. Guardado pendiente de confirmación." No crea evidencias, no consume cupo, no actualiza la fecha de inicio ni las envía a revisión. Al confirmar todos los archivos, continúa el flujo correspondiente y, si corresponde registrar la fecha de inicio, usa la fecha de recepción, no la de confirmación (RN-ACR-SA-26).
- **Flujos de excepción:**
  - FE-01 Descripción vacía o sin archivo. El sistema muestra "Completa la descripción y selecciona al menos un archivo." y no guarda.
  - FE-02 Acción completada o expediente no En ejecución. El botón "Cargar evidencia" no se muestra y el servidor rechaza la operación.
  - FE-03 Plan sin aprobar. La pestaña muestra "El coordinador aprueba el plan para habilitar la ejecución y la carga de evidencias.".
  - FE-04 Archivo que supera el tamaño máximo. El sistema muestra "El archivo «<nombre>» supera el tamaño máximo de <P-04> MB.", no crea ninguna evidencia y conserva el diálogo con lo ingresado.
  - FE-05 Archivo con un formato no permitido. El sistema muestra "El archivo «<nombre>» tiene un formato no permitido. Formatos permitidos: <P-06>." y rechaza toda la carga.
  - FE-06 La carga excede el cupo acumulado de evidencias de la acción. El sistema muestra "Esta acción admite hasta <P-23> evidencias. No se guardó ningún archivo de esta carga." y rechaza toda la carga.
  - FE-07 Fallo definitivo de almacenamiento. ACR informa "No se guardó ningún archivo de esta carga. Intenta nuevamente." No crea ni envía evidencias de la carga y conserva el cupo, el progreso de la acción y los datos ingresados.
- **Postcondiciones:** el historial queda registrado y el sistema recalcula el progreso de la acción según RN-ACR-SA-01. Si alguna evidencia sigue Observada, la acción conserva Evidencia observada y Mis pendientes mantiene "Subsanar evidencia", aunque se haya guardado o enviado otra.
- **Entidades involucradas:** Evidencia, Versión de evidencia, Acción, Evento del historial.

#### CU-ACR-14 · Enviar una evidencia a revisión

- **Actor:** Responsable de acción.
- **Dominio:** BC02.
- **Pantallas:** P05 Evidencias, M14 Confirmación de envío de evidencia.
- **Reglas:** RN-ACR-SA-04, RN-ACR-SA-06, RN-ACR-SA-07.
- **Precondiciones:** la evidencia está En preparación y la acción es del actor.
- **Flujo principal:**
  1. El actor pulsa "Enviar" en la fila de la evidencia.
  2. El sistema muestra el diálogo "Enviar evidencia": "Se registrará la entrega de «<título>». La primera revisión corresponde al nivel <nivel>.".
  3. El actor pulsa "Enviar evidencia".
  4. El sistema registra la fecha de envío, pasa la evidencia a Pendiente de revisión en el primer nivel y registra "Evidencia enviada".
  5. El sistema informa "Evidencia enviada" y avisa al Coordinador evaluador del primer nivel.
- **Flujos de excepción:**
  - FE-01 Evidencia que no está En preparación. El botón "Enviar" no se muestra. Si la evidencia cambia de estado o el actor pierde la autorización antes de confirmar, el servidor rechaza la operación sin modificar la evidencia.
- **Postcondiciones:** cada evidencia enviada espera la revisión del primer nivel. El progreso de la acción se recalcula por RN-ACR-SA-01; una observación vigente conserva prioridad. Se pueden cargar nuevas evidencias mientras se cumplan RN-ACR-SA-04 y RN-ACR-SA-28.
- **Entidades involucradas:** Evidencia, Versión de evidencia, Nivel de revisión del origen, Evento del historial.

#### CU-ACR-15 · Revisar una evidencia: aprobar u observar

- **Actor:** Coordinador evaluador (Local, Corporativa o Higiene Ocupacional).
- **Dominio:** BC02.
- **Pantallas:** P02 Evidencias por revisar, P05 Evidencias, M03 Revisar evidencia, M04 Observar evidencia, M06 Detalle de evidencia.
- **Reglas:** RN-ACR-31, RN-ACR-SA-07, RN-ACR-SA-08, RN-ACR-SA-09, RN-ACR-SA-10, RN-ACR-SA-12, RN-ACR-SA-25.
- **Precondiciones:** el expediente está En ejecución, la evidencia está Pendiente de revisión en el nivel del actor y la acción no es del actor.
- **Flujo principal:**
  1. El actor pulsa "Revisar evidencia" (en Evidencias por revisar) o "Revisar" (en la pestaña Evidencias).
  2. El sistema muestra el diálogo "Revisar evidencia · <nivel>" con el título, el estado, la acción, y cada versión con descripción, archivo, fecha y decisiones previas. En las versiones consultables, el evaluador puede previsualizar PDF, DOCX, PNG y JPG o descargar XLSX según la sección 8.4, sin registrar una decisión.
  3. El actor pulsa "Aprobar evidencia".
  4. El sistema registra la decisión "Aprobada · <nivel>" con nombre y fecha.
  5. Si el nivel no es el último, el sistema pasa la evidencia al nivel siguiente e informa "Evidencia aprobada y derivada al siguiente nivel".
  6. Si es el último nivel, el sistema deja la evidencia Aprobada e informa "Evidencia aprobada".
  7. Si todas las evidencias de la acción están Aprobadas, el sistema deja la acción Completada y registra "Acción completada" (en SHO, "Control completado").
  8. Si todas las acciones están Completadas, el sistema cierra el expediente (CU-ACR-20) e informa "Evidencias completas · ACR cerrado automáticamente".
- **Flujos alternativos:**
  - FA-01 Observar. El actor pulsa "Observar evidencia"; el sistema muestra "Observar evidencia" con el campo Motivo de la observación (obligatorio, máximo 600 caracteres); al pulsar "Registrar observación" la evidencia queda Observada, vuelve al responsable de la acción y el sistema informa "Evidencia observada".
  - FA-02 Ver detalle. Cualquier perfil con acceso pulsa "Ver detalle" y consulta las versiones y decisiones sin poder decidir.
  - FA-03 Reprogramación pendiente. Si la acción queda Completada con una solicitud de reprogramación pendiente, la solicitud se cancela.
- **Flujos de excepción:**
  - FE-01 Observación sin motivo. El sistema muestra "Escribe el motivo de la observación." y no registra.
  - FE-02 Evaluador sin nivel actual. El botón "Revisar" no se muestra y el servidor rechaza la operación.
  - FE-03 Evaluador es el responsable de la acción. El sistema no permite revisar esa evidencia.
- **Postcondiciones:** la evidencia y su versión vigente quedan Pendientes de revisión si se deriva al nivel siguiente, Aprobadas en el último nivel u Observadas. La decisión se agrega al historial sin cambiar el archivo, la descripción ni decisiones previas. La acción puede quedar Completada y el expediente, Cerrado.
- **Entidades involucradas:** Evidencia, Versión de evidencia, Decisión sobre la evidencia, Acción, Reprogramación, Expediente ACR, Evento del historial.
