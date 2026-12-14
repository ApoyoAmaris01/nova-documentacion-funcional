# 8. Requisitos no funcionales

Los requisitos se identifican `RNF-ACR-NN`. Los valores de rendimiento, capacidad, disponibilidad y archivos son valores iniciales de referencia adoptados por el analista porque ninguna fuente los fija; el Anexo B los lista para que la Líder Técnica o el Arquitecto de software los ajusten. Se expresan como referencia de diseño y no como compromiso contractual. [ESTÁNDAR FUNCIONAL NOVA §9] [DEF. ANALISTA 03/12/2026]

## 8.1 Por dominio

### BC01 Expediente ACR

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-01 | La bandeja de ACR muestra la primera página en el tiempo de referencia con filtros aplicados | Percentil 95 en menos de P-01 segundos con el volumen de referencia P-10 | P-01, P-10 |
| RNF-ACR-02 | El detalle del expediente con su Formato ACR y plan se muestra en el tiempo de referencia | Percentil 95 en menos de P-02 segundos | P-02 |
| RNF-ACR-03 | Guardar el análisis (5W + 1H, mapa y causas) responde en el tiempo de referencia | Percentil 95 en menos de P-03 segundos para un mapa de hasta P-11 porqués | P-03, P-11 |
| RNF-ACR-04 | El mapa de causas permite editar con fluidez hasta el número de porqués de referencia y reubica niveles sin recargar la página | Se prueba con un mapa de P-11 porqués y los niveles del 1 al 8 | P-11 |
| RNF-ACR-05 | Aprobar o devolver una propuesta es una operación atómica: el expediente, las fechas originales de las acciones y los controles de SHO se guardan juntos o no se guarda ninguno | Se prueba con un fallo simulado a mitad de la operación | Ninguno |
| RNF-ACR-06 | Dos personas que aprueban a la vez el mismo expediente: la primera operación se aplica y la segunda recibe "La propuesta ya fue procesada." | Se prueba con dos solicitudes simultáneas | Ninguno |

### BC02 Seguimiento de acciones

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-ACR-07 | Mis pendientes se muestra en el tiempo de referencia con todas las acciones del Responsable de acción | Percentil 95 en menos de P-01 segundos para hasta P-12 acciones asignadas | P-01, P-12 |
| RNF-ACR-08 | Dos evaluadores que revisan a la vez la misma evidencia: solo se registra la primera decisión; la segunda se rechaza porque la evidencia ya no está Pendiente de revisión en su nivel | Se prueba con dos solicitudes simultáneas | Ninguno |
| RNF-ACR-09 | El cálculo de avance, adherencia y retraso se obtiene con las vistas de consulta y no se almacena | Se prueba que los indicadores coinciden con los escenarios de CU-ACR-19 | Ninguno |
| RNF-ACR-10 | Cada archivo que se carga en el módulo respeta el tamaño y los formatos permitidos y cada carga respeta el máximo de archivos; si no, se rechaza toda la carga con el motivo (RN-ACR-SA-28); los archivos válidos se almacenan con su versión | Se prueban archivos en el límite y fuera de él | P-04, P-05, P-06 |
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
| RNF-ACR-34 | El almacenamiento de archivos es un servicio con límites de tamaño y formato por archivo y de cantidad por carga; el prototipo solo guarda el nombre | Se prueban archivos en el límite | P-04, P-05, P-06 |
| RNF-ACR-35 | La exportación a Excel de la bandeja se completa en el tiempo de referencia hasta el volumen de referencia | Se prueba la exportación con el volumen de referencia | P-17 |

## 8.3 Condiciones de prueba

- Las pruebas se ejecutan con datos ficticios de los cuatro orígenes y con los perfiles simulados.
- Las pruebas de rendimiento usan el volumen de referencia y registran el percentil 95.
- No se declara conformidad de un requisito sin evidencia de su prueba. [ESTÁNDAR FUNCIONAL NOVA §7]

## 8.6 Parámetros operativos

| Parámetro | Valor inicial | Quién lo cambia | Regla o requisito |
|---|---|---|---|
| P-01 Tiempo de respuesta de listas (percentil 95) | 3 segundos | Líder Técnica | RNF-ACR-01, RNF-ACR-07 |
| P-02 Tiempo de respuesta del detalle del expediente | 3 segundos | Líder Técnica | RNF-ACR-02 |
| P-03 Tiempo de respuesta al guardar el análisis | 5 segundos | Líder Técnica | RNF-ACR-03 |
| P-04 Tamaño máximo por archivo | 25 MB | Líder Técnica | RNF-ACR-10, RNF-ACR-34 |
| P-05 Máximo de archivos por carga | 10 | Líder Técnica | RNF-ACR-10, RNF-ACR-34 |
| P-06 Formatos permitidos | PDF, DOCX, XLSX, JPG, PNG | Líder Técnica | RNF-ACR-10, RNF-ACR-34 |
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

Las cifras P-01 a P-06, P-08 a P-17 son valores iniciales adoptados por el analista el 03/12/2026 como referencia de diseño; P-07, P-18 a P-22 provienen del prototipo V14 o de las respuestas de aclaración y el Anexo B las identifica. [HTML V14] [DEF. ANALISTA 03/12/2026]
