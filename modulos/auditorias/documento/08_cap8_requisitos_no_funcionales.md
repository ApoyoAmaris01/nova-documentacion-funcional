# 8. Requisitos no funcionales

Los requisitos se identifican `RNF-AU-NN`. Solo se fijan valores con fuente o ya adoptados en el documento. Los que no la tienen figuran como «Por definir»: no son compromisos ni referencias de diseño, y no se declara conformidad sobre ellos hasta que se definan (Anexo B, B-75). Un valor marcado «por validar» conserva la condición de su validación abierta. [DEF. ANALISTA 23/12/2026]

## 8.1 Por dominio

| ID | Dominio | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|---|
| RNF-AU-01 | PRO | La generación automática produce un solo programa por especialidad y año aunque el proceso se ejecute a la vez o se reintente (RN-AU-PRO-01) | Se ejecuta dos veces simultáneas y con el fallo de una especialidad: no hay duplicados y la pendiente se completa | P-07 |
| RNF-AU-02 | EVA | La finalización de la evaluación no sobrescribe decisiones ajenas ni concluye registros modificados | Si cambia una auditoría antes de confirmar, no se finaliza ninguna, se muestra el mensaje de concurrencia y las decisiones válidas se conservan | Ninguno |
| RNF-AU-03 | PLA | Un reintento del envío del plan o del informe no crea otro documento, aviso ni solicitud | Se simula el fallo de la notificación y se reintenta | Ninguno |
| RNF-AU-04 | HAL | La carga masiva se registra completa o no se registra, y su reintento no duplica hallazgos (RN-AU-HAL-05; carga total o nula por validar, B-33) | Se prueba un archivo con una fila inválida y un reintento de un archivo válido | P-13 |
| RNF-AU-05 | EFI | La conclusión de una verificación produce un solo efecto aunque se repita o se reintente (RN-AU-EFI-09) | Se repite la finalización No eficaz: se genera una sola versión sucesora | Ninguno |
| RNF-AU-06 | ADT | Un reintento técnico no duplica solicitudes de evaluación ni avisos | Se repite la recepción de la misma solicitud | Ninguno |

## 8.2 Transversales

### Rendimiento, disponibilidad y escalabilidad

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-AU-07 | Los listados, el detalle de los registros y las operaciones de guardado responden en un tiempo acordado | Percentil 95 contra el umbral y el volumen definidos; ambos por definir | P-01, P-02 |
| RNF-AU-08 | El módulo cumple la disponibilidad acordada | Medición en la ventana de servicio acordada; porcentaje y ventana por definir | P-03 |
| RNF-AU-09 | El módulo admite el volumen y la concurrencia acordados, con su crecimiento previsto | Prueba de carga con las cifras definidas; todas por definir (B-01) | P-04 |

### Concurrencia

| ID | Requisito | Valor o condición de prueba |
|---|---|---|
| RNF-AU-10 | Si otra persona cambió el registro desde que se abrió, no se guarda | Dos sesiones modifican el mismo registro: la segunda recibe «La información fue modificada por otro usuario. Actualice la vista e intente nuevamente.» (literal adoptado) |
| RNF-AU-11 | Pulsar dos veces una confirmación ejecuta la operación una sola vez | Se prueba con doble pulsación y con dos solicitudes simultáneas |
| RNF-AU-12 | La unicidad y los registros vigentes únicos del capítulo 7 se mantienen ante operaciones simultáneas | Se prueban altas y asignaciones simultáneas: no hay códigos, fichas, verificaciones ni responsables vigentes duplicados |

### Seguridad

| ID | Requisito | Valor o condición de prueba |
|---|---|---|
| RNF-AU-13 | La identidad, los perfiles y los permisos los administra NOVA Seguridad; el módulo no crea credenciales, usuarios, perfiles ni roles. Solo acceden usuarios de TASA | Se revisa que no existan altas de usuarios ni almacenamiento de credenciales |
| RNF-AU-14 | Cada operación valida en el servidor los permisos, la norma, la Unidad Operativa cuando corresponde, la asignación y el estado; ocultar un botón no es un control | Se invocan las operaciones directamente con un usuario sin permiso: se rechazan |
| RNF-AU-15 | Los enlaces directos, las descargas y los documentos adjuntos respetan el mismo alcance que las pantallas | Se abre el enlace de un registro y de un archivo fuera del alcance: no se revelan datos |
| RNF-AU-16 | Los accesos sin matriz definida no se implementan ni se habilitan (B-74) | Se verifica que los accesos «Por definir» del capítulo 7 no estén disponibles |

### Auditoría y trazabilidad

| ID | Requisito | Valor o condición de prueba |
|---|---|---|
| RNF-AU-17 | Las tablas propias registran creación y actualización, y autorización y eliminación donde aplican, con usuario y marca de tiempo en UTC; los procesos automáticos usan la cuenta de servicio | Se revisan los registros de cada operación |
| RNF-AU-18 | Las eliminaciones permitidas son lógicas y los códigos no se reutilizan | Se elimina un registro y se registra otro: el anterior se conserva y su código no se repite |
| RNF-AU-19 | Se conservan sin sobrescribir las rondas de evaluación finalizadas, las reprogramaciones, las suspensiones, las participaciones, las asignaciones y los documentos enviados | Se repite cada operación y se consulta la anterior |

### Integraciones, reintentos y operación

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-AU-20 | Un fallo de comunicación o de un sistema externo no revierte la operación de negocio registrada | Se simula la indisponibilidad de cada servicio: la operación se conserva y el efecto queda pendiente | Ninguno |
| RNF-AU-21 | Los fallos transitorios se reintentan con espera creciente y tope, conservando la identificación del envío. Los rechazos por datos, autorización o referencia no identificada no se reintentan automáticamente (B-54) | Se simulan ambos tipos de fallo y se comprueba que no hay duplicados | P-05, P-06 |
| RNF-AU-22 | Los efectos pendientes entre contextos o con otros sistemas se pueden identificar y regularizar sin duplicarlos (B-54 y B-56) | Se deja un efecto incompleto, se identifica y se completa solo lo que falta | Ninguno |
| RNF-AU-23 | La publicación de información para el Datalake de TASA no modifica ni bloquea las operaciones del módulo; mecanismo y frecuencia quedan fuera de este documento | Se simula su fallo: las operaciones continúan | Ninguno |
| RNF-AU-24 | El módulo se recupera ante una pérdida de servicio según objetivos de respaldo y recuperación acordados | Prueba de restauración contra los objetivos definidos; por definir | P-11 |

El cierre comunicado por ACR sigue los reintentos definidos por ACR (RNF-ACR-14); este capítulo no los redefine.

### Usabilidad, accesibilidad y compatibilidad

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-AU-25 | La interfaz sigue el estándar UX de NOVA | Se revisan estados de vacío, carga, error y éxito, colores por significado y literales del documento | Ninguno |
| RNF-AU-26 | La interfaz es accesible: contraste de 4,5:1 en texto normal y 3:1 en texto grande y controles, foco visible de 2 píxeles, área táctil de al menos 44 por 44 píxeles y uso con teclado. El estado no se comunica solo con color | Se prueba con teclado, lector de pantalla y medición de contraste [UX-03.2, UX-03.4, UX-03.5] | Ninguno |
| RNF-AU-27 | La interfaz se adapta a escritorio (desde 1200 píxeles), tableta (de 768 a 1199) y móvil (menos de 768) sin ocultar datos de las tablas | Se prueba en los tres anchos [UX-05.8, tabla de retículas] | Ninguno |
| RNF-AU-28 | Ante un fallo se conservan los datos ingresados y se muestra un mensaje con salida; la falta de un campo obligatorio lleva el foco al primero que falta | Se simula un fallo al registrar: «Error al procesar su solicitud. Intente nuevamente.» (literal adoptado) | Ninguno |
| RNF-AU-29 | La interfaz se muestra en español, con fechas dd/mm/aaaa en la hora de Lima | Se revisa en todas las pantallas y alrededor de la medianoche UTC | Ninguno |
| RNF-AU-30 | El módulo funciona en los navegadores que NOVA soporte | Se prueba en la lista acordada; por definir | P-10 |

### Archivos

| ID | Requisito | Valor o condición de prueba | Parámetro |
|---|---|---|---|
| RNF-AU-31 | Los archivos se guardan en el Repositorio Digital y se asocian solo cuando se confirma el guardado; el módulo dueño valida el permiso antes de recuperarlos | Se simula un guardado incompleto: no se asocia y el reintento no duplica registros | Ninguno |
| RNF-AU-32 | El servidor valida tamaño, cantidad y formato de cada archivo según su tipo (RN-AU-EFI-07, RN-AU-PLA-16, RN-AU-ADT-05) | Se prueban archivos en el límite, por encima y de formato no admitido | P-08, P-09 |

Los límites y formatos de los documentos del hallazgo están pendientes (B-31); los formatos de los adjuntos del plan y del informe (B-25) y del documento de experiencia (B-50) no están definidos.

## 8.3 Condiciones de prueba

- Las pruebas usan datos ficticios y perfiles de cada rol y de cada asignación.
- Las pruebas de rendimiento registran el percentil 95 y requieren los parámetros P-01, P-02 y P-04 definidos.
- No se declara conformidad de un requisito sin evidencia de su prueba ni sobre un valor «Por definir».

## 8.4 Parámetros operativos

| Parámetro | Valor inicial | Quién lo define | Regla o requisito |
|---|---|---|---|
| P-01 Tiempo de respuesta de consultas (percentil 95) | Por definir | Líder Técnica | RNF-AU-07 |
| P-02 Tiempo de respuesta de guardado (percentil 95) | Por definir | Líder Técnica | RNF-AU-07 |
| P-03 Disponibilidad y ventana de servicio | Por definir | Líder Técnica y Owner del proyecto | RNF-AU-08 |
| P-04 Volumen, usuarios concurrentes y crecimiento | Por definir | Owner del proyecto | RNF-AU-09 |
| P-05 Número máximo de reintentos | Por definir | Arquitecto de software y Líder Técnica | RNF-AU-21 |
| P-06 Espera entre reintentos | Creciente; intervalos por definir | Arquitecto de software y Líder Técnica | RNF-AU-21 |
| P-07 Hora de generación del programa anual | Primer día del año, hora de Lima; hora exacta por definir (B-06) | Equipo de desarrollo | RN-AU-PRO-01 |
| P-08 Tamaño máximo por archivo | 10 MB en plan, informe, evidencias de eficacia, certificado y experiencia | Analista Funcional (decisión D-35) | RNF-AU-32 |
| P-09 Cantidad de archivos | Plan e informe: uno (el del plan, por validar, B-25); eficacia: de uno a cinco al finalizar | Analista Funcional (decisión D-35) | RN-AU-PLA-16, RN-AU-EFI-07 |
| P-10 Navegadores soportados | Por definir | Arquitecto de software | RNF-AU-30 |
| P-11 Objetivos de respaldo y recuperación | Por definir | Arquitecto de software y Líder Técnica | RNF-AU-24 |
| P-12 Registros por página en los listados | Por definir (diseño sin aprobar, B-58) | Owner del proyecto | Convenciones de los casos de uso |
| P-13 Filas máximas de la carga masiva | Por definir | Líder Técnica | RNF-AU-04 |

Los plazos y periodicidades de negocio se rigen por sus reglas y validaciones: cierre del registro de auditorías (RN-AU-PRO-10, B-09), plazo de asignación del hallazgo (B-36), semáforo y recordatorios de eficacia (RN-AU-EFI-13, B-43) y recordatorio de evaluaciones de auditores (RN-AU-ADT-12, B-05).
