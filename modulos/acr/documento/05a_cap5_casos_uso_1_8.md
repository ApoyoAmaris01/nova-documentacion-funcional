# 5. Especificación funcional

## 5.1 Casos de uso por dominio

### Convenciones transversales de los casos de uso

Estas convenciones se aplican a todos los casos de uso y no se repiten en cada uno.

| Convención | Definición | Fuente |
|---|---|---|
| Sesión y perfil | El usuario actúa con un perfil efectivo. En esta versión el perfil se elige con el selector "Simular perfil" y el nombre del perfil se muestra junto al nombre de la persona. | HTML V14; RN-ACR-29 |
| Permisos | Cada operación valida perfil, origen y estado en el servidor. Si el perfil no puede ver un expediente, no se abre y el sistema vuelve a la bandeja. | RN-ACR-28; RT-05 |
| Campo obligatorio vacío | El formulario no se guarda y el campo se marca como inválido. Los campos obligatorios muestran "(obligatorio)" en su etiqueta. | HTML V14 |
| Error del servidor | "Error al procesar su solicitud. Intente nuevamente." Los datos ingresados se conservan. Aplica a las operaciones que inicia un usuario; las fallas del retorno al origen y de la comunicación de la aprobación, cuyo actor es el sistema, no lo muestran (RNF-ACR-14). | DEF. ANALISTA 03/12/2026 |
| Paginación | La bandeja muestra 5 u 8 casos por página, con botones Anterior, Siguiente y números de página. | HTML V14 |
| Estado vacío | "Aún no hay casos" si el perfil no tiene casos; "No encontramos casos" si el filtro no devuelve resultados. | HTML V14 |
| Confirmaciones | Las acciones que cambian el estado (enviar propuesta, enviar evidencia, retirar acción) piden confirmación con los botones Cancelar y el de la acción. | HTML V14 |
| Sin conexión | El módulo requiere conexión. No hay modo sin conexión en esta versión. | DEF. ANALISTA 03/12/2026 |
| Fechas | Se muestran como dd/mm/aaaa en la hora de Lima. | RN-ACR-IO-17 |

### Dominio BC03 · Integración con orígenes – Casos de sistema

#### CU-ACR-01 · Recibir un caso derivado del sistema de origen

- **Actor:** Sistema de origen (SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías o SHO).
- **Dominio:** BC03.
- **Pantallas:** ninguna; el resultado se ve en P01 Bandeja de ACR.
- **Reglas:** RN-ACR-IO-01, RN-ACR-IO-02, RN-ACR-IO-03, RN-ACR-IO-04, RN-ACR-IO-05, RN-ACR-IO-06, RN-ACR-IO-07, RN-ACR-IO-12, RN-ACR-IO-13, RN-ACR-IO-17, RN-ACR-IO-18, RN-ACR-IO-19, RN-ACR-IO-20, RN-ACR-IO-22, RNF-ACR-15.
- **Precondiciones:** el origen está activo en el catálogo; el contrato común incluye los ocho campos obligatorios.
- **Flujo principal:**
  1. El origen envía el contrato común con sistema de origen, referencia de origen, título, descripción, clasificación, forma de registro, contexto del origen y, opcionalmente, el responsable; SIGTASA Calidad envía además la fecha y hora de registro, que es la base del plazo.
  2. El sistema valida los ocho campos obligatorios, incluido el identificador de unidad operativa, comprueba que la unidad exista en el maestro, que el origen esté registrado y activo y que se respeten los límites del Anexo A.2. No rechaza una clasificación por estar fuera de los criterios de derivación del origen (RN-ACR-IO-13).
  3. El sistema busca la pareja sistema de origen y referencia de origen.
  4. El sistema crea el expediente con el código `ACR-AAAA-NNN` según RN-ACR-IO-18, fecha de gatillado igual a la fecha base y fecha límite igual a la fecha de gatillado más el plazo del origen. La fecha base es la fecha actual en Lima o, en SIGTASA Calidad, la fecha de registro si la hora es hasta las 17:00 inclusive o el día siguiente si es posterior (RN-ACR-IO-07).
  4a. El sistema determina y conserva el enfoque del expediente según RN-ACR-IO-22.
  4b. El sistema registra el identificador de la unidad operativa y el nombre vigente del maestro en ese momento.
  5. Si el contrato trae el identificador del responsable, el sistema comprueba que corresponda a un usuario habilitado de Seguridad NOVA. Si es válido, deja el expediente En elaboración, registra las fechas de primera y última asignación según RN-ACR-03 y registra "Responsable recibido del hallazgo"; si falta o es inválido, lo deja Pendiente de asignación sin responsable vinculado ni fechas de asignación y registra "ACR gatillado automáticamente sin responsable". Si el identificador informado es inválido, la recepción se acepta y se responde al origen "Responsable no válido: expediente pendiente de asignación." (RN-ACR-IO-03).
  6. El sistema registra el historial "ACR gatillado automáticamente" con la referencia de origen.
  7. El sistema avisa al responsable (si lo hay) o al Coordinador ACR del origen.
- **Flujos alternativos:**
  - FA-01 Reenvío de un caso ya vinculado. En el paso 3 la pareja existe: el sistema no crea otro expediente, conserva la fecha de gatillado, registra el caso recibido como Ya vinculado e informa "Hallazgo ya vinculado: se conserva el expediente y su fecha de gatillado".
  - FA-02 Responsable resuelto por área en SHO. En el paso 5 el contrato de SHO trae el responsable que SHO determinó por área; si el identificador es válido, el sistema lo registra como "Responsable predeterminado por área". Si SHO no envía un responsable válido, aplica el flujo del paso 5 sin responsable vinculado.
  - FA-03 Caso de SIGTASA SSOMA por Auditorías. En el paso 1 el contrato llega desde SIGTASA Auditorías con SIGTASA SSOMA como sistema de origen; el sistema continúa desde el paso 2. Si el paso 5 deja el expediente Pendiente de asignación, se avisa al Coordinador ACR de SIGTASA SSOMA, sin vincularlo como responsable.
  - FA-04 Caso de SIGTASA Calidad. El contrato trae el identificador del responsable del hallazgo y el sistema aplica el paso 5; si es válido, deja el expediente En elaboración sin asignación adicional; la clasificación se conserva como la envía Calidad y el origen funcional es SIGTASA Calidad cualquiera sea la forma de registro (RN-ACR-IO-20).
  - FA-05 Cambio de responsable en SIGTASA Calidad. Con el expediente Pendiente de asignación, En elaboración u Observado, Calidad comunica el identificador del nuevo responsable; el sistema valida que corresponda a un usuario habilitado y, si es válido, lo registra en el historial de asignaciones como recibido del origen y actualiza las fechas según RN-ACR-03, sin reiniciar el plazo ni cambiar la fecha de gatillado. Si estaba Pendiente de asignación, pasa a En elaboración y muestra al nuevo responsable el aviso "ACR asignado para elaborar" (RN-ACR-IO-20 y RN-ACR-30). Si el identificador falta o es inválido, rechaza la actualización con "Responsable no válido: actualización rechazada." y conserva el responsable vigente, si existe. Con el expediente Pendiente de aprobación, En ejecución o Cerrado, rechaza el cambio con un error de contrato y conserva el responsable vigente.
- **Flujos de excepción:**
  - FE-01 Referencia vacía. En el paso 2 el sistema rechaza el contrato con "Indica la referencia de origen." y no crea expediente.
  - FE-05 Falta otro campo obligatorio. En el paso 2 el sistema rechaza el contrato con "Contrato incompleto: falta <campo>.", devuelve el error al origen y no crea expediente.
  - FE-02 Sistema de origen inexistente o inactivo. En el paso 2 el sistema rechaza el contrato sin crear expediente y devuelve al emisor «Sistema de origen no registrado.» o «Sistema de origen inactivo.», según corresponda.
  - FE-06 Longitud excedida. En el paso 2 el sistema rechaza el contrato sin crear expediente ni truncar datos y devuelve al emisor «El campo <campo> supera el máximo de <máximo> caracteres.».
  - FE-07 Derivación incompatible con el contrato vigente. ACR informa al emisor el motivo y no crea ni modifica un expediente. La ausencia de un campo de versión no es por sí sola motivo de rechazo (RNF-ACR-15).
  - FE-08 Unidad operativa inválida. En el paso 2, si el identificador no es un entero válido del contrato o no existe en el maestro, ACR devuelve «Identificador de unidad operativa no válido.» y no crea expediente.
  - FE-03 Observación sin necesidad de análisis. El origen no la deriva; el módulo no ofrece alta manual de observaciones.
  - FE-04 Error del servidor. El sistema responde "Error al procesar su solicitud. Intente nuevamente." y el origen reenvía el mismo contrato sin riesgo de duplicado.
- **Postcondiciones:** existe un expediente por la pareja origen y referencia, con estado En elaboración o Pendiente de asignación, historial registrado y aviso emitido.
- **Entidades involucradas:** Caso recibido, Expediente ACR, Origen, Contexto del origen, Asignación, Evento del historial.

### Dominio BC01 · Expediente ACR – Casos de usuario

#### CU-ACR-02 · Consultar la bandeja de ACR

- **Actor:** Coordinador ACR de origen, Coordinador ACR global, Responsable del ACR, Responsable de acción, Coordinador evaluador.
- **Dominio:** BC01.
- **Pantallas:** P01 Bandeja de ACR.
- **Reglas:** RN-ACR-20, RN-ACR-24, RN-ACR-28, RN-ACR-29, RN-ACR-31, RN-ACR-32, RN-ACR-33, RN-ACR-SA-16, RN-ACR-SA-19.
- **Precondiciones:** el usuario tiene un perfil efectivo.
- **Flujo principal:**
  1. El actor abre "Bandeja de ACR" en el menú Gestión de casos (para el Responsable del ACR el título es "Mis ACR").
  2. El sistema muestra el perfil ("<nombre> · <perfil>"), las tarjetas de resumen pulsables (Pendientes de asignación, Pendientes de aprobación, En ejecución y Cerrados; para los perfiles que no son Coordinador ACR, Mis pendientes en lugar de Pendientes de asignación, según RN-ACR-32) y el formulario de búsqueda.
  3. El sistema aplica el filtro inicial: para el Coordinador ACR global, ninguno y se muestran los cuatro orígenes; para el Coordinador ACR de origen, su origen; para el resto, el estado Mis pendientes.
  4. El sistema ordena los casos visibles por fecha de gatillado, de la más reciente a la más antigua, y, para una misma fecha, por consecutivo numérico ACR de mayor a menor, antes de paginar (RN-ACR-33). Lista el código ACR, fecha de gatillado, fecha de vencimiento y estado del plazo, caso de origen, sistema de origen, enfoque, área responsable y unidad, responsable del ACR, estado, avance, adherencia según RN-ACR-SA-19 (al corte para expedientes abiertos y final para Cerrados) y el botón de acceso.
  5. El actor filtra por Buscar ACR (coincidencia parcial por código ACR, título del expediente o referencia de origen, sin distinguir mayúsculas ni tildes), Sistema de origen, Estado (incluye Mis pendientes), Responsable del ACR, Enfoque, Unidad operativa, Área responsable, Período de gatillado (Desde y Hasta) y Cumplimiento del plazo de presentación, y pulsa Buscar. El sistema aplica los criterios combinados según RN-ACR-33.
  6. El actor pulsa el botón de acceso: Asignar, Revisar propuesta, Elaborar ACR o Ver ACR, según su rol y el estado del caso. Para Revisar propuesta se aplica RN-ACR-24; un coordinador con visibilidad pero sin autorización para revisar accede mediante Ver ACR.
- **Flujos alternativos:**
  - FA-01 Limpiar filtros. El sistema restablece el filtro inicial del perfil.
  - FA-02 Tarjeta de resumen. Al pulsar una tarjeta el sistema filtra por ese estado; la tarjeta Mis pendientes aplica los criterios de RN-ACR-32.
  - FA-03 Cambio de tamaño de página. El actor elige 5 u 8 casos por página.
  - FA-04 Coordinador ACR global. El sistema muestra todos los orígenes, con el aviso "Alcance operativo global por validar".
  - FA-05 Personalizar. El usuario selecciona los filtros visibles y configura las columnas desde Columnas: visibilidad, orden y una columna fija, con Aplicar y Restablecer. Se mantiene el resumen de criterios activos y la configuración durante la sesión (RN-ACR-33).
- **Flujos de excepción:**
  - FE-04 Rango de fechas invertido. El sistema muestra "La fecha Desde debe ser igual o anterior a la fecha Hasta." y conserva los resultados de la última búsqueda válida.
  - FE-01 Sin casos en el ámbito. El sistema muestra "Aún no hay casos".
  - FE-02 Filtro sin resultados. El sistema muestra "No encontramos casos" y el botón Limpiar filtros.
  - FE-03 Expediente no visible. Si el actor intenta abrir un expediente que su perfil no ve, el sistema vuelve a la bandeja.
- **Postcondiciones:** ninguna modificación; el actor ve solo los expedientes de su ámbito.
- **Entidades involucradas:** Expediente ACR, Origen, Acción (para avance y adherencia).

#### CU-ACR-03 · Exportar la bandeja a Excel

- **Actor:** Coordinador ACR de origen, Coordinador ACR global, Responsable del ACR, Responsable de acción, Coordinador evaluador.
- **Dominio:** BC01.
- **Pantallas:** P01 Bandeja de ACR.
- **Reglas:** RN-ACR-SA-24, RN-ACR-SA-27, RN-ACR-28, RN-ACR-33.
- **Precondiciones:** la bandeja tiene al menos un caso que cumple el filtro.
- **Flujo principal:**
  1. El actor pulsa "Exportar a Excel".
  2. El sistema genera un archivo Excel de una única hoja, con una fila por cada expediente visible que cumple todos los filtros vigentes, en el mismo orden de la bandeja (RN-ACR-33), y las 23 columnas fijas de RN-ACR-SA-24, independientemente de la página y la configuración de columnas de la bandeja. Adherencia (%) coincide con la Bandeja. La hoja incluye los recuentos al corte, entre ellos las acciones exigibles completadas sin fecha efectiva de cumplimiento, para reproducir los indicadores de RN-ACR-SA-27.
  3. El navegador descarga el archivo y el sistema informa "Bandeja exportada a Excel".
- **Flujos alternativos:** FA-01 Con filtros activos, el archivo contiene solo los casos filtrados. FA-02 El archivo nunca contiene expedientes que el perfil del actor no ve en su bandeja (RN-ACR-28); el Responsable de acción exporta solo los expedientes con plan aprobado y acciones asignadas a él.
- **Flujos de excepción:** FE-01 Sin casos, el botón Exportar a Excel está deshabilitado.
- **Postcondiciones:** se descarga un archivo; no se modifica ningún dato.
- **Entidades involucradas:** Expediente ACR.

#### CU-ACR-04 · Asignar o reasignar al Responsable del ACR

- **Actor:** Coordinador ACR de origen.
- **Dominio:** BC01.
- **Pantallas:** P03 Detalle del ACR, M01 Asignar o reasignar responsable.
- **Reglas:** RN-ACR-01, RN-ACR-02, RN-ACR-03, RN-ACR-IO-04.
- **Precondiciones:** el expediente es de un origen que el actor coordina y su estado es Pendiente de asignación, En elaboración u Observado.
- **Flujo principal:**
  1. El actor abre el expediente y pulsa "Asignar ACR" (o "Reasignar responsable" si ya tiene responsable).
  2. El sistema muestra el diálogo "Asignar ACR" o "Reasignar responsable" con la lista de responsables válidos. El actor solo aparece como candidato si cumple las condiciones de autoasignación de RN-ACR-02.
  3. El actor elige al responsable y pulsa "Asignar ACR".
  4. El sistema valida que el responsable pertenezca al directorio y sea distinto del actual. En una autoasignación, vuelve a validar en el servidor la autorización del actor para elaborar y que exista otro coordinador autorizado del mismo origen para revisar. Si no se cumplen ambas condiciones, rechaza la operación sin cambiar el responsable y muestra "No puedes asignarte este expediente sin autorización para elaborarlo y otro coordinador habilitado para revisarlo.".
  5. El sistema registra el responsable, la fecha de primera asignación (si no existía) y la fecha de última asignación.
  6. El sistema pasa el expediente a En elaboración (si estaba Pendiente de asignación) o conserva su estado (En elaboración u Observado), registra el historial "ACR asignado" o "Responsable reasignado" con el cambio y avisa al nuevo responsable.
- **Flujos alternativos:** FA-01 Reasignación. El historial muestra "<responsable anterior> → <responsable nuevo>".
- **Flujos de excepción:**
  - FE-01 Responsable no seleccionado. El sistema no deja guardar (campo obligatorio).
  - FE-02 Responsable inválido. El sistema muestra "Selecciona un responsable válido.".
  - FE-03 Mismo responsable. El sistema muestra "Selecciona un responsable diferente.".
  - FE-04 Perfil sin permiso o estado no permitido. El sistema no muestra el botón y rechaza la operación en el servidor.
- **Postcondiciones:** el expediente tiene responsable; la fecha límite no cambia.
- **Entidades involucradas:** Expediente ACR, Asignación, Evento del historial.

#### CU-ACR-05 · Elaborar el análisis del problema

- **Actor:** Responsable del ACR.
- **Dominio:** BC01.
- **Pantallas:** P03 Detalle del ACR, pestaña Formato ACR.
- **Reglas:** RN-ACR-04, RN-ACR-05, RN-ACR-06, RN-ACR-14, RN-ACR-15.
- **Precondiciones:** el actor es el responsable asignado y el expediente está En elaboración u Observado.
- **Flujo principal:**
  1. El actor abre el expediente desde "Mis ACR" con el botón "Elaborar ACR".
  2. El sistema muestra el Formato ACR (FTO-117) con el contexto de integración, la información, el 5W + 1H, el mapa de causas, el listado de causas, los complementos y el plan de acción.
  3. El actor completa Tema, Zona, Fecha de inicio del análisis, Equipo o máquina, Código SAP del equipo y Otra pérdida, y marca Cero defectos, Cero accidentes o Cero averías si corresponde.
  4. El actor agrega los integrantes del análisis buscando por nombre o cargo y pulsando "Agregar".
  5. El actor responde las seis preguntas del 5W + 1H.
  6. El actor pulsa "Generar descripción desde 5W + 1H" para completar la descripción editable con las respuestas disponibles según RN-ACR-06, o la escribe a mano. Si ya existe una descripción, el módulo pregunta "¿Reemplazar la descripción actual por las respuestas del 5W + 1H?" y solo la reemplaza si el actor confirma. El actor registra las acciones inmediatas en su campo.
  7. El actor puede desplegar y completar la sección Datos de avería, que está contraída mientras no tiene información; si el origen es SHO, puede registrar el Efecto.
  8. El actor pulsa "Guardar análisis".
  9. El sistema valida el 5W + 1H, lo guarda aunque todavía no exista un mapa de causas (RN-ACR-05), registra el hecho "Análisis guardado" en el historial con el actor y la fecha e informa "Análisis guardado" (RN-ACR-27).
- **Flujos alternativos:**
  - FA-01 Retirar integrante. El actor retira a un integrante de la lista antes de guardar.
  - FA-02 Cargar ejemplo de análisis (solo prototipo). En los casos de demostración el botón "Cargar ejemplo de análisis" completa el análisis; no forma parte de la funcionalidad de producción.
- **Flujos de excepción:**
  - FE-01 5W + 1H incompleto. El sistema muestra "Completa las preguntas del 5W + 1H." y no guarda.
  - FE-02 Integrante fuera del directorio. El sistema muestra "Selecciona un nombre o cargo del directorio.".
  - FE-03 Perfil que no es el responsable o estado distinto. El formato se muestra de solo lectura.
- **Postcondiciones:** el análisis queda guardado y sigue siendo editable.
- **Entidades involucradas:** Análisis del problema, Integrante del análisis, Expediente ACR, Evento del historial.

#### CU-ACR-06 · Construir el mapa de causas e identificar causas raíz

- **Actor:** Responsable del ACR.
- **Dominio:** BC01.
- **Pantallas:** P03 Detalle del ACR, componente Mapa de causas.
- **Reglas:** RN-ACR-07, RN-ACR-08, RN-ACR-09, RN-ACR-10, RN-ACR-11.
- **Precondiciones:** el actor puede editar el análisis (CU-ACR-05).
- **Flujo principal:**
  1. El actor pulsa "+ Primer porqué" para crear el primer porqué conectado al problema.
  2. El sistema crea una caja de nivel 1 conectada al problema.
  3. El actor escribe el texto del porqué y agrega porqués de nivel siguiente desde cada caja.
  4. El sistema identifica cada nivel con un color (niveles 1 a 5; desde el 6 los colores se repiten) y una etiqueta `nivel.orden`.
  5. Para relacionar un porqué con otro, el actor arrastra el conector derecho de una caja a la caja destino, o pulsa el conector y luego la caja destino.
  6. Si el porqué destino no está en un nivel posterior al de todos sus efectos, el sistema lo reubica según RN-ACR-08. La cascada ajusta, solo cuando sea necesario, los porqués que explican al nodo reubicado y sus explicaciones sucesivas, sin mover sus efectos. Conserva todas las conexiones, recalcula las etiquetas `nivel.orden` e informa "Nivel actualizado; conexiones conservadas."
  7. El sistema identifica los nodos terminales conectados al problema como causas raíz y los lista en la tabla Causas y medidas para cero fallas.
  8. El actor marca, por cada causa, las cinco medidas para cero fallas que aplican.
  9. El actor pulsa "Guardar análisis".
- **Flujos alternativos:**
  - FA-01 Ampliar mapa. El actor pulsa "Ampliar mapa" para ver el mapa a pantalla más grande.
  - FA-02 Un porqué que explica varios efectos. El actor conecta una misma caja a varios efectos; el sistema la mantiene en el nivel posterior al más profundo de ellos.
  - FA-03 Cambio manual de nivel. El actor cambia el nivel en el campo de nivel de la caja; si es igual o mayor que el mínimo de RN-ACR-08, el sistema aplica la reubicación en cascada del paso 6.
  - FA-04 Eliminar o desconectar. Si el actor elimina una caja, el módulo pide "¿Eliminar el porqué y sus conexiones?" y, al confirmar, elimina solo esa caja y sus conexiones. Si quita una conexión, elimina solo el enlace elegido. Los otros porqués se conservan; el módulo marca "Sin conexión al problema" en los que pierden todas sus rutas al problema (RN-ACR-07 y RN-ACR-10).
- **Flujos de excepción:**
  - FE-01 Conexión repetida. El sistema muestra "La conexión ya existe.".
  - FE-02 Conexión que forma un ciclo. El sistema muestra "Esta conexión formaría un ciclo causal. No es posible reubicar los niveles conservando todas esas relaciones.".
  - FE-03 Porqué consigo mismo. El sistema muestra "Selecciona otro porqué.".
  - FE-04 Profundizar o eliminar una causa con acción vinculada. El sistema muestra "Retira o reasigna la acción vinculada antes de profundizar esta causa." o "Retira o reasigna las acciones vinculadas antes de eliminar esta causa.".
  - FE-05 Porqués sin descripción al guardar. El sistema muestra "Completa o elimina los porqués sin descripción antes de guardar.".
  - FE-06 Causas con acciones que dejaron de ser terminales o quedaron desconectadas. El sistema muestra "Hay causas con acciones que ya no son terminales o están desconectadas. Revisa el mapa o las acciones." y no guarda.
  - FE-08 Acción vinculada a una causa ausente. Al guardar, si una acción sigue vinculada a una causa que no está en la tabla resultante, el sistema muestra "Conserva las causas que tienen acciones vinculadas." y no guarda.
  - FE-09 Porqués desconectados. Al guardar, si quedan porqués sin ruta al problema, se conserva el borrador con la marca "Sin conexión al problema" y no se guarda hasta reconectarlos o retirarlos expresamente.
  - FE-07 Cambio manual de nivel menor que el mínimo. El sistema conserva el nivel actual de la caja y muestra "El nivel debe ser posterior a sus efectos relacionados.".
- **Postcondiciones:** el mapa y la lista de causas quedan guardados; las acciones vinculadas conservan su causa.
- **Entidades involucradas:** Nodo de causa, Relación de causa, Causa raíz.

#### CU-ACR-07 · Validar las causas raíz y adjuntar documentación complementaria

- **Actor:** Responsable del ACR.
- **Dominio:** BC01.
- **Pantallas:** P03 Detalle del ACR (tarjeta de causa en el mapa y panel Complementos metodológicos).
- **Archivos adjuntos:** aplica la ficha del Repositorio Digital de la sección 8.4. Las referencias y los enlaces externos conservan su tratamiento.
- **Reglas:** RN-ACR-12, RN-ACR-13, RN-ACR-SA-28, RN-ACR-SA-29.
- **Precondiciones:** el actor puede editar el análisis y existe al menos una causa raíz.
- **Flujo principal:**
  1. En la tarjeta de una causa raíz el actor marca "Validar causa raíz".
  2. El sistema muestra Estado (Por verificar, Verificada o Descartada), Sustento, Referencia de evidencia y Documentos de validación.
  3. El actor elige el estado, escribe el sustento y la referencia, y adjunta los documentos.
  4. El actor marca "Documentación complementaria" en el panel Complementos metodológicos y completa las referencias, los enlaces y los documentos de sustento.
  5. El actor pulsa "Guardar análisis".
  6. El sistema valida y, si hay archivos nuevos, espera la confirmación de todos antes de guardar el análisis. Una vez guardado, las causas Descartadas se conservan, dejan de exigir acciones y el porqué que solo explica causas Descartadas pasa a ser causa raíz (RN-ACR-09).
- **Flujos alternativos:**
  - FA-01 Desactivar la validación. El sistema pide confirmación "¿Desactivar la validación y retirar su sustento registrado?". Si el actor acepta y RN-ACR-10 lo permite, la causa vuelve a Por verificar y se retiran el sustento escrito, la referencia de evidencia y los documentos adjuntos de su validación, sin afectar las evidencias del plan ni la documentación complementaria. Si cancela o se bloquea el cambio, se conservan el estado y todos los datos.
  - FA-02 Retirar archivos. El actor retira los archivos guardados con la casilla "Retirar documentos guardados" o con el botón × de cada archivo.
  - FA-03 Carga pendiente de confirmación. ACR informa "Carga recibida. Guardado pendiente de confirmación." y no confirma el guardado del análisis. Una vez confirmados todos los archivos, continúa el paso 6.
- **Flujos de excepción:**
  - FE-01 Causa Verificada o Descartada sin sustento, referencia ni documento. El sistema muestra "Registra el sustento o evidencia de las causas verificadas o descartadas." y no guarda.
  - FE-02 Descartar una causa con acciones. El sistema muestra "Reasigna las acciones vinculadas antes de descartar una causa." y no cambia el estado.
  - FE-03 Documento de validación o de documentación complementaria que supera el tamaño, tiene un formato no permitido o hace que la suma de adjuntos nuevos de validación y complementarios exceda P-05 en un mismo guardado. El sistema muestra "El archivo «<nombre>» supera el tamaño máximo de <P-04> MB.", "El archivo «<nombre>» tiene un formato no permitido. Formatos permitidos: <P-06>." o "Se pueden cargar hasta <P-05> archivos por vez." y no guarda el análisis hasta que el actor quite el archivo.
  - FE-04 Fallo definitivo de almacenamiento. ACR informa "No se guardó ningún archivo de esta carga. Intenta nuevamente." No guarda el análisis ni asocia los archivos nuevos; conserva los datos ingresados y los registros guardados previamente.
- **Postcondiciones:** la validación y la documentación quedan guardadas; no se evalúa la eficacia.
- **Entidades involucradas:** Causa raíz, Documento complementario, Análisis del problema.

#### CU-ACR-08 · Registrar el plan de acción

- **Actor:** Responsable del ACR.
- **Dominio:** BC01 (registro) y BC02 (acción).
- **Pantallas:** P03 Detalle del ACR (panel Plan de acción), M09 Agregar o editar acción.
- **Reglas:** RN-ACR-16, RN-ACR-SA-22, RN-ACR-SA-26.
- **Precondiciones:** el actor puede editar el análisis y existe al menos una causa no descartada.
- **Flujo principal:**
  1. El actor pulsa "Agregar acción" en el panel Plan de acción.
  2. El sistema muestra el diálogo "Agregar acción al plan".
  3. El actor escribe la acción (hasta 220 caracteres), elige el número de causa, el plazo de acción (Corto, Mediano o Largo), el tipo de acción (Correctiva, Preventiva o Mejoramiento), el responsable y la fecha compromiso. La fecha de inicio es opcional, salvo en SHO donde es obligatoria, y si no se indica se completa con la fecha de la primera carga de evidencia. En SHO elige también el tipo de control.
  4. El actor pulsa "Guardar acción".
  5. El sistema valida la fecha de compromiso según RN-ACR-16: si se informa el inicio, el compromiso debe ser igual o posterior; no se compara con la fecha actual ni con las fechas del expediente. Guarda la acción con estado En proceso y registra el historial "Acción agregada".
- **Flujos alternativos:**
  - FA-01 Editar acción. El actor pulsa "Editar acción", modifica los campos y guarda; el historial registra "Acción actualizada".
  - FA-02 Retirar acción. El actor pulsa "Retirar" y confirma en "Retirar acción". Al completar el retiro, el sistema registra "Acción retirada" en el historial con el actor, la fecha y la descripción de la acción e informa "Acción retirada" (RN-ACR-27). Si se cancela o no se completa el retiro, no se registra ese hecho.
- **Flujos de excepción:**
  - FE-01 Sin causas registradas. El sistema muestra "Primero registra una causa" con la indicación de guardar las causas en el Formato ACR.
  - FE-02 Descripción vacía. El sistema muestra "Completa la descripción de la acción.".
  - FE-03 Inicio posterior al compromiso. El sistema muestra "La fecha de ejecución debe ser igual o posterior a la de inicio.".
  - FE-04 Expediente aprobado. El sistema no muestra los botones de edición; los cambios de fecha van por CU-ACR-17.
- **Postcondiciones:** el plan tiene acciones vinculadas a causas; el progreso de las acciones es Plan por aprobar.
- **Entidades involucradas:** Acción, Causa raíz, Evento del historial.
