# 8. Requisitos no funcionales

Los requisitos se identifican `RNF-ACR-NN`. Los valores de rendimiento, capacidad y disponibilidad adoptados sin fuente son referencias de diseño, no compromisos contractuales; el Anexo B indica quién los valida. Para archivos, la sección 8.6 distingue los valores de referencia de los límites acordados para ACR. [ESTÁNDAR FUNCIONAL NOVA §9] [DEF. ANALISTA 03/12/2026]

## 8.1 Por dominio

### BC01 Expediente ACR

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-01 | La bandeja de ACR muestra la primera página en el tiempo de referencia con filtros aplicados | Percentil 95 en menos de P-01 segundos con el volumen de referencia P-10 | P-01, P-10 |
| RNF-ACR-02 | El detalle del expediente con su Formato ACR y plan se muestra en el tiempo de referencia | Percentil 95 en menos de P-02 segundos | P-02 |
| RNF-ACR-03 | Guardar el análisis (5W + 1H y, si se editan, mapa y causas) responde en el tiempo de referencia | Percentil 95 en menos de P-03 segundos para un mapa de hasta P-11 porqués | P-03, P-11 |
| RNF-ACR-04 | El mapa de causas permite editar con fluidez hasta el número de porqués de referencia y reubica niveles sin recargar la página | Se prueba con un mapa de P-11 porqués y los niveles del 1 al 8 | P-11 |
| RNF-ACR-05 | Aprobar o devolver una propuesta es una operación atómica: el expediente, las fechas originales de las acciones y los controles de SHO se guardan juntos o no se guarda ninguno | Se prueba con un fallo simulado a mitad de la operación | Ninguno |
| RNF-ACR-06 | Dos personas que aprueban a la vez el mismo expediente: la primera operación se aplica y la segunda recibe "La propuesta ya fue procesada." | Se prueba con dos solicitudes simultáneas | Ninguno |

### BC02 Seguimiento de acciones

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-07 | Mis pendientes se muestra en el tiempo de referencia con todas las acciones del Responsable de acción | Percentil 95 en menos de P-01 segundos para hasta P-12 acciones asignadas | P-01, P-12 |
| RNF-ACR-08 | Dos evaluadores que revisan a la vez la misma evidencia: solo se registra la primera decisión; la segunda se rechaza porque la evidencia ya no está Pendiente de revisión en su nivel | Se prueba con dos solicitudes simultáneas | Ninguno |
| RNF-ACR-09 | El cálculo de avance, adherencia y retraso se obtiene con las vistas de consulta y no se almacena | Se prueba que los indicadores coinciden con los escenarios de CU-ACR-19 | Ninguno |
| RNF-ACR-10 | Los archivos respetan el tamaño, el formato, el máximo por carga de documentos del análisis y el cupo acumulado por acción para evidencias, según corresponda (RN-ACR-SA-28). Si no, se rechaza la carga completa. | Se prueban los límites, las cargas sucesivas y una subsanación con el cupo completo. | P-04, P-05, P-06, P-23 |
| RNF-ACR-11 | El corte diario de plazos usa la hora de Lima y vence la fecha compromiso al terminar el día | Se prueba con cortes alrededor de medianoche UTC y hora de Lima | P-07 |

### BC03 Integración con orígenes

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-12 | La recepción de un caso responde al origen en el tiempo de referencia | Percentil 95 en menos de P-08 segundos | P-08 |
| RNF-ACR-13 | La recepción es idempotente: el reenvío de la misma pareja origen y referencia no crea otro expediente aunque ambos lleguen a la vez | Se prueba con dos solicitudes simultáneas | Ninguno |
| RNF-ACR-14 | Al comunicar el cierre al receptor o la aprobación a SIGTASA Calidad, son transitorios el tiempo de respuesta agotado, la interrupción de la conexión y la indisponibilidad temporal del receptor. Se reintentan según P-13 y P-14 conservando la identificación del hito: el receptor pudo haberlo procesado sin que ACR recibiera la confirmación y un reenvío no debe duplicar el efecto. Son permanentes los rechazos que requieren corregir el envío o su configuración, como datos obligatorios faltantes o inválidos, una versión del contrato no admitida o falta de permisos. No se reintentan automáticamente. Si el fallo es permanente o se agotan los reintentos, ACR genera el reporte de P-15 para consulta de soporte, sin enviarlo automáticamente, y la comunicación queda pendiente de reencolado manual tras atender la causa (RNF-ACR-26). El expediente no cambia de estado y ningún usuario del módulo ve un mensaje de error. Los códigos de respuesta y la forma de confirmación se definen en el contrato de cada receptor. | Se simula un envío procesado sin confirmación y un rechazo que exige corrección; se comprueban los reintentos, la ausencia de duplicados y la disponibilidad del reporte | P-13, P-14, P-15 |
| RNF-ACR-15 | La derivación, la consulta y la comunicación de hitos usan el contrato vigente acordado entre ACR y el sistema que participa en cada intercambio. La versión se registra en la ficha del contrato; no se exige un campo de versión en cada mensaje. Las dos partes acuerdan cualquier cambio y su entrada en vigor antes de activarlo. Un cambio incompatible requiere una nueva versión de la ficha. Si un intercambio no es compatible con el contrato admitido, el receptor devuelve el motivo y no crea ni modifica registros de negocio. ACR trata este rechazo en una comunicación de salida como un fallo permanente, sin reintento automático (RNF-ACR-14). | Se comprueba que un envío conforme no necesita un campo de versión y que un intercambio incompatible se rechaza sin cambios de negocio | Ninguno |

## 8.2 Transversales

### Seguridad

| ID | Requisito | Valor o condición de prueba |
|---|---|---|
| RNF-ACR-16 | Cada operación valida en el servidor el perfil, el origen y el estado; ocultar un botón no es un control | Se prueba invocando directamente cada servicio con un perfil sin permiso |
| RNF-ACR-17 | Los enlaces directos a un expediente fuera del ámbito del perfil no revelan datos y llevan a la bandeja | Se prueba abriendo el enlace con otro perfil |
| RNF-ACR-18 | Los textos ingresados se codifican al mostrarse para impedir la inyección de código en la página | Se prueba con texto que contiene etiquetas |
| RNF-ACR-19 | Las consultas usan parámetros y no concatenan texto del usuario | Se revisa por análisis de código |
| RNF-ACR-20 | La autenticación y los perfiles los provee Seguridad NOVA; el módulo no guarda credenciales ni perfiles propios | Se revisa que no existan tablas de credenciales |
| RNF-ACR-21 | El documento y los datos del módulo no tienen restricciones de confidencialidad adicionales; el acceso a cada expediente sigue la visibilidad por perfil | Se prueba la visibilidad de cada perfil |

### Auditoría y trazabilidad

| ID | Requisito | Valor o condición de prueba |
|---|---|---|
| RNF-ACR-22 | Cada hecho de negocio registra su actor y fecha en el historial; cada tabla registra quién y cuándo creó y modificó | Se prueba que cada operación genera el hecho y el registro de auditoría |
| RNF-ACR-23 | El historial y las decisiones no se modifican ni se eliminan desde la aplicación | Se prueba que no existen operaciones de modificación |

### Disponibilidad, operación y soporte

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-24 | El módulo está disponible en el horario laboral de la operación con la disponibilidad de referencia | Medición mensual | P-09 |
| RNF-ACR-25 | Soporte puede ajustar el plazo de elaboración y los niveles de revisión de cada origen sin publicar una versión nueva | Se prueba el cambio de un parámetro y su efecto solo en los expedientes nuevos | Ninguno |
| RNF-ACR-26 | Soporte puede reencolar una comunicación de cierre o de aprobación a SIGTASA Calidad que quedó pendiente, tras atender la causa y conservando la identificación del hito | Se prueba el reencolado | Ninguno |
| RNF-ACR-27 | Los errores del servidor en operaciones iniciadas por un usuario muestran "Error al procesar su solicitud. Intente nuevamente." y conservan los datos ingresados | Se prueba con un fallo simulado | Ninguno |

### Usabilidad, accesibilidad y compatibilidad

| ID | Requisito | Valor o condición de prueba |
|---|---|---|
| RNF-ACR-28 | La interfaz sigue las reglas UX/UI de NOVA: paleta de roles semánticos, tipografía, tablas, filtros, formularios y estados | Se revisa contra el estándar UX de NOVA |
| RNF-ACR-29 | La interfaz es accesible: enlace "Ir al contenido", etiquetas en cada campo, anuncios de estado con avisos legibles por lectores de pantalla, foco visible y contraste suficiente según el estándar | Se prueba con teclado y lector de pantalla |
| RNF-ACR-30 | La interfaz es adaptable: la navegación se colapsa en pantallas de tablet y móvil (hasta 1199 y 767 píxeles de ancho) | Se prueba en los tres anchos |
| RNF-ACR-31 | La interfaz se muestra en español y las fechas como dd/mm/aaaa | Se revisa en todas las pantallas |
| RNF-ACR-32 | El módulo funciona en los navegadores vigentes de escritorio y móvil que NOVA soporta | Se prueba en los navegadores de la lista de NOVA |

### Escalabilidad y archivos

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-33 | El módulo se dimensiona para el volumen de referencia y crece sin cambios de diseño hasta diez veces ese volumen | Prueba de carga con el volumen de referencia | P-10, P-12, P-16 |
| RNF-ACR-34 | El almacenamiento de archivos es un servicio con límites de tamaño y formato por archivo y de cantidad por carga; el prototipo solo guarda el nombre. La integración del Repositorio Digital con ACR se delimita en la sección 8.4. | Se prueban archivos en el límite y las condiciones de la sección 8.4 | P-04, P-05, P-06 |
| RNF-ACR-35 | La exportación a Excel de la bandeja se completa en el tiempo de referencia hasta el volumen de referencia | Se prueba la exportación con el volumen de referencia | P-17 |

## 8.3 Condiciones de prueba

- Las pruebas se ejecutan con datos ficticios de los cuatro orígenes y con los perfiles simulados.
- Las pruebas de rendimiento usan el volumen de referencia y registran el percentil 95.
- No se declara conformidad de un requisito sin evidencia de su prueba. [ESTÁNDAR FUNCIONAL NOVA §7]

## 8.4 Ficha funcional del Repositorio Digital para ACR

**Alcance.** ACR usa el Repositorio Digital para guardar y recuperar archivos adjuntos al análisis (CU-ACR-07), archivos de evidencia (CU-ACR-13) y archivos corregidos de subsanación (CU-ACR-16). ACR conserva la relación de negocio con el expediente o con la versión de evidencia, según corresponda. Se mantienen los permisos, estados, reglas de validación y flujos vigentes. No se incluyen los enlaces externos registrados como referencia ni se amplía la consulta en espejo o el retorno a los sistemas de origen. [DEF. ANALISTA 16/12/2026 · D-76]

| Operación funcional | Qué envía ACR | Qué necesita recibir ACR | Condición de aceptación |
|---|---|---|---|
| Guardar archivos del análisis o de evidencias | Los archivos validados y los metadatos que se acuerden con el Repositorio Digital | Resultado que distinga recepción pendiente, confirmación con identificador recuperable por archivo y fallo definitivo | ACR distingue recepción de guardado y asocia los archivos únicamente cuando se confirma la carga completa. |
| Recuperar un archivo | El identificador del archivo asociado al expediente o a la versión de evidencia consultada | El archivo solicitado, o un resultado que permita distinguir una recuperación fallida | El servicio de ACR verifica el permiso y la visibilidad del expediente antes de solicitar el archivo. Un usuario sin acceso no obtiene el archivo ni su referencia técnica. |
| Guardar el archivo de una subsanación | El archivo corregido para una nueva versión de la evidencia existente | Confirmación y un identificador recuperable del archivo corregido | ACR asocia el archivo confirmado a la nueva versión. El archivo anterior permanece consultable en el historial autorizado y no se sobrescribe. La nueva versión no consume otro cupo. Si el guardado falla, no se confirma la subsanación. |

**Carga en cola y resultado final (D-86).** Mientras falte una confirmación, ACR informa que la carga está pendiente de guardado. No presenta archivos nuevos como guardados, no crea evidencias, no consume cupos ni inicia la revisión. Solo confirma el guardado cuando el Repositorio ha confirmado todos los archivos y ACR puede asociarlos juntos sin superar el cupo, incluso ante cargas simultáneas. Para el inicio automático de una acción se registra la fecha de recepción en ACR, en hora de Lima, solo al confirmar íntegramente la primera carga guardada (RN-ACR-SA-26, D-93). Si algún archivo falla de forma definitiva, ACR no registra ninguno de esa carga, conserva los registros y adjuntos previos e informa el fallo. Se puede reintentar sin duplicar registros. La conciliación de archivos ya recibidos, el seguimiento del estado y el tratamiento de confirmaciones tardías se homologan en B-71, sin presumir que el Repositorio admita borrado. [DEF. ANALISTA 16/12/2026]

Solo se admiten adjuntos sin información sensible (RN-ACR-SA-29). ACR no aplica cifrado adicional por archivo; permanecen vigentes el cifrado en tránsito y los controles de almacenamiento y acceso establecidos por NOVA y el Repositorio Digital.

**Consulta de archivos al evaluar (D-89).** En «Revisar evidencia» y «Evaluar reprogramación», el evaluador autorizado puede usar el visor de documentos para PDF y DOCX, el visor de imágenes para PNG y JPG, y la descarga para XLSX. XLSX no tiene vista previa. Si no hay archivo, no se muestran acciones de archivo. El servidor vuelve a validar el permiso y la vinculación del archivo con la versión o solicitud en cada acceso; abrir o descargar no registra una decisión. Esta definición no determina dónde se almacena el sustento de reprogramación ni exige que el Repositorio provea los visores; ambas capacidades se homologan en B-71. [DEF. ANALISTA 16/12/2026]

**Acceso desde la interfaz ACR.** La Guía Paso a Paso para Integrar Nuevas Aplicaciones (Micro-Frontends), secciones 1 y 4 a 7, aplica al tramo navegador → Host de NOVA → servicio de ACR. La interfaz consume las operaciones de ACR por las rutas efímeras privadas que publica el Host. No invoca directamente al Repositorio Digital ni recibe credenciales para hacerlo. Los permisos efectivos del Host no sustituyen la validación del servicio de ACR sobre el expediente, la acción y su archivo.

Esta ficha expresa el intercambio funcional, no un contrato de interfaz publicado. Las validaciones técnicas y de alcance se registran en B-71. [DEF. ANALISTA 16/12/2026 · D-76]

## 8.6 Parámetros operativos

| Parámetro | Valor inicial | Quién lo cambia | Regla o requisito |
|---|---|---|---|
| P-01 Tiempo de respuesta de listas (percentil 95) | 3 segundos | Líder Técnica | RNF-ACR-01, RNF-ACR-07 |
| P-02 Tiempo de respuesta del detalle del expediente | 3 segundos | Líder Técnica | RNF-ACR-02 |
| P-03 Tiempo de respuesta al guardar el análisis | 5 segundos | Líder Técnica | RNF-ACR-03 |
| P-04 Tamaño máximo por archivo | 10 MB | Líder Técnica | RNF-ACR-10, RNF-ACR-34 |
| P-05 Máximo de archivos nuevos por guardado de documentos del análisis (validación y complementarios) | 5 | Líder Técnica | RNF-ACR-10, RNF-ACR-34 |
| P-06 Formatos permitidos | Documentos: DOCX, XLSX y PDF. Imágenes: PNG y JPG. | Líder Técnica | RNF-ACR-10, RNF-ACR-34 |
| P-07 Corte diario de plazos | 00:00 hora de Lima | Soporte | RN-ACR-SA-17, RNF-ACR-11 |
| P-08 Tiempo de respuesta de la recepción de un caso | 2 segundos | Arquitecto de software | RNF-ACR-12 |
| P-09 Disponibilidad en el horario laboral | 99,5 % mensual | Líder Técnica | RNF-ACR-24 |
| P-10 Volumen de referencia de expedientes visibles | 5.000 al 03/12/2026 | Owner del módulo | RNF-ACR-01, RNF-ACR-33 |
| P-11 Porqués por mapa de referencia | 40 | Líder Técnica | RNF-ACR-03, RNF-ACR-04 |
| P-12 Acciones asignadas por responsable de referencia | 200 | Líder Técnica | RNF-ACR-07, RNF-ACR-33 |
| P-13 Reintentos de la comunicación del hito | 5 | Soporte | RNF-ACR-14 |
| P-14 Espera entre reintentos | 1, 2, 4, 8 y 16 minutos | Soporte | RNF-ACR-14 |
| P-15 Reporte por fallo permanente o reintentos agotados | Archivo de texto plano `.txt` disponible para consulta de soporte en una ubicación de acceso restringido, sin envío automático. Contiene código del expediente, sistema receptor, hito, identificador del envío, motivo del fallo, número de intentos y fecha y hora del último intento en UTC. No incluye credenciales, adjuntos ni el contenido completo del envío. La ubicación se define con soporte antes de habilitar la integración. | Soporte | RNF-ACR-14 |
| P-16 Usuarios concurrentes de referencia | 100 al 03/12/2026 | Owner del módulo | RNF-ACR-33 |
| P-17 Tiempo de exportación de la bandeja | 30 segundos | Líder Técnica | RNF-ACR-35 |
| P-18 Plazo de elaboración por origen | SIGTASA Auditorías 15 días calendario; SIGTASA Calidad 15 días calendario con corte a las 17:00; SIGTASA SSOMA 5 días hábiles; SHO 7 días calendario | Soporte | RN-ACR-IO-07 |
| P-19 Casos por página en la bandeja | 5 y 8 | Soporte | Convenciones de los casos de uso |
| P-20 Longitud máxima de la acción | 220 caracteres | Soporte | RN-ACR-16 |
| P-21 Longitud máxima de motivos y comentarios | 600 caracteres | Soporte | RN-ACR-23, RN-ACR-SA-10 |
| P-22 Longitud máxima de la descripción de la evidencia | 1000 caracteres | Soporte | RN-ACR-SA-05 |
| P-23 Máximo acumulado de evidencias distintas por acción | 5; no cuenta las versiones históricas | Owner del módulo | RN-ACR-SA-28, RNF-ACR-10 |

P-04, P-06 y P-23 corresponden al acuerdo con el Owner comunicado por el analista (D-77). P-05 fue fijado por el Analista Funcional (D-97). Una carga de evidencias y un guardado de documentos del análisis no superan 50 MB cada uno, sin equiparar el cupo acumulado por acción con el límite por guardado. Los límites de la interfaz del Repositorio Digital se homologan según B-71. Los demás valores de referencia conservan sus fuentes originales. [DEF. ANALISTA 16/12/2026]
