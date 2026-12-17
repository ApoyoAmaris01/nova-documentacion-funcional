# Anexo D. Catálogo de mensajes al usuario

Los literales se escriben exactamente como en el prototipo V14, salvo los marcados como adoptados. Tipo: Error (impide la operación), Confirmación (resultado de una operación), Aviso (diálogo informativo que detiene la operación) e Informativo (texto de apoyo).

## D.1 Errores y avisos que impiden la operación

| Literal | Tipo | Dónde se muestra | Regla |
|---|---|---|---|
| Indica la referencia de origen. | Error | Contrato de derivación; simulación de recepción | RN-ACR-IO-02 |
| Contrato incompleto: falta <campo>. | Error | Respuesta al origen (literal adoptado) | RN-ACR-IO-02 |
| Identificador de unidad operativa no válido. | Error | Respuesta al origen (literal adoptado; no se crea expediente) | RN-ACR-IO-02 |
| Sistema de origen no registrado. | Error | Respuesta al emisor de la derivación (literal adoptado) | RN-ACR-IO-02 |
| Sistema de origen inactivo. | Error | Respuesta al emisor de la derivación (literal adoptado) | RN-ACR-IO-02 |
| El campo <campo> supera el máximo de <máximo> caracteres. | Error | Respuesta al emisor de la derivación (literal adoptado) | RN-ACR-IO-02 |
| Responsable no válido: actualización rechazada. | Error | Respuesta a SIGTASA Calidad (literal adoptado) | RN-ACR-IO-20 |
| Selecciona un responsable válido. | Error | Diálogo de asignación | RN-ACR-02 |
| Selecciona un responsable diferente. | Error | Diálogo de asignación | RN-ACR-02 |
| No puedes asignarte este expediente sin autorización para elaborarlo y otro coordinador habilitado para revisarlo. | Error | Diálogo de asignación (literal adoptado) | RN-ACR-02 |
| Completa las preguntas del 5W + 1H. | Error | Al guardar el análisis | RN-ACR-05 |
| Selecciona un nombre o cargo del directorio. | Error | Integrantes del análisis | RN-ACR-14 |
| Selecciona otro porqué. | Error | Mapa de causas | RN-ACR-07 |
| La conexión ya existe. | Error | Mapa de causas | RN-ACR-07 |
| Esta conexión formaría un ciclo causal. No es posible reubicar los niveles conservando todas esas relaciones. | Error | Mapa de causas | RN-ACR-07 |
| Completa o elimina los porqués sin descripción antes de guardar. | Error | Al guardar el análisis | RN-ACR-07 |
| El nivel debe ser posterior a sus efectos relacionados. | Error | Mapa de causas | RN-ACR-08 |
| Retira o reasigna la acción vinculada antes de profundizar esta causa. | Error | Mapa de causas | RN-ACR-10 |
| Retira o reasigna las acciones vinculadas antes de eliminar esta causa. | Error | Mapa de causas | RN-ACR-10 |
| ¿Eliminar el porqué y sus conexiones? | Confirmación | Al solicitar la eliminación de un porqué | RN-ACR-07 |
| Sin conexión al problema | Indicador | Porqué sin ruta al problema en el borrador del mapa | RN-ACR-07 |
| Conserva las causas que tienen acciones vinculadas. | Error | Al guardar el análisis si una acción apunta a una causa ausente de la tabla resultante | RN-ACR-10 |
| ¿Desactivar la validación y retirar su sustento registrado? | Confirmación | Al desactivar la validación de una causa; comprende el texto, la referencia de evidencia y los adjuntos de esa validación | RN-ACR-12 |
| Hay causas con acciones que ya no son terminales o están desconectadas. Revisa el mapa o las acciones. | Error | Al guardar el análisis | RN-ACR-10 |
| Registra el sustento o evidencia de las causas verificadas o descartadas. | Error | Al guardar el análisis (literal adoptado) | RN-ACR-12 |
| Reasigna las acciones vinculadas antes de descartar una causa. | Error | Validación de causa | RN-ACR-12 |
| Completa la descripción de la acción. | Error | Diálogo de acción | RN-ACR-16 |
| La fecha de ejecución debe ser igual o posterior a la de inicio. | Error | Diálogo de acción | RN-ACR-16 |
| Primero registra una causa | Aviso | Plan de acción | RN-ACR-16 |
| Guarda las causas en el Formato ACR y luego vincúlalas con las acciones. | Aviso | Plan de acción | RN-ACR-16 |
| Cambios del mapa sin guardar | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Guarda el análisis antes de enviar la propuesta para conservar todas las cajas y conexiones. | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Cambios de causas sin guardar | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Guarda el análisis antes de enviar la propuesta. | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Análisis sin guardar | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Guarda los cambios de definición del problema e integrantes antes de enviar. | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Complementos sin guardar | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Guarda el análisis para conservar los cambios en los complementos. | Aviso | Al enviar la propuesta | RN-ACR-18 |
| Completar la propuesta | Aviso | Al enviar la propuesta | RN-ACR-17 |
| Completar programación de eficacia | Aviso | Al aprobar la propuesta (SIGTASA Calidad) | RN-ACR-25 |
| La propuesta ya fue procesada. | Error | Aprobación | RN-ACR-21 |
| La fecha Desde debe ser igual o anterior a la fecha Hasta. | Error | Búsqueda con rango invertido (literal adoptado) | RN-ACR-33 |
| No puedes aprobar tu propio análisis. | Error | Revisión de propuesta propia | RN-ACR-21 |
| No tienes autorización para revisar esta propuesta. | Error | Aprobación o devolución sin autorización vigente (literal adoptado) | RN-ACR-24 |
| Escribe el motivo de devolución. | Error | Devolver propuesta | RN-ACR-23 |
| Registra las acciones antes de designar al verificador. | Error | Designación de eficacia | RN-ACR-25 |
| Selecciona un verificador del directorio. | Error | Designación de eficacia | RN-ACR-25 |
| El verificador debe ser distinto de todos los ejecutores del plan. | Error | Designación de eficacia | RN-ACR-25 |
| La fecha de eficacia debe ser igual o posterior al último compromiso de las acciones. | Error | Designación de eficacia | RN-ACR-25 |
| Registra el motivo del cambio. | Error | Designación de eficacia | RN-ACR-25 |
| No se identificaron cambios en la designación. | Error | Designación de eficacia | RN-ACR-25 |
| La designación ya no puede modificarse desde el ACR. | Error | Designación de eficacia | RN-ACR-25 |
| Completa la descripción y selecciona al menos un archivo. | Error | Cargar evidencia | RN-ACR-SA-05 |
| El archivo «<nombre>» supera el tamaño máximo de <P-04> MB. | Error | Cargar evidencia, Subsanar evidencia, Solicitar reprogramación y documentos del análisis (literal adoptado) | RN-ACR-SA-28 |
| El archivo «<nombre>» tiene un formato no permitido. Formatos permitidos: <P-06>. | Error | Ídem (literal adoptado) | RN-ACR-SA-28 |
| Se pueden cargar hasta <P-05> archivos por vez. | Error | Documentos del análisis: total de adjuntos nuevos por guardado (literal adoptado) | RN-ACR-SA-28 |
| Esta acción admite hasta <P-23> evidencias. No se guardó ningún archivo de esta carga. | Error | La carga excede el cupo acumulado de la acción (literal adoptado) | RN-ACR-SA-28 |
| No adjuntes archivos que contengan información sensible. | Aviso | Antes de confirmar la carga de cualquier archivo de ACR (literal adoptado) | RN-ACR-SA-29 |
| Escribe el motivo de la observación. | Error | Observar evidencia | RN-ACR-SA-10 |
| Selecciona un archivo y verifica la regla de revisión del origen. | Error | Subsanar evidencia | RN-ACR-SA-11 |
| Indica una fecha posterior y el sustento. | Error | Solicitar reprogramación | RN-ACR-SA-13 |
| Solicitud en revisión | Aviso | Solicitar reprogramación | RN-ACR-SA-13 |
| No puedes evaluar tu propia solicitud. | Error | Rechazo del servidor al intentar abrir o registrar la evaluación de una solicitud propia; el solicitante no ve el botón | RN-ACR-SA-14 |
| Registra el sustento de la decisión. | Error | Evaluar reprogramación | RN-ACR-SA-14 |
| Indica una nueva fecha posterior a la vigente. | Error | Evaluar reprogramación | RN-ACR-SA-14 |
| La fecha no puede superar la fecha de eficacia vigente. Modifica primero la programación de eficacia si corresponde. | Error | Evaluar reprogramación | RN-ACR-SA-14 |
| Error al procesar su solicitud. Intente nuevamente. | Error | Cualquier operación | Convenciones del capítulo 5 |
| Carga recibida. Guardado pendiente de confirmación. | Aviso adoptado | Guardado de documentos del análisis o evidencias aún en cola | RN-ACR-SA-28, sección 8.4 |
| No se guardó ningún archivo de esta carga. Intenta nuevamente. | Error adoptado | Fallo definitivo del guardado de documentos del análisis o evidencias | RN-ACR-SA-28, sección 8.4 |

## D.2 Confirmaciones de resultado

| Literal | Tipo | Dónde se muestra | Regla |
|---|---|---|---|
| Análisis guardado | Confirmación | Guardar análisis | RN-ACR-05 |
| ¿Reemplazar la descripción actual por las respuestas del 5W + 1H? | Confirmación | Generar descripción desde 5W + 1H con una descripción existente | RN-ACR-06 |
| Nivel actualizado; conexiones conservadas. | Confirmación | Mapa de causas | RN-ACR-08 |
| Acción guardada | Confirmación | Diálogo de acción | RN-ACR-16 |
| Acción retirada | Confirmación | Plan de acción | RN-ACR-SA-22 |
| Plan aprobado · ACR en ejecución | Confirmación | Aprobación | RN-ACR-22 |
| Designación de eficacia guardada | Confirmación | Designación de eficacia | RN-ACR-25 |
| Estado de la designación | Etiqueta | Panel de programación de eficacia de SIGTASA Calidad (literal adoptado) | RN-ACR-25 |
| Pendiente de designación o ajuste | Valor informativo | Panel de SIGTASA Calidad si falta una designación válida (literal adoptado) | RN-ACR-25 |
| Designación registrada | Valor informativo | Panel de SIGTASA Calidad si la designación vigente es válida | RN-ACR-25 |
| Acciones en seguimiento | Etiqueta | Contador de acciones asignadas no completadas en Mis pendientes | RN-ACR-SA-23 |
| Acciones completadas | Etiqueta | Contador de acciones asignadas completadas en Mis pendientes | RN-ACR-SA-23 |
| Orígenes con pendientes | Etiqueta | Contador de orígenes distintos con alguna acción en seguimiento o evidencia por revisar, según la vista | RN-ACR-SA-23 |
| Evidencias por revisar | Etiqueta | Contador de evidencias pendientes que puede revisar el evaluador en su nivel | RN-ACR-SA-23 |
| Expedientes | Etiqueta | Contador de expedientes distintos con alguna evidencia por revisar por el evaluador | RN-ACR-SA-23 |
| Evidencia guardada en preparación | Confirmación | Cargar evidencia | RN-ACR-SA-05 |
| Evidencia enviada a revisión | Confirmación | Cargar evidencia con envío | RN-ACR-SA-05 |
| Evidencia enviada | Confirmación | Enviar evidencia | RN-ACR-SA-06 |
| Evidencia aprobada | Confirmación | Revisar evidencia | RN-ACR-SA-08 |
| Evidencia aprobada y derivada al siguiente nivel | Confirmación | Revisar evidencia | RN-ACR-SA-08 |
| Evidencias completas · ACR cerrado automáticamente | Confirmación | Revisar evidencia | RN-ACR-26 |
| Evidencia observada | Confirmación | Observar evidencia | RN-ACR-SA-10 |
| Nueva versión enviada a revisión <nivel en minúsculas> | Confirmación | Subsanar evidencia | RN-ACR-SA-11 |
| Solicitud enviada al coordinador | Confirmación | Solicitar reprogramación | RN-ACR-SA-13 |
| Decisión registrada | Confirmación | Evaluar reprogramación | RN-ACR-SA-14 |
| Bandeja exportada a Excel | Confirmación | Exportar a Excel | RN-ACR-SA-24 |
| Acciones exigibles al corte completadas sin fecha efectiva de cumplimiento | Encabezado de Excel (adoptado) | Columna 23 de la exportación de la bandeja | RN-ACR-SA-24 |
| Hallazgo ya vinculado: se conserva el expediente y su fecha de gatillado | Confirmación | Recepción de un caso ya vinculado | RN-ACR-IO-01 |
| Responsable no válido: expediente pendiente de asignación. | Confirmación | Respuesta al origen con expediente creado (literal adoptado) | RN-ACR-IO-03 |

## D.3 Etiquetas del historial

| Literal | Cuándo se registra |
|---|---|
| Caso recibido | Se recibe un caso con datos de la bandeja |
| ACR gatillado automáticamente | Un origen gatilla un caso |
| ACR gatillado automáticamente sin responsable | Un origen gatilla un caso sin responsable válido |
| Responsable recibido del hallazgo | El origen entrega el responsable |
| Responsable predeterminado por área | SHO entrega el responsable predeterminado |
| ACR asignado | El coordinador asigna |
| Responsable reasignado | El coordinador reasigna |
| Propuesta enviada | El responsable envía la propuesta |
| Propuesta devuelta | El coordinador devuelve la propuesta |
| Plan aprobado · Ejecución habilitada | El coordinador aprueba |
| Plan aprobado · Retorno a Calidad simulado | Se pone a disposición de Calidad el plan aprobado (literal adoptado) |
| Controles vinculados a SHO · Simulación | Se generan los controles de SHO |
| Acción agregada | El responsable agrega una acción |
| Análisis guardado | El Responsable del ACR guarda el análisis correctamente |
| Acción retirada | El Responsable del ACR confirma el retiro y se completa; el comentario contiene la descripción de la acción |
| Acción actualizada | El responsable modifica una acción |
| Verificador de eficacia designado | Se designa el verificador |
| Designación de eficacia modificada | Se modifica la designación |
| Evidencia registrada | Se guarda una evidencia en preparación |
| Evidencia enviada a revisión | Se guarda y envía una evidencia |
| Evidencia enviada | Se envía una evidencia |
| Evidencia aprobada · <nivel> | Un evaluador aprueba |
| Evidencia observada · <nivel> | Un evaluador observa |
| Evidencia subsanada y reenviada | El responsable subsana |
| Reprogramación solicitada | El responsable solicita |
| Reprogramación aprobada | El coordinador aprueba |
| Reprogramación rechazada | El coordinador rechaza |
| Acción completada | La acción se completa |
| Control completado | El control de SHO se completa |
| PAC completado · Retorno al origen simulado | Cierre en Auditorías |
| Plan completado · Retorno a Calidad simulado | Cierre en Calidad |
| Resultado de cierre disponible para SHO · Simulación | Cierre en SHO |
| ACR cerrado automáticamente | El expediente se cierra |

## D.4 Textos de diálogos y avisos de pantalla

| Literal | Dónde |
|---|---|
| Asignar ACR / Reasignar responsable | Título del diálogo de asignación |
| Enviar propuesta | Título del diálogo de envío: "<Coordinador ACR> recibirá un aviso y la propuesta aparecerá entre sus pendientes de aprobación."; con varios, "<Lista de coordinadores ACR> recibirán un aviso y la propuesta aparecerá entre sus pendientes de aprobación."; sin coordinador habilitado, "La propuesta quedará pendiente de aprobación." (dos últimos literales adoptados, RN-ACR-24) |
| Revisar y aprobar propuesta | Título del diálogo de aprobación; descripción "La aprobación habilita las acciones y el envío de sus evidencias." (en SHO "La aprobación habilita la ejecución y genera en la demo un control por acción.") |
| Devolver propuesta | Título del diálogo de devolución; descripción "El motivo de devolución quedará visible para el responsable del ACR." |
| Motivo de devolución | Aviso en el detalle del expediente observado |
| Agregar acción al plan / Editar acción | Título del diálogo de acción |
| Retirar acción | Título de la confirmación |
| Modificar designación de eficacia | Título de M12. La designación inicial se realiza en M07, sin diálogo independiente. |
| Programación de verificación de eficacia | Panel del plan de Calidad |
| Cargar evidencia | Título del diálogo de carga |
| Enviar evidencia | Título de la confirmación: "Se registrará la entrega de «<título>». La primera revisión corresponde al nivel <nivel>." |
| Revisar evidencia · <nivel> | Título del diálogo de revisión |
| Observar evidencia | Título del diálogo: "La evidencia «<título>» volverá al responsable de la acción para su subsanación." |
| Subsanar evidencia | Título del diálogo de subsanación |
| Solicitar reprogramación | Título: "Compromiso vigente: <fecha>. El coordinador decide la nueva fecha." |
| Evaluar reprogramación | Título del diálogo de evaluación |
| Vista previa | Acción adoptada para abrir el visor de documentos (PDF y DOCX) o de imágenes (PNG y JPG) al evaluar una evidencia o reprogramación |
| Descargar archivo | Acción adoptada para abrir la descarga de XLSX al evaluar una evidencia o reprogramación |
| Notificaciones pendientes | Título: "Tareas y avisos del perfil actual." |
| Este perfil no tiene avisos pendientes. | Diálogo de notificaciones sin avisos |
| Aún no hay casos | Estado vacío de la bandeja sin casos |
| No encontramos casos | Estado vacío de la bandeja con filtros |
| Aún no hay evidencias | Estado vacío de Evidencias |
| Sin resultados para esta vista | Estado vacío de Mis pendientes |
| Plan por aprobar | Progreso de las acciones antes de la aprobación |
| Gestión del ACR finalizada · Retorno al origen simulado | Aviso del expediente Cerrado de Auditorías |
| Retorno a SIGTASA Auditorías · Simulación | Aviso del plan de Auditorías |
| Retorno a SIGTASA Calidad · Simulación | Aviso de la programación de eficacia |
| Controles vinculados en Registro de Controles de SHO · integración simulada. | Aviso del plan de SHO |
| El coordinador aprueba el plan para habilitar la ejecución y la carga de evidencias. | Aviso de Evidencias con el plan sin aprobar |
| El sustento queda asociado al control en SHO. Revisión de Higiene Ocupacional simulada. | Aviso de Evidencias de SHO |
| Carga, envía o subsana evidencias de las acciones que tienes asignadas. | Subtítulo de Evidencias del responsable |
| Consulta la evidencia, su versión y las revisiones aplicables. | Subtítulo de Evidencias de los demás perfiles |
| Sin acciones exigibles al corte | Tarjeta de adherencia de un expediente abierto sin acciones exigibles al corte (RN-ACR-SA-19) |
| `<cumplidas>` de `<total>` acciones del plan cumplidas en plazo | Tarjeta del Plan de acción y texto de ayuda de la Bandeja cuando la adherencia final es calculable; el total es el de acciones del plan aprobado (RN-ACR-SA-19, D-74; adoptado) |
| Sin acciones en el plan aprobado | Explicación de "No aplica" para un expediente Cerrado cuyo plan aprobado no tiene acciones (RN-ACR-SA-19, D-74; adoptado) |
| Faltan datos de compromiso o cumplimiento | Explicación de "No aplica" para un expediente Cerrado con alguna acción sin compromiso vigente o sin fecha efectiva de cumplimiento (RN-ACR-SA-19, D-74; adoptado) |

## D.5 Avisos de las notificaciones
Etiquetas del diálogo "Notificaciones pendientes" (RN-ACR-30). Los literales son los del prototipo V14, salvo "Plazo de ACR vencido", que quita la palabra "referencial" del prototipo (literal adoptado).

| Literal | Aviso | Destino de Abrir |
|---|---|---|
| Nuevo ACR por asignar | Expediente Pendiente de asignación, para el Coordinador ACR del origen | Formato ACR (P03), sin filtro |
| Propuesta pendiente de aprobación | Expediente Pendiente de aprobación, para los coordinadores habilitados según RN-ACR-24 | Formato ACR (P03), sin filtro |
| Plazo de ACR vencido | Estado del plazo de presentación Vencido, para el Responsable del ACR asignado y el Coordinador ACR del origen | Formato ACR (P03), sin filtro |
| ACR asignado para elaborar | Expediente En elaboración, para el Responsable del ACR | Formato ACR (P03), sin filtro |
| Propuesta devuelta | Expediente Observado, para el Responsable del ACR | Formato ACR (P03), sin filtro |
| Reprogramación pendiente de evaluación | Solicitud pendiente, para el Coordinador ACR del origen | Plan de acción (P04), sin filtro, con las opciones de evaluación de las filas que correspondan |
| Evidencia por revisar | Evidencia Pendiente de revisión en su nivel, para el Coordinador evaluador | Evidencias (P05), filtrada por acción, con el diálogo de revisión de la evidencia del aviso si sigue habilitado |
| Pendiente de evidencia | Acción sin evidencia, para el Responsable de la acción | Evidencias (P05), filtrada por acción, sin diálogo automático |
| Pendiente de envío | Evidencia En preparación, para el Responsable de la acción | Evidencias (P05), filtrada por acción, sin diálogo automático |
| Evidencia observada | Evidencia Observada, para el Responsable de la acción | Evidencias (P05), filtrada por acción, con el diálogo de subsanación si la evidencia sigue Observada y el usuario puede gestionarla |
