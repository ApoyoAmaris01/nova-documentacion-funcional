## 5.3 Criterios de aceptación por caso de uso

### Definición de Done del módulo

El módulo se considera terminado cuando se cumplen todas estas condiciones: [ESTÁNDAR FUNCIONAL NOVA §7, §13]

1. Cada caso de uso de este capítulo funciona en el flujo principal, en cada flujo alternativo y en cada flujo de excepción, con los literales exactos del Anexo D.
2. Cada regla de negocio del capítulo 3 tiene al menos un escenario que la verifica y ese escenario pasa.
3. Cada transición de las tablas de ciclo de vida existe en el sistema y ninguna transición no listada es posible, tampoco llamando directamente al servidor.
4. Los permisos se validan en el servidor para cada operación: ocultar un botón no es un control suficiente.
5. Los cálculos de avance, adherencia, retraso y plazos coinciden con los valores esperados de los escenarios. El corte del día usa la hora de Lima; la adherencia final de un expediente Cerrado no filtra acciones por ese corte.
6. La idempotencia de la recepción de casos se prueba con reenvíos de la misma referencia.
7. Se registra evidencia de las pruebas ejecutadas; no se declara conformidad solo por el diseño.

### Errores y respuestas del sistema

| Tipo de error | Cómo responde el sistema | Dónde se ve |
|---|---|---|
| Validación de un formulario | Mantiene el diálogo abierto, muestra el mensaje en un aviso de error y conserva los datos ingresados | Diálogo |
| Operación no permitida por estado o perfil | No muestra el botón; si la llamada llega al servidor, la rechaza sin cambios | Pantalla |
| Error del servidor | "Error al procesar su solicitud. Intente nuevamente." con los datos conservados | Aviso |
| Contrato de integración inválido | Rechaza el contrato con el motivo y no crea expediente | Respuesta al origen |

### Convención de los escenarios

Cada escenario tiene un identificador `CA-ACR-<caso de uso>-<n.º>`, la regla que verifica, y los pasos Dado, Cuando y Entonces. Los mensajes entre comillas son literales exactos.

### CU-ACR-01 · Recibir un caso derivado

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-01-01 | RN-ACR-IO-03, RN-ACR-03 | Un origen activo y un contrato válido con identificador de responsable habilitado | El origen envía el caso | Se vincula el identificador de Seguridad NOVA al expediente En elaboración, se guarda la fecha de Lima del registro como primera y última asignación y se registra "Responsable recibido del hallazgo" |
| CA-ACR-01-02 | RN-ACR-IO-03, RN-ACR-03 | Un contrato válido sin responsable | El origen envía el caso | Se crea el expediente Pendiente de asignación, ambas fechas de asignación quedan vacías y se avisa al Coordinador ACR |
| CA-ACR-01-03 | RN-ACR-IO-01 | Un expediente ya vinculado a la pareja origen y referencia | El origen reenvía el mismo contrato | No se crea otro expediente, se conserva la fecha de gatillado y el sistema informa "Hallazgo ya vinculado: se conserva el expediente y su fecha de gatillado" |
| CA-ACR-01-04 | RN-ACR-IO-02 | Un contrato sin referencia de origen | El origen envía el caso | Se rechaza con "Indica la referencia de origen." y no se crea expediente |
| CA-ACR-01-13 | RN-ACR-IO-02 | Un contrato sin área responsable | El origen envía el caso | Se rechaza con "Contrato incompleto: falta area_responsable." y no se crea expediente |
| CA-ACR-01-14 | RN-ACR-IO-02 | Un contrato sin forma de registro y con los ocho campos obligatorios | El origen envía el caso | Se crea el expediente con la forma de registro vacía |
| CA-ACR-01-05 | RN-ACR-IO-02 | Un contrato con referencia de 61 caracteres | El origen envía el caso | Se responde «El campo referencia_origen supera el máximo de 60 caracteres.» y no se crea expediente ni se trunca la referencia |
| CA-ACR-01-06 | RN-ACR-IO-04 | Un contrato de SHO con el identificador válido del responsable resuelto por área | El origen envía el caso | El expediente nace En elaboración con ese responsable y se registra "Responsable predeterminado por área" |
| CA-ACR-01-15 | RN-ACR-IO-04 | Un contrato de SHO sin responsable | El origen envía el caso | El expediente nace Pendiente de asignación y el Coordinador ACR de SHO asigna; el módulo no consulta una tabla de áreas |
| CA-ACR-01-07 | RN-ACR-IO-03, RN-ACR-IO-12 | Un contrato válido sin responsable, enviado por SIGTASA Auditorías con SIGTASA SSOMA como sistema de origen | Auditorías envía el caso | El expediente tiene origen SIGTASA SSOMA y nace Pendiente de asignación, sin responsable ni fechas de asignación. Se avisa al Coordinador ACR de SIGTASA SSOMA, sin vincularlo como responsable |
| CA-ACR-01-08 | RN-ACR-IO-13 | Un hallazgo de SIGTASA Auditorías de clasificación Crítica | Auditorías envía el caso | El módulo lo acepta; lo mismo para Menor, Mayor y Seria |
| CA-ACR-01-09 | RN-ACR-IO-06 | Una observación que el origen no considera que requiera análisis | Un usuario intenta registrarla en el módulo | El módulo no ofrece alta manual de observaciones |
| CA-ACR-01-10 | RN-ACR-IO-05 | Un contrato con contexto de SHO (agente, GES, riesgo, fechas) | El origen envía el caso a otro sistema distinto de SHO | Los datos de SHO no son campos obligatorios para los demás orígenes |
| CA-ACR-01-11 | RN-ACR-IO-07 | Un caso de SHO gatillado el 03/12/2026 | Se crea el expediente | La fecha límite es el 10/12/2026 |
| CA-ACR-01-12 | RN-ACR-IO-17 | Un caso recibido a las 23:30 hora de Lima | Se crea el expediente | La fecha de gatillado es la fecha de Lima y el instante se guarda en UTC |
| CA-ACR-01-18 | RN-ACR-IO-18 | El último expediente creado en 2026 es `ACR-2026-014` | Se recibe un caso de cualquier origen en 2026 | El expediente nuevo es `ACR-2026-015` |
| CA-ACR-01-19 | RN-ACR-IO-18 | El primer caso recibido el 01/01/2027 hora de Lima | Se crea el expediente | El código es `ACR-2027-001` |
| CA-ACR-01-20 | RN-ACR-IO-18 | El último expediente del año es `ACR-2026-999` | Se recibe otro caso | El código es `ACR-2026-1000` y el caso no se rechaza |
| CA-ACR-01-21 | RN-ACR-IO-07 | Un caso de SIGTASA SSOMA gatillado el lunes 09/03/2026 | Se crea el expediente | La fecha límite es el lunes 16/03/2026, cinco días hábiles después, aunque el caso llegue por SIGTASA Auditorías |
| CA-ACR-01-22 | RN-ACR-IO-07 | Un caso de SIGTASA Auditorías gatillado el 03/12/2026 | Se crea el expediente | La fecha límite es el 18/12/2026, quince días calendario después |
| CA-ACR-01-23 | RN-ACR-IO-12 | Un expediente de SIGTASA SSOMA que llegó por SIGTASA Auditorías | Un Coordinador ACR de SIGTASA Auditorías abre la bandeja | No ve ese expediente y no puede asignarlo ni aprobarlo |
| CA-ACR-01-24 | RN-ACR-IO-19, RN-ACR-IO-13 | Un contrato válido de SIGTASA Calidad o SIGTASA Auditorías con una clasificación informada distinta de Menor, Mayor, Crítica o Seria | El origen deriva el caso por primera vez | Se crea el expediente y se conserva la clasificación recibida, sin homologarla ni reevaluar la derivación |
| CA-ACR-01-25 | RN-ACR-IO-19 | Un expediente cuya clasificación de origen no es Avería | Abre el Formato ACR | La sección Datos de avería está disponible igual que en cualquier otro expediente |
| CA-ACR-01-26 | RN-ACR-IO-07 | Un hallazgo de Calidad registrado el 16/12/2026 a las 16:59 hora de Lima | Se crea el expediente | La fecha de gatillado es el 16/12/2026 y la fecha límite es el 31/12/2026 |
| CA-ACR-01-27 | RN-ACR-IO-07 | Un hallazgo de Calidad registrado el 16/12/2026 a las 17:00 hora de Lima | Se crea el expediente | La fecha de gatillado es el 16/12/2026 |
| CA-ACR-01-28 | RN-ACR-IO-07 | Un hallazgo de Calidad registrado el 16/12/2026 a las 17:01 hora de Lima | Se crea el expediente | La fecha de gatillado es el 17/12/2026 y la fecha límite es el 01/01/2027 |
| CA-ACR-01-29 | RN-ACR-IO-20, RN-ACR-IO-03 | Un contrato de Calidad con el identificador válido del responsable del hallazgo | El origen envía el caso | El expediente nace En elaboración sin asignación adicional |
| CA-ACR-01-43 | RN-ACR-IO-20, RN-ACR-03, RN-ACR-30 | Un expediente de Calidad Pendiente de asignación | Calidad comunica un responsable válido | Pasa a En elaboración, registra ambas fechas de asignación con la fecha de Lima del registro, avisa al nuevo responsable con "ACR asignado para elaborar" y conserva el gatillado y el plazo |
| CA-ACR-01-30 | RN-ACR-IO-20, RN-ACR-IO-07, RN-ACR-03 | Un expediente de Calidad En elaboración con responsable vigente | Calidad comunica un nuevo responsable válido | Se registra el cambio en el historial como recibido del origen; se conserva la primera fecha de asignación y se actualiza la última con la fecha de Lima del registro, sin cambiar el gatillado ni la fecha límite |
| CA-ACR-01-31 | RN-ACR-IO-20 | Un expediente de Calidad En ejecución | Calidad comunica un nuevo responsable | Se rechaza con un error de contrato y se conserva el responsable vigente |
| CA-ACR-01-32 | RN-ACR-IO-20, RN-ACR-IO-19 | Hallazgos de Calidad de clasificación No Conformidad Menor, Mayor, Crítica y Seria | El origen envía cada caso | Se crea un expediente por cada uno y se conserva la clasificación recibida |
| CA-ACR-01-33 | RN-ACR-IO-20 | Un nuevo hallazgo de Calidad con referencia del antecedente de un expediente Cerrado | El origen envía el caso | Se crea un expediente nuevo con la referencia del antecedente y el expediente Cerrado no se reabre |
| CA-ACR-01-34 | RN-ACR-IO-20 | Un hallazgo de Calidad de carga masiva | El origen envía el caso | El origen funcional del expediente es SIGTASA Calidad |
| CA-ACR-01-35 | RN-ACR-IO-03 | Contrato válido con identificador de responsable inexistente | El origen envía el caso | Se crea el expediente Pendiente de asignación con responsable nulo, se avisa al Coordinador ACR del origen y se responde al origen el motivo de la asignación pendiente |
| CA-ACR-01-36 | RN-ACR-IO-03, RN-ACR-IO-04, RN-ACR-IO-20 | Contrato válido de cualquiera de los orígenes con identificador de usuario deshabilitado | El origen envía el caso | Se crea el expediente Pendiente de asignación, se avisa al Coordinador ACR del origen y se responde al origen el motivo, sin vincular al usuario |
| CA-ACR-01-37 | RN-ACR-IO-20 | Expediente de Calidad En elaboración con responsable vigente y nuevo identificador inexistente o deshabilitado | Calidad solicita el cambio | Se rechaza la actualización, se devuelve el motivo al origen y se conserva el responsable vigente y el plazo |
| CA-ACR-01-38 | RN-ACR-IO-20 | Expediente de Calidad con estado que permite reasignar y actualización sin identificador | Calidad solicita el cambio | Se rechaza la actualización y se conserva la asignación vigente, si existe |
| CA-ACR-01-39 | RN-ACR-IO-22 | Un expediente de SHO o SIGTASA Calidad | El origen deriva el caso | El enfoque es Seguridad y Salud o Calidad, respectivamente |
| CA-ACR-01-40 | RN-ACR-IO-22 | Un evento SSOMA bajo ISO 14001 o ISO 45001 | Se crea el ACR | El enfoque es Medio Ambiente o Seguridad y Salud, respectivamente |
| CA-ACR-01-41 | RN-ACR-IO-22 | Un hallazgo de Auditorías con enfoque informado válido o una norma ISO 9001, 14001 o 45001 sin enfoque explícito | Se crea el ACR | Se conserva el enfoque informado o se determina por la norma |
| CA-ACR-01-42 | RN-ACR-IO-22 | Un contrato válido de Auditorías sin enfoque determinable | El origen envía el caso | Se crea el expediente con enfoque nulo; se muestra Sin enfoque informado |
| CA-ACR-01-44 | RN-ACR-IO-02 | Dos contratos completos: uno informa un origen no registrado y el otro, un origen registrado pero inactivo | El emisor envía cada caso | No se crea expediente; se devuelve «Sistema de origen no registrado.» en el primero y «Sistema de origen inactivo.» en el segundo |
| CA-ACR-01-45 | RN-ACR-IO-02 | Contratos válidos de un origen activo con referencias nuevas y los campos de texto, incluida la forma de registro, en sus máximos del Anexo A.2, o con uno de ellos un carácter por encima | El origen deriva cada caso | Se acepta el caso con los campos en sus máximos. Por cada caso excedido se devuelve «El campo <campo> supera el máximo de <máximo> caracteres.» con el campo y límite aplicables, sin truncar ni crear expediente |
| CA-ACR-01-46 | RNF-ACR-15 | Una derivación de un origen activo conforme al contrato vigente y otra con una estructura de datos que este contrato no admite | El origen envía cada derivación sin campo de versión | ACR procesa la conforme sin exigir el campo y rechaza la incompatible indicando el motivo, sin crear ni modificar un expediente para ese envío |
| CA-ACR-01-47 | RN-ACR-IO-02 | Una derivación sin `unidad_operativa_id` y otras con un nombre en vez del identificador o con un identificador inexistente | El origen deriva cada caso | ACR no crea expedientes; informa «Contrato incompleto: falta unidad_operativa_id.» para el campo ausente y «Identificador de unidad operativa no válido.» para los demás casos |
| CA-ACR-01-48 | RN-ACR-IO-02, RN-ACR-SA-24 | Una derivación válida con identificador de unidad operativa existente | ACR registra el expediente y después cambia el nombre en el maestro | El expediente conserva su identificador y nombre registrado; la bandeja y Excel muestran ese nombre |
| CA-ACR-01-16 | RN-ACR-IO-18, RN-ACR-IO-01 | Un expediente ya vinculado a la pareja origen y referencia | El origen reenvía el mismo contrato | No se asigna un número nuevo y el siguiente caso toma el número que correspondía |
| CA-ACR-01-17 | RN-ACR-IO-18 | Dos casos de orígenes distintos que llegan a la vez | Se crean los expedientes | Cada uno recibe un código distinto y consecutivo |

### CU-ACR-02 · Consultar la bandeja de ACR

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-02-01 | RN-ACR-28 | Un Coordinador ACR de SIGTASA Calidad | Abre la bandeja | Ve solo los expedientes de SIGTASA Calidad |
| CA-ACR-02-02 | RN-ACR-28 | El Coordinador ACR global | Abre la bandeja o pulsa «Limpiar filtros» | Ve los expedientes de los cuatro orígenes y no puede asignar ni aprobar |
| CA-ACR-02-03 | RN-ACR-28 | Un Responsable del ACR con dos expedientes asignados | Abre "Mis ACR" | Ve solo esos dos expedientes |
| CA-ACR-02-04 | RN-ACR-28 | Un Responsable de acción con una acción en un expediente En ejecución | Abre la bandeja | Ve ese expediente y no los de planes sin aprobar |
| CA-ACR-02-05 | RN-ACR-28 | Un Coordinador evaluador Local | Abre la bandeja | Ve los expedientes con plan aprobado de los orígenes que tienen nivel Local |
| CA-ACR-02-06 | RN-ACR-29 | El selector de perfil | El usuario cambia de perfil | La bandeja se recalcula con el perfil nuevo; el perfil de prueba no equivale a un permiso aprobado |
| CA-ACR-02-07 | RN-ACR-20 | Un expediente con fecha límite futura y sin envío | Se consulta la bandeja | El estado del plazo es Dentro del plazo |
| CA-ACR-02-08 | RN-ACR-20 | Un expediente con fecha límite hoy y sin envío | Se consulta la bandeja | El estado del plazo es Vence hoy |
| CA-ACR-02-09 | RN-ACR-20 | Un expediente con fecha límite pasada y sin envío | Se consulta la bandeja | El estado del plazo es Vencido y se muestra la marca Vencido |
| CA-ACR-02-10 | RN-ACR-20 | Un primer envío el día de la fecha límite | Se consulta la bandeja | El estado del plazo es Presentado en plazo |
| CA-ACR-02-11 | RN-ACR-20 | Un primer envío un día después de la fecha límite | Se consulta la bandeja | El estado del plazo es Presentado fuera de plazo |
| CA-ACR-02-12 | RN-ACR-20 | Un expediente Vencido porque no tiene primer envío y su fecha límite pasó | El Responsable del ACR envía la propuesta | El estado del plazo pasa de Vencido a Presentado fuera de plazo |
| CA-ACR-02-13 | RN-ACR-SA-16 | Un plan con una de dos acciones completadas | Se consulta la bandeja | El avance es 50 % y el expediente sigue En ejecución |
| CA-ACR-02-14 | RN-ACR-SA-19 | Un expediente abierto con plan aprobado sin acciones con fecha compromiso anterior al corte | Se consulta la bandeja | La adherencia muestra "No aplica" |
| CA-ACR-02-15 | RN-ACR-28 | Un perfil sin expedientes en su ámbito | Abre la bandeja | Se muestra "Aún no hay casos" |
| CA-ACR-02-16 | RN-ACR-28 | Un filtro sin resultados | Pulsa Buscar | Se muestra "No encontramos casos" y el botón Limpiar filtros |
| CA-ACR-02-17 | RN-ACR-31 | Un usuario con los perfiles Coordinador ACR de Calidad y Coordinador evaluador Local | Abre la bandeja y Mis pendientes | Ve los expedientes de Calidad y las evidencias del nivel Local, como la unión de sus perfiles |
| CA-ACR-02-18 | RN-ACR-32 | Un Coordinador ACR con un expediente Pendiente de asignación y otro En ejecución sin avisos | Filtra por Mis pendientes | Ve solo el expediente Pendiente de asignación |
| CA-ACR-02-19 | RN-ACR-32 | Un Coordinador ACR con un expediente En ejecución con una reprogramación pendiente de evaluar | Filtra por Mis pendientes | Ve ese expediente |
| CA-ACR-02-20 | RN-ACR-32, RN-ACR-20 | Un Coordinador ACR con un expediente sin primer envío y con fecha límite pasada | Filtra por Mis pendientes | Ve ese expediente |
| CA-ACR-02-21 | RN-ACR-32 | Un Responsable del ACR con un expediente En elaboración y otro Pendiente de aprobación que él envió | Filtra por Mis pendientes | Ve solo el expediente En elaboración |
| CA-ACR-02-22 | RN-ACR-32 | Un Responsable de acción cuya única acción en un expediente En ejecución está Completada | Filtra por Mis pendientes | No ve ese expediente |
| CA-ACR-02-23 | RN-ACR-32 | Un Coordinador evaluador Local con una evidencia Pendiente de revisión en nivel Local de una acción que no es suya | Filtra por Mis pendientes | Ve ese expediente |
| CA-ACR-02-24 | RN-ACR-32 | El Coordinador ACR global | Abre la bandeja y filtra por Mis pendientes | Ve la tarjeta Pendientes de asignación y la lista de Mis pendientes vacía |
| CA-ACR-02-25 | RN-ACR-32 | Un Responsable de acción | Abre la bandeja | La primera tarjeta es Mis pendientes y al pulsarla se filtra por ese criterio |
| CA-ACR-02-26 | RN-ACR-32 | Un Coordinador ACR de SIGTASA Calidad | Abre la bandeja | La primera tarjeta es Pendientes de asignación y la lista Estado incluye Mis pendientes |
| CA-ACR-02-27 | RN-ACR-33 | Casos de SHO, SSOMA y Auditorías de Seguridad y Salud | El usuario autorizado filtra por ese enfoque | Se muestran los expedientes visibles de todos los orígenes que cumplen el enfoque |
| CA-ACR-02-28 | RN-ACR-33 | Filtros de enfoque, unidad, área, estado de plazo y rango de gatillado | El usuario busca | Solo aparecen casos que cumplen todos los criterios dentro de su autorización; se incluyen ambas fechas límite del rango |
| CA-ACR-02-29 | RN-ACR-33 | Una búsqueda de fecha Desde posterior a Hasta | El usuario busca | Se muestra el error y se mantienen los resultados de la última búsqueda válida |
| CA-ACR-02-30 | RN-ACR-33 | Un filtro de enfoque activo | El usuario oculta el filtro | El resultado sigue filtrado y el criterio puede retirarse desde el resumen |
| CA-ACR-02-31 | RN-ACR-33 | Una bandeja configurada | El usuario oculta, reordena y fija una columna | Se aplica la presentación elegida durante la sesión, sin alterar datos ni permisos; Restablecer recupera la presentación inicial |
| CA-ACR-02-32 | RN-ACR-33 | Una búsqueda sin fechas Desde ni Hasta | El usuario busca | Se incluye todo el histórico accesible que cumple los otros filtros; con un único extremo se limita solo ese lado |
| CA-ACR-02-33 | RN-ACR-33 | Tres expedientes visibles: uno con fecha de gatillado más reciente y dos en la misma fecha anterior con consecutivos 999 y 1000 | Se lista la bandeja | Primero se muestra el de fecha más reciente; entre los de la misma fecha, el consecutivo 1000 precede al 999 |
| CA-ACR-02-34 | RN-ACR-33 | Un expediente visible con código ACR-2026-125, título «Revisión de equipos», referencia HAL-2026-049 y sistema de origen SIGTASA Auditorías | El usuario busca por separado «2026-125», «revision», «HAL-2026» y «SIGTASA Auditorías» en Buscar ACR | El expediente aparece con los tres primeros textos; el nombre del sistema no produce coincidencia por sí solo |

### CU-ACR-03 · Exportar la bandeja a Excel

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-03-01 | RN-ACR-SA-24 | Una bandeja con tres casos | Se pulsa "Exportar a Excel" | Se descarga un archivo con tres filas y las 23 columnas definidas en una sola hoja, y se informa "Bandeja exportada a Excel" |
| CA-ACR-03-02 | RN-ACR-SA-24 | Un filtro por estado Cerrado | Se exporta | El archivo contiene solo los casos Cerrados |
| CA-ACR-03-03 | RN-ACR-SA-24 | Una bandeja sin casos | El actor mira el botón | El botón "Exportar a Excel" está deshabilitado |
| CA-ACR-03-04 | RN-ACR-SA-24 | Un expediente Cerrado el 20/12 | Se exporta | La fila trae la Fecha de cierre 20/12 y el Cumplimiento del plazo de presentación |
| CA-ACR-03-05 | RN-ACR-SA-27 | Cuatro expedientes de un origen: dos Presentado en plazo, uno Presentado fuera de plazo y uno Vencido | Se calcula el indicador por origen | Presentados en plazo es 50 % |
| CA-ACR-03-06 | RN-ACR-SA-27 | Dos expedientes Cerrados con 6 y 10 días entre el gatillado y el cierre | Se calcula el tiempo hasta el cierre | El valor es 8 días y no hay una meta asociada |
| CA-ACR-03-07 | RN-ACR-SA-27 | Planes aprobados con 10 acciones, 4 Completadas | Se calcula el porcentaje de acciones con evidencia aprobada | El valor es 40 % y coincide con el avance consolidado |
| CA-ACR-03-08 | RN-ACR-SA-24, RN-ACR-28 | Un Responsable de acción con acciones en un expediente En ejecución, y otros expedientes del origen donde no tiene acciones | Pulsa "Exportar a Excel" | El archivo contiene solo el expediente donde tiene acciones, con las 23 columnas |
| CA-ACR-03-09 | RN-ACR-SA-24, RN-ACR-33 | La bandeja tiene filtros activos, resultados en varias páginas y columnas ocultas | Se exporta desde una página distinta de la primera | Se incluyen todos los expedientes filtrados, en el mismo orden de la bandeja, con una fila por expediente y las 23 columnas en una sola hoja, incluso las columnas ocultas en pantalla |
| CA-ACR-03-10 | RN-ACR-SA-24, RN-ACR-SA-27 | Dos planes aprobados con 2 y 8 acciones, respectivamente, 1 y 3 completadas | Se calculan indicadores a partir del Excel | El avance consolidado es 40 % (4 de 10), equivalente al cálculo de la vista |
| CA-ACR-03-11 | RN-ACR-SA-24, RN-ACR-SA-27 | Un expediente con plan no aprobado y otro abierto con plan aprobado sin acciones exigibles al corte | Se exporta | Los recuentos del plan no aprobado son cero y sus porcentajes No aplica; la adherencia del expediente abierto sin exigibles es No aplica |
| CA-ACR-03-12 | RN-ACR-SA-24, RN-ACR-SA-27 | Dos expedientes cerrados, cada uno con dos acciones completadas, una exigible y otra futura. En el primero falta la fecha efectiva de la exigible; en el segundo falta la de la futura y la exigible se cumplió fuera de plazo | Se exporta cada expediente por separado y se reproduce la adherencia consolidada | El recuento nuevo vale 1 para el primero y 0 para el segundo. El consolidado es No aplica en el primero y 0 % en el segundo. La adherencia final de la fila es No aplica en ambos |

### CU-ACR-04 · Asignar o reasignar al Responsable del ACR

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-04-01 | RN-ACR-02 | Un expediente Pendiente de asignación y un Coordinador ACR de su origen | Asigna a un responsable válido | El expediente pasa a En elaboración y se registra "ACR asignado" |
| CA-ACR-04-02 | RN-ACR-02 | Un expediente En elaboración | El coordinador reasigna a otro responsable | Se registra "Responsable reasignado" con "<anterior> → <nuevo>" |
| CA-ACR-04-03 | RN-ACR-02 | Un expediente En elaboración con responsable | El coordinador elige al mismo responsable | Se muestra "Selecciona un responsable diferente." |
| CA-ACR-04-04 | RN-ACR-02 | Un valor de responsable que no está en el directorio | El coordinador intenta asignar | Se muestra "Selecciona un responsable válido." |
| CA-ACR-04-05 | RN-ACR-02 | Un expediente En ejecución | El coordinador intenta reasignar | La operación no está permitida y el botón no se muestra |
| CA-ACR-04-06 | RN-ACR-03 | Un expediente asignado el 03/12 y reasignado el 05/12 | Se consulta el detalle | La primera asignación es 03/12, la última es 05/12 y la fecha límite no cambia |
| CA-ACR-04-07 | RN-ACR-01 | Un expediente Cerrado | Se intenta asignar | No existe transición desde Cerrado y se rechaza |
| CA-ACR-04-08 | RN-ACR-02, RN-ACR-24 | Un expediente Pendiente de asignación, un coordinador con autorización para elaborarlo y otro coordinador del mismo origen autorizado para revisar | El primero se autoasigna y envía la propuesta | Se registra la asignación y solo el otro coordinador queda habilitado para revisar |
| CA-ACR-04-09 | RN-ACR-02 | Un coordinador no autorizado para elaborar o sin otro coordinador autorizado del mismo origen para revisar | Intenta confirmar la autoasignación | El servidor rechaza la operación sin cambiar el responsable y muestra "No puedes asignarte este expediente sin autorización para elaborarlo y otro coordinador habilitado para revisarlo." |

### CU-ACR-05 · Elaborar el análisis del problema

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-05-01 | RN-ACR-04 | Un expediente En elaboración y el responsable asignado | Abre el Formato ACR | Puede editar todos los campos |
| CA-ACR-05-02 | RN-ACR-04 | Un expediente Pendiente de aprobación | El responsable abre el Formato ACR | El formato es de solo lectura |
| CA-ACR-05-03 | RN-ACR-04 | Un usuario que no es el responsable asignado | Abre el expediente | El formato es de solo lectura |
| CA-ACR-05-04 | RN-ACR-05, RN-ACR-27 | Un 5W + 1H con la pregunta ¿Quién? vacía | Pulsa "Guardar análisis" | Se muestra "Completa las preguntas del 5W + 1H.", no se guarda ni se registra el hecho "Análisis guardado" |
| CA-ACR-05-05 | RN-ACR-05, RN-ACR-27 | Un 5W + 1H completo y ningún mapa de causas registrado ni editado | Pulsa "Guardar análisis" | Se guarda, se informa "Análisis guardado" y se registra el hecho con el actor y la fecha |
| CA-ACR-05-06 | RN-ACR-06 | Una descripción vacía y el 5W + 1H con las respuestas Falla, Planta, Lunes, Intermitente, Diaria y Operador de prueba en ese orden | Pulsa "Generar descripción desde 5W + 1H" | Se muestra «¿Qué? Falla · ¿Dónde? Planta · ¿Cuándo? Lunes · ¿Cómo? Intermitente · ¿Cuál? Diaria · ¿Quién? Operador de prueba» en el campo editable, sin guardar |
| CA-ACR-05-07 | RN-ACR-14 | Un directorio con una persona de cargo Jefe de almacén | Busca por el cargo y pulsa "Agregar" | La persona se agrega a los integrantes |
| CA-ACR-05-08 | RN-ACR-14 | Un texto que no coincide con el directorio | Pulsa "Agregar" | Se muestra "Selecciona un nombre o cargo del directorio." |
| CA-ACR-05-09 | RN-ACR-15 | Un expediente de cualquier origen sin datos de avería | Abre el Formato ACR | La sección Datos de avería se muestra contraída y es opcional |
| CA-ACR-05-10 | RN-ACR-15 | Un expediente con datos de avería ya registrados | Abre el Formato ACR | La sección Datos de avería se muestra expandida |
| CA-ACR-05-11 | RN-ACR-15 | Un expediente de SHO | Abre el Formato ACR | Se muestra el campo Efecto opcional; en los demás orígenes no se muestra |
| CA-ACR-05-12 | RN-ACR-15 | Un expediente En elaboración, Observado y otro Pendiente de aprobación | El Responsable del ACR abre la sección Datos de avería | La puede completar en los dos primeros estados y en el tercero se muestra sin edición |
| CA-ACR-05-13 | RN-ACR-15 | Un expediente de SIGTASA SSOMA | Abre el Formato ACR | No existe un Anexo de incidentes y accidentes en ninguna pantalla del módulo |
| CA-ACR-05-14 | RN-ACR-06 | Una descripción existente y solo las respuestas de ¿Qué? y ¿Cuándo? completas | Pulsa "Generar descripción desde 5W + 1H" y primero cancela; después vuelve a pulsar y confirma | Al cancelar conserva el texto; al confirmar lo reemplaza por los dos segmentos, en orden y separados por « · » |
| CA-ACR-05-15 | RN-ACR-06 | Las seis respuestas están vacías | Pulsa "Generar descripción desde 5W + 1H" | Se muestra «Completa las preguntas del 5W + 1H.» y la descripción no cambia |

### CU-ACR-06 · Construir el mapa de causas

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-06-01 | RN-ACR-07 | Un mapa vacío | El actor pulsa "+ Primer porqué" | Se crea una caja de nivel 1 conectada al problema |
| CA-ACR-06-02 | RN-ACR-07 | Una conexión que ya existe | El actor la repite | Se muestra "La conexión ya existe." |
| CA-ACR-06-03 | RN-ACR-07 | Dos porqués donde A explica a B | El actor conecta B con A | Se muestra "Esta conexión formaría un ciclo causal. No es posible reubicar los niveles conservando todas esas relaciones." |
| CA-ACR-06-04 | RN-ACR-07 | Un porqué | El actor intenta conectarlo consigo mismo | Se muestra "Selecciona otro porqué." |
| CA-ACR-06-05 | RN-ACR-07 | Un porqué sin descripción | El actor guarda el análisis | Se muestra "Completa o elimina los porqués sin descripción antes de guardar." |
| CA-ACR-06-06 | RN-ACR-08 | Un efecto 3.1, un porqué 2.2 y otro porqué de nivel 3 que explica al 2.2, sin otros porqués en los niveles 4 y 5 | El actor conecta el 2.2 como explicación del 3.1 | El 2.2 pasa al nivel 4 con etiqueta 4.1 y el porqué que lo explica pasa al nivel 5. El efecto 3.1 no se mueve, se conservan las conexiones y se informa "Nivel actualizado; conexiones conservadas." |
| CA-ACR-06-07 | RN-ACR-08 | Una caja destino de nivel igual al del origen | El actor las conecta | La caja destino se reubica en el nivel siguiente al del origen |
| CA-ACR-06-08 | RN-ACR-09 | Un mapa con tres hojas conectadas al problema | El actor guarda | Se listan tres causas raíz en la tabla de causas |
| CA-ACR-06-09 | RN-ACR-09 | Una causa con validación Verificada | El actor cambia el texto de su caja | La validación vuelve a Por verificar |
| CA-ACR-06-10 | RN-ACR-10 | Una causa con una acción vinculada | El actor intenta profundizarla | Se muestra "Retira o reasigna la acción vinculada antes de profundizar esta causa." |
| CA-ACR-06-11 | RN-ACR-10 | Una causa con una acción vinculada | El actor intenta eliminar su caja | Se muestra "Retira o reasigna las acciones vinculadas antes de eliminar esta causa." |
| CA-ACR-06-12 | RN-ACR-11 | Una causa en la tabla de causas | El actor marca Entrenamiento y Operación correcta | Se guardan esas dos marcas y las otras tres quedan sin marcar |
| CA-ACR-06-13 | RN-ACR-08 | Un porqué de nivel 2 explica a un efecto de nivel 1; lo explican dos porqués, uno de nivel 3 y otro de nivel 6 | El actor cambia a 4 el nivel del porqué de nivel 2 | El porqué pasa al nivel 4, su explicación de nivel 3 pasa al nivel 5, la de nivel 6 y el efecto de nivel 1 no se mueven. Se conservan las conexiones y se informa "Nivel actualizado; conexiones conservadas." |
| CA-ACR-06-14 | RN-ACR-08 | Un porqué de nivel 4 que explica a un efecto de nivel 3 | El actor cambia su nivel a 3 | Conserva el nivel 4 y se muestra "El nivel debe ser posterior a sus efectos relacionados." |
| CA-ACR-06-15 | RN-ACR-08 | Un porqué que no está conectado al problema | El actor cambia su nivel a 1 | Conserva su nivel y se muestra "El nivel debe ser posterior a sus efectos relacionados." |
| CA-ACR-06-16 | RN-ACR-08 | Dos porqués en el nivel 4, creados en ese orden, y un tercero que se reubica al nivel 4 | El actor conecta el tercero | Su etiqueta es 4.3 y los porqués que quedan en el nivel de origen se renumeran por orden de creación |
| CA-ACR-06-17 | RN-ACR-07 | Un porqué sin acciones en la única ruta desde el problema hacia otros dos porqués conectados entre sí | El actor confirma eliminar el primer porqué e intenta guardar | Se retiran solo el porqué elegido y sus conexiones; los otros dos conservan su vínculo, se marcan "Sin conexión al problema" y el borrador no se guarda |
| CA-ACR-06-18 | RN-ACR-07 | Un porqué con dos rutas al problema | El actor quita un enlace de una de las rutas | Solo se retira el enlace elegido; el porqué sigue conectado por la otra ruta |
| CA-ACR-06-19 | RN-ACR-10 | Una acción vinculada a una causa ausente de la tabla resultante | El actor intenta guardar el análisis | Se muestra "Conserva las causas que tienen acciones vinculadas." y no se guarda |
| CA-ACR-06-20 | RN-ACR-09 | Un nodo con una causa raíz vinculada y causas de registro previo sin nodo | Se intenta persistir otra causa raíz para el mismo nodo | Se rechaza el segundo vínculo y se conservan las causas de registro previo sin nodo |

### CU-ACR-07 · Validar causas y documentar

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-07-01 | RN-ACR-12 | Una causa raíz sin validación | El actor marca "Validar causa raíz" y elige Verificada con sustento | La causa queda Verificada |
| CA-ACR-07-02 | RN-ACR-12 | Una causa en estado Verificada sin sustento, referencia ni documento | El actor guarda | Se muestra "Registra el sustento o evidencia de las causas verificadas o descartadas." |
| CA-ACR-07-03 | RN-ACR-12 | Una causa Verificada con sustento escrito, referencia de evidencia y un adjunto de validación; el expediente también tiene evidencias del plan y documentación complementaria | El actor intenta desactivar la validación y primero cancela; después vuelve a solicitarlo y confirma | Se pregunta "¿Desactivar la validación y retirar su sustento registrado?". Al cancelar se conserva todo; al confirmar, la causa vuelve a Por verificar y se retiran el sustento escrito, la referencia y el adjunto de validación. Las evidencias del plan y la documentación complementaria se conservan |
| CA-ACR-07-04 | RN-ACR-12 | Una causa Descartada sin acciones | El actor envía la propuesta | La causa no exige acciones |
| CA-ACR-07-05 | RN-ACR-12 | Una causa con acciones vinculadas | El actor intenta descartarla | Se muestra "Reasigna las acciones vinculadas antes de descartar una causa." |
| CA-ACR-07-06 | RN-ACR-13 | La documentación complementaria desactivada | El actor guarda sin referencias | El análisis se guarda y no exige documentos |
| CA-ACR-07-07 | RN-ACR-13 | La documentación complementaria activada | El actor registra referencias y nombres de archivos | Se guardan las referencias y los nombres |
| CA-ACR-07-08 | RN-ACR-12 | Una causa en estado Descartada sin sustento, referencia ni documento | El actor guarda | Se muestra "Registra el sustento o evidencia de las causas verificadas o descartadas." y no se guarda |
| CA-ACR-07-09 | RN-ACR-12 | Una causa Verificada con un documento adjunto y sin sustento escrito | El actor guarda | Se guarda la validación |
| CA-ACR-07-10 | RN-ACR-12, RN-ACR-09 | Una causa Descartada con sustento | El actor guarda | La causa sigue en el mapa y en la tabla de causas con su estado y sustento, y no exige acciones |
| CA-ACR-07-11 | RN-ACR-09 | Un porqué P que solo explica una causa X Descartada | El actor guarda | P es causa raíz, aparece en la tabla de causas y exige al menos una acción |
| CA-ACR-07-12 | RN-ACR-09 | Un porqué P que explica una causa X Descartada y otra causa Y no descartada | El actor guarda | P no es causa raíz; Y sigue siéndolo |
| CA-ACR-07-13 | RN-ACR-10, RN-ACR-12 | Un porqué P que es causa raíz con una acción porque X está Descartada | El actor devuelve X a Por verificar | Se muestra "Retira o reasigna la acción vinculada antes de profundizar esta causa." y X sigue Descartada |
| CA-ACR-07-14 | RN-ACR-17 | Todas las causas Descartadas y ninguna otra causa raíz | El responsable intenta enviar la propuesta | Se muestra "Completar la propuesta" con el detalle |
| CA-ACR-07-15 | RN-ACR-SA-28 | Un documento de validación de 11 MB | El actor guarda el análisis | Se muestra el mensaje de tamaño y no se guarda el análisis hasta que quite el archivo |
| CA-ACR-07-16 | RN-ACR-SA-28 | Un análisis guardado con un adjunto previo, y una nueva carga de tres archivos válidos | El Repositorio confirma dos y después devuelve un fallo definitivo para el tercero | Antes del fallo se informa que el guardado está pendiente; al fallar, ninguno de los nuevos queda asociado, se informa el fallo y el análisis guardado y su adjunto previo siguen intactos |
| CA-ACR-07-17 | RN-ACR-SA-28 | Un análisis con adjuntos ya guardados y tres documentos nuevos de validación más tres complementarios, todos válidos | Pulsa «Guardar análisis»; quita un archivo nuevo y vuelve a guardar | Con seis se rechaza todo el guardado y se conservan los adjuntos previos; con cinco se acepta la carga sin contar los previos y se asocian los nuevos al confirmarse todos |

### CU-ACR-08 · Registrar el plan de acción

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-08-01 | RN-ACR-16 | Una causa y un responsable de acción | El actor guarda una acción con inicio 05/12 y compromiso 20/12 | La acción se guarda con estado En proceso |
| CA-ACR-08-02 | RN-ACR-16 | Una acción con inicio 21/12 y compromiso 20/12 | El actor guarda | Se muestra "La fecha de ejecución debe ser igual o posterior a la de inicio." |
| CA-ACR-08-03 | RN-ACR-16 | Un expediente sin causas | El actor pulsa "Agregar acción" | Se muestra "Primero registra una causa" |
| CA-ACR-08-04 | RN-ACR-16 | Un expediente de SHO | El actor guarda una acción sin tipo de control | No se permite guardar (el tipo de control es obligatorio) |
| CA-ACR-08-05 | RN-ACR-16 | El campo de la acción | El actor escribe 221 caracteres | El sistema limita el texto a 220 caracteres |
| CA-ACR-08-06 | RN-ACR-SA-22, RN-ACR-27 | Un expediente En elaboración | El actor retira una acción y confirma | La acción se elimina, se informa "Acción retirada" y queda el hecho en el historial con el actor, la fecha y la descripción de la acción |
| CA-ACR-08-09 | RN-ACR-SA-22, RN-ACR-27 | Una acción de un expediente En elaboración y el diálogo de retiro abierto | El actor cancela el retiro | Se conserva la acción y no se agrega el hecho "Acción retirada" al historial |
| CA-ACR-08-10 | RN-ACR-16 | Hoy es 14/12, el expediente se gatilló el 10/12 y su plazo de presentación vence el 25/12 | El actor guarda una acción con inicio y compromiso el 09/12 y otra con inicio el 26/12 y compromiso el 27/12 | Se guardan ambas: el primer compromiso no se rechaza por estar antes de hoy o del gatillado, y el segundo no se rechaza por quedar después del plazo de presentación |
| CA-ACR-08-08 | RN-ACR-SA-26 | Un expediente de SIGTASA Auditorías | El actor guarda una acción sin fecha de inicio | La acción se guarda y el plan muestra "—" en la fecha de inicio |
| CA-ACR-08-07 | RN-ACR-SA-22 | Un expediente En ejecución | El actor mira el plan | No hay botones Editar acción ni Retirar |

### CU-ACR-09 · Designar el verificador de eficacia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-09-01 | RN-ACR-25 | Un expediente de Calidad En ejecución con designación vigente | El Coordinador ACR de Calidad cambia el verificador por uno que no ejecuta acciones y la fecha por una igual al último compromiso vigente, con motivo | Se guarda y se informa "Designación de eficacia guardada" |
| CA-ACR-09-02 | RN-ACR-25 | Un verificador que ejecuta una acción del plan | El coordinador guarda | Se muestra "El verificador debe ser distinto de todos los ejecutores del plan." y se conserva la designación vigente |
| CA-ACR-09-03 | RN-ACR-25 | Una fecha un día anterior a la última fecha compromiso vigente | El coordinador guarda | Se muestra "La fecha de eficacia debe ser igual o posterior al último compromiso de las acciones." |
| CA-ACR-09-04 | RN-ACR-25 | Un plan sin acciones | El coordinador intenta guardar la designación | Se muestra "Registra las acciones antes de designar al verificador." |
| CA-ACR-09-05 | RN-ACR-25 | Una designación existente y el plan En ejecución | El coordinador modifica sin motivo | Se muestra "Registra el motivo del cambio." |
| CA-ACR-09-06 | RN-ACR-25 | Una designación existente | El coordinador guarda los mismos datos | Se muestra "No se identificaron cambios en la designación." y no se registra una modificación |
| CA-ACR-09-07 | RN-ACR-25 | Una modificación válida | El coordinador guarda con motivo | El historial conserva los valores anteriores y los nuevos, el usuario, la fecha y el motivo |
| CA-ACR-09-08 | RN-ACR-25 | Un expediente de SIGTASA Auditorías | El actor mira el plan | No existe el panel de programación de eficacia; la designación ocurre en la funcionalidad de verificación de eficacia del origen |
| CA-ACR-09-09 | RN-ACR-25 | Un diálogo de modificación abierto mientras el expediente pasa a Cerrado | El coordinador guarda | Se rechaza con "La designación ya no puede modificarse desde el ACR." y se conserva la designación vigente |
| CA-ACR-09-10 | RN-ACR-25 | Un expediente de Calidad Cerrado con una designación válida | El coordinador abre el panel de eficacia | Ve "Designación registrada" y la designación solo para consulta, sin "Modificar designación", resultado de eficacia ni confirmación de recepción por Calidad |
| CA-ACR-09-11 | RN-ACR-25 | Un Responsable del ACR asignado con el expediente En elaboración, Observado o Pendiente de aprobación | Abre el plan | No se ofrece designar ni modificar el verificador |
| CA-ACR-09-12 | RN-ACR-25 | El Coordinador ACR global y un Coordinador ACR de SIGTASA Auditorías | Abren un expediente de Calidad | No se ofrece designar ni modificar el verificador |
| CA-ACR-09-13 | RN-ACR-25 | Un Coordinador ACR de Calidad con expedientes Pendiente de asignación, En elaboración y Observado | Abre el plan | No se ofrece designar ni modificar el verificador |
| CA-ACR-09-14 | RN-ACR-25 | Una modificación válida con el expediente En ejecución | El coordinador guarda | El expediente sigue En ejecución sin nueva aprobación y no cambian las fechas compromiso ni la fecha de presentación |
| CA-ACR-09-15 | RN-ACR-25 | Un usuario habilitado del directorio que no integra el análisis y no ejecuta acciones | El coordinador lo elige como verificador | Se acepta |
| CA-ACR-09-16 | RN-ACR-25 | Un expediente de Calidad Pendiente de aprobación sin designación registrada | El coordinador abre el panel del plan | El campo "Estado de la designación" muestra "Pendiente de designación o ajuste" |
| CA-ACR-09-17 | RN-ACR-25 | Un expediente de Calidad En ejecución cuyo verificador registrado ya no está habilitado | El coordinador abre el panel del plan | El campo "Estado de la designación" muestra "Pendiente de designación o ajuste" sin cambiar los datos registrados ni el estado del expediente |

### CU-ACR-10 · Enviar la propuesta

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-10-01 | RN-ACR-17 | Una propuesta completa | El responsable confirma el envío | El expediente pasa a Pendiente de aprobación y el historial registra "Propuesta enviada" |
| CA-ACR-10-02 | RN-ACR-17 | Una causa no descartada sin acciones | El responsable intenta enviar | Se muestra "Completar la propuesta" con el detalle |
| CA-ACR-10-03 | RN-ACR-17 | Un expediente de SHO con una acción sin fecha de inicio | El responsable intenta enviar | Se muestra "Completar la propuesta" |
| CA-ACR-10-04 | RN-ACR-17, RN-ACR-25 | Un expediente de Calidad sin designación de eficacia | El responsable envía la propuesta | Se envía y pasa a Pendiente de aprobación sin exigir verificador ni fecha |
| CA-ACR-10-05 | RN-ACR-18 | Cambios sin guardar en el mapa | El responsable intenta enviar | Se muestra "Cambios del mapa sin guardar" |
| CA-ACR-10-06 | RN-ACR-18 | Cambios sin guardar en las seis preguntas | El responsable intenta enviar | Se muestra "Análisis sin guardar" |
| CA-ACR-10-07 | RN-ACR-19 | Un primer envío el 04/12 | El responsable envía | La fecha del primer envío es el 04/12 |
| CA-ACR-10-08 | RN-ACR-19 | Una propuesta devuelta y reenviada el 08/12 | El responsable reenvía | La fecha del primer envío sigue siendo el 04/12 y la del último envío es el 08/12 |
| CA-ACR-10-09 | RN-ACR-19 | Un envío realizado | El actor mira el Formato ACR | El formato queda de solo lectura y los coordinadores habilitados según RN-ACR-24 reciben un aviso |
| CA-ACR-10-10 | RN-ACR-19, RN-ACR-24, RN-ACR-30 | Dos coordinadores habilitados para un caso recibido con responsable del origen | El responsable envía la propuesta | El diálogo identifica a ambos y ambos reciben el aviso de aprobación pendiente |
| CA-ACR-10-11 | RN-ACR-19, RN-ACR-24, RN-ACR-30 | Un caso con asignación en el módulo y coordinador asignador habilitado | El responsable envía | Solo el asignador recibe aviso y el diálogo muestra su nombre |
| CA-ACR-10-12 | RN-ACR-19, RN-ACR-24 | Ningún coordinador habilitado | El responsable confirma el envío | La propuesta queda Pendiente de aprobación y se muestra el texto previsto sin coordinador; al habilitarse uno aparece entre sus pendientes |

### CU-ACR-11 · Revisar la propuesta

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-11-01 | RN-ACR-21, RN-ACR-22 | Un expediente Pendiente de aprobación | El coordinador aprueba | El expediente pasa a En ejecución, se registra aprobador y fecha, y se informa "Plan aprobado · ACR en ejecución" |
| CA-ACR-11-02 | RN-ACR-21 | El coordinador es el responsable del análisis | Intenta aprobar | Se muestra "No puedes aprobar tu propio análisis." |
| CA-ACR-11-03 | RN-ACR-21 | Un expediente ya aprobado por otra persona | El coordinador intenta aprobar | Se muestra "La propuesta ya fue procesada." |
| CA-ACR-11-04 | RN-ACR-22 | Un plan con compromiso 20/12 | El coordinador aprueba | La fecha original de la acción es 20/12 |
| CA-ACR-11-05 | RN-ACR-22 | Una acción de Calidad sin fecha de inicio | El coordinador aprueba | La aprobación no modifica la fecha de inicio, que sigue vacía |
| CA-ACR-11-06 | RN-ACR-23 | Una propuesta pendiente | El coordinador devuelve con un motivo | El expediente pasa a Observado y el motivo es visible al responsable |
| CA-ACR-11-07 | RN-ACR-23 | Una devolución sin motivo | El coordinador pulsa "Devolver propuesta" | Se muestra "Escribe el motivo de devolución." |
| CA-ACR-11-08 | RN-ACR-24 | Un caso de Calidad que llegó del origen con el responsable asignado | El Coordinador ACR de Calidad revisa | Aprueba el Coordinador ACR de Calidad |
| CA-ACR-11-09 | RN-ACR-24, RN-ACR-31 | Una persona con los perfiles Coordinador ACR de Calidad y Coordinador evaluador Local que asignó al responsable en el módulo | Revisa la propuesta | Aprueba con el perfil de Coordinador ACR y después puede revisar evidencias en el nivel Local |
| CA-ACR-11-10 | RN-ACR-SA-21 | Un expediente de SHO con dos acciones | El coordinador aprueba | Se generan los controles `CTRL-<código ACR>-1` y `CTRL-<código ACR>-2` |
| CA-ACR-11-11 | RN-ACR-SA-21 | Un expediente de un origen distinto de SHO | El coordinador aprueba | No se generan controles |
| CA-ACR-11-12 | RN-ACR-25 | Un expediente de Calidad Pendiente de aprobación | El coordinador aprueba sin indicar el verificador | Se muestra "Completar programación de eficacia" con "Selecciona un verificador del directorio.", no se aprueba y el expediente sigue Pendiente de aprobación |
| CA-ACR-11-13 | RN-ACR-25, RN-ACR-IO-21 | Un expediente de Calidad Pendiente de aprobación | El coordinador aprueba con un verificador válido y una fecha igual al último compromiso | El expediente pasa a En ejecución, se guarda la designación con el historial "Verificador de eficacia designado" y el plan aprobado queda disponible para Calidad |
| CA-ACR-11-14 | RN-ACR-25 | Un verificador que ejecuta una acción del plan | El coordinador aprueba | Se muestra "El verificador debe ser distinto de todos los ejecutores del plan." y no se aprueba |
| CA-ACR-11-15 | RN-ACR-25 | Una fecha de eficacia anterior al último compromiso | El coordinador aprueba | Se muestra "La fecha de eficacia debe ser igual o posterior al último compromiso de las acciones." y no se aprueba |
| CA-ACR-11-16 | RN-ACR-25, RN-ACR-23 | Un expediente de Calidad Pendiente de aprobación | El coordinador devuelve con un motivo sin indicar verificador | El expediente pasa a Observado, no se exige la designación y no se pone a disposición el plan aprobado |
| CA-ACR-11-17 | RN-ACR-25 | Un expediente de SIGTASA Auditorías Pendiente de aprobación | El coordinador aprueba | No se pide verificador ni fecha de eficacia |
| CA-ACR-11-18 | RN-ACR-IO-21 | Una aprobación ya puesta a disposición de Calidad | Se vuelve a poner a disposición la misma aprobación | No se registra otro retorno y Calidad no genera una segunda SAC |
| CA-ACR-11-19 | RN-ACR-24, RN-ACR-32 | Dos coordinadores del mismo origen y el primero asignó al responsable | El segundo consulta e intenta revisar | Puede consultar el expediente pero no aprobar ni devolver; el pendiente de aprobación corresponde al primero |
| CA-ACR-11-20 | RN-ACR-24 | El segundo coordinador reasignó al responsable antes del último envío | Se abre la revisión | Solo el segundo coordinador está habilitado mientras conserve su autorización |
| CA-ACR-11-21 | RN-ACR-24 | El asignador vigente pierde autorización | Otro coordinador autorizado del mismo origen revisa | Puede aprobar o devolver; el asignador no puede decidir |
| CA-ACR-11-22 | RN-ACR-21, RN-ACR-24 | El asignador es también el responsable del análisis | Otro coordinador autorizado del origen revisa | Puede aprobar o devolver; el responsable no puede revisar su propio análisis |
| CA-ACR-11-23 | RN-ACR-21, RN-ACR-24 | Dos coordinadores habilitados por una asignación recibida del origen | Ambos intentan decidir la misma propuesta | Solo la primera decisión válida cambia el estado; el otro recibe "La propuesta ya fue procesada." |
| CA-ACR-11-24 | RN-ACR-21, RN-ACR-24 | Un coordinador global o de otro origen sin autorización de revisión del expediente | Intenta aprobar o devolver | La operación se rechaza sin cambiar el estado |

### CU-ACR-12 · Mis pendientes y notificaciones

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-12-01 | RN-ACR-SA-23 | Un Responsable de acción con dos acciones en seguimiento del mismo origen y una completada de otro origen | Abre Mis pendientes | Los contadores muestran 2 acciones en seguimiento, 1 origen con pendientes y 1 acción completada |
| CA-ACR-12-02 | RN-ACR-SA-23 | Un Coordinador evaluador Local | Abre el menú | La pantalla se llama "Evidencias por revisar" y no tiene el filtro Mostrar |
| CA-ACR-12-03 | RN-ACR-SA-23 | Un Responsable de acción con acciones asignadas en seguimiento de SHO y SIGTASA Calidad y una completada de SHO | Filtra Origen por SHO y Mostrar por Completadas | Solo se lista la acción completada de SHO; los contadores siguen mostrando 2 acciones en seguimiento, 2 orígenes con pendientes y 1 acción completada |
| CA-ACR-12-07 | RN-ACR-SA-23, RN-ACR-32 | Un Responsable de acción en la pantalla Mis pendientes | Pulsa un contador | No se aplica ningún filtro: los contadores son informativos |
| CA-ACR-12-04 | RN-ACR-30 | Un Coordinador ACR con un caso por asignar | Abre las notificaciones | Aparece "Nuevo ACR por asignar" con el botón Abrir |
| CA-ACR-12-05 | RN-ACR-30 | Un Responsable de acción con una evidencia observada | Abre las notificaciones | Aparece "Evidencia observada" |
| CA-ACR-12-06 | RN-ACR-30 | Un perfil sin tareas | Abre las notificaciones | Se muestra "Este perfil no tiene avisos pendientes." |
| CA-ACR-12-08 | RN-ACR-SA-23, RN-ACR-32 | Un usuario con solo el perfil de Coordinador ACR de Calidad | Abre el menú | No ve la entrada Mis pendientes y sus expedientes pendientes están en la bandeja |
| CA-ACR-12-09 | RN-ACR-SA-23, RN-ACR-31 | Un usuario con los perfiles Coordinador ACR de Calidad y Coordinador evaluador Local | Abre el menú | Ve la entrada Evidencias por revisar por su perfil de evaluador |
| CA-ACR-12-10 | RN-ACR-30 | El Coordinador ACR global | Abre las notificaciones | Se muestran sus avisos, o "Este perfil no tiene avisos pendientes." si no tiene |
| CA-ACR-12-11 | RN-ACR-SA-23 | Un Responsable del ACR con acciones asignadas | Abre el menú | Ve la entrada Mis pendientes con sus acciones |
| CA-ACR-12-12 | RN-ACR-SA-23 | Una acción en Pendiente de evidencia de un expediente En ejecución, asignada al actor | Abre Mis pendientes | La fila tiene "Cargar evidencia", "Solicitar reprogramación" y "Ver ACR" |
| CA-ACR-12-13 | RN-ACR-SA-23 | Una acción en Pendiente de envío | Abre Mis pendientes | La fila tiene "Ver seguimiento", "Solicitar reprogramación" y "Ver ACR", y no tiene un botón "Enviar" |
| CA-ACR-12-14 | RN-ACR-SA-23 | Una acción En revisión | Abre Mis pendientes | La fila tiene "Ver seguimiento", "Solicitar reprogramación" y "Ver ACR" |
| CA-ACR-12-15 | RN-ACR-SA-23 | Una acción con una sola evidencia Observada | El responsable abre Mis pendientes y pulsa "Subsanar evidencia" | La fila conserva "Solicitar reprogramación" y "Ver ACR"; el diálogo de subsanación se abre directamente para la única evidencia Observada |
| CA-ACR-12-16 | RN-ACR-SA-23 | Una acción Completada, con el filtro Mostrar en Completadas | Abre Mis pendientes | La fila tiene "Ver seguimiento" y "Ver ACR", y no tiene "Solicitar reprogramación" |
| CA-ACR-12-17 | RN-ACR-SA-23 | Un plan sin aprobar con acciones asignadas al actor | Abre Mis pendientes | Las acciones de ese plan no se listan |
| CA-ACR-12-18 | RN-ACR-SA-23 | Un Coordinador evaluador Local con una evidencia por revisar | Abre Evidencias por revisar | La fila tiene "Revisar evidencia" y "Ver ACR", y no tiene "Solicitar reprogramación" |
| CA-ACR-12-19 | RN-ACR-SA-23 | Una acción en Pendiente de evidencia | El actor pulsa "Cargar evidencia" en la fila | Se abre el expediente en Evidencias filtrado por la acción y el diálogo con el botón "Guardar y enviar a revisión" |
| CA-ACR-12-20 | RN-ACR-SA-23 | Una acción en Pendiente de envío | El actor pulsa "Ver seguimiento" | Se abre el expediente en Evidencias filtrado por la acción, donde está "Enviar" en la fila de la evidencia |
| CA-ACR-12-21 | RN-ACR-30, RN-ACR-20 | Un expediente En elaboración sin primer envío y con la fecha límite de ayer | El Responsable del ACR asignado abre las notificaciones | Aparece "Plazo de ACR vencido" con el botón Abrir |
| CA-ACR-12-22 | RN-ACR-30, RN-ACR-20 | El mismo expediente | El Coordinador ACR del origen abre las notificaciones | Aparece "Plazo de ACR vencido" con el botón Abrir |
| CA-ACR-12-23 | RN-ACR-30 | Un expediente Pendiente de asignación sin primer envío y con la fecha límite de ayer | El Coordinador ACR del origen abre las notificaciones | Aparece "Plazo de ACR vencido" |
| CA-ACR-12-24 | RN-ACR-30 | El mismo expediente Vencido | Abre las notificaciones el Coordinador ACR global, un Coordinador ACR de otro origen, el Responsable de acción o el Coordinador evaluador | No aparece "Plazo de ACR vencido" |
| CA-ACR-12-25 | RN-ACR-30, RN-ACR-20 | Un expediente cuya fecha límite es hoy y sin primer envío | El Responsable del ACR abre las notificaciones | No aparece "Plazo de ACR vencido" porque el estado es Vence hoy |
| CA-ACR-12-26 | RN-ACR-30 | Un expediente Vencido | El Responsable del ACR envía la propuesta por primera vez | El aviso "Plazo de ACR vencido" desaparece de las notificaciones |
| CA-ACR-12-27 | RN-ACR-30 | Un expediente con primer envío posterior a la fecha límite | Los perfiles abren las notificaciones | No aparece "Plazo de ACR vencido" porque ya tiene primer envío |
| CA-ACR-12-28 | RN-ACR-SA-23 | Un evaluador puede revisar dos evidencias de un expediente de Calidad y una de otro expediente del mismo origen; hay otra evidencia pendiente de un nivel que no puede revisar | Abre Evidencias por revisar | Los contadores muestran 3 evidencias por revisar, 1 origen con pendientes y 2 expedientes |
| CA-ACR-12-29 | RN-ACR-30 | Avisos de asignación, aprobación, plazo vencido, elaboración o devolución con acceso al expediente | El destinatario pulsa "Abrir" en cada aviso | Abre Formato ACR del expediente sin filtro ni diálogo; muestra los controles autorizados |
| CA-ACR-12-30 | RN-ACR-30 | Un aviso de reprogramación pendiente de evaluación | El coordinador pulsa "Abrir" | Abre Plan de acción del expediente sin filtro y no decide la solicitud |
| CA-ACR-12-31 | RN-ACR-30 | Un aviso de evidencia por revisar o de evidencia observada con la operación aún habilitada | El destinatario pulsa "Abrir" | Abre Evidencias filtrada por la acción y muestra el diálogo de revisión de la evidencia indicada o de subsanación de la evidencia observada, respectivamente, sin guardar cambios |
| CA-ACR-12-32 | RN-ACR-30 | Un aviso de pendiente de evidencia o pendiente de envío | El destinatario pulsa "Abrir" | Abre Evidencias filtrada por la acción sin abrir diálogo ni cargar o enviar una evidencia |
| CA-ACR-12-33 | RN-ACR-SA-23, RN-ACR-SA-11 | Una acción con dos evidencias Observadas y otra Pendiente de revisión; otra acción del mismo expediente también tiene una Observada | El responsable pulsa "Subsanar evidencia" en Mis pendientes y elige la segunda fila observada | Solo aparecen las dos Observadas de la acción seleccionada y no se abre ningún diálogo hasta elegir una fila. Al elegir la segunda, se abre el diálogo únicamente para esa evidencia |

### CU-ACR-13 · Cargar una evidencia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-13-01 | RN-ACR-SA-05 | Una acción asignada al actor | Carga una descripción de 1000 caracteres y un archivo | Se crea una evidencia En preparación; el título coincide con la descripción completa sin sufijo y se informa "Evidencia guardada en preparación" |
| CA-ACR-13-11 | RN-ACR-SA-26 | Una acción de Calidad sin fecha de inicio y con compromiso el 09/12 | El responsable carga su primera evidencia el 10/12 y la evidencia se aprueba el 15/12 | La carga se admite, la fecha de inicio queda en 10/12 y el compromiso se conserva en 09/12 |
| CA-ACR-13-12 | RN-ACR-SA-26 | Una acción con fecha de inicio 05/12 | El responsable carga su primera evidencia el 10/12 | La fecha de inicio sigue siendo el 05/12 |
| CA-ACR-13-02 | RN-ACR-SA-05 | Cinco archivos válidos y cupo para cinco evidencias | El actor los carga con una descripción de 1000 caracteres | Se crean cinco evidencias con la descripción intacta; cada título tiene 1004 caracteres, incluida la descripción, un espacio y su sufijo de (1) a (5) |
| CA-ACR-13-03 | RN-ACR-SA-05 | Una descripción vacía | El actor guarda | Se muestra "Completa la descripción y selecciona al menos un archivo." |
| CA-ACR-13-04 | RN-ACR-SA-05 | Un diálogo de guardar y enviar abierto desde Mis pendientes | El actor guarda | La evidencia queda Pendiente de revisión |
| CA-ACR-13-13 | RN-ACR-SA-05 | El botón "Cargar evidencia" de la pestaña Evidencias | El actor lo pulsa y guarda | El diálogo tiene "Guardar evidencia" y la evidencia queda En preparación |
| CA-ACR-13-14 | RN-ACR-SA-28 | Un archivo de 11 MB | El actor guarda la carga | Se muestra "El archivo «<nombre>» supera el tamaño máximo de 10 MB." y no se crea ninguna evidencia |
| CA-ACR-13-15 | RN-ACR-SA-28 | Un archivo ZIP | El actor guarda la carga | Se muestra "El archivo «<nombre>» tiene un formato no permitido. Formatos permitidos: PDF, DOCX, XLSX, JPG, PNG." y no se crea ninguna evidencia |
| CA-ACR-13-16 | RN-ACR-SA-28 | Una acción con cuatro evidencias de cargas anteriores y dos archivos nuevos válidos | El actor guarda la carga | Se muestra "Esta acción admite hasta 5 evidencias. No se guardó ningún archivo de esta carga." y la acción conserva cuatro evidencias |
| CA-ACR-13-17 | RN-ACR-SA-28 | Tres archivos válidos y uno que supera el tamaño | El actor guarda la carga | No se crea ninguna evidencia, el diálogo sigue abierto con la descripción y la selección, y el actor puede quitar el archivo inválido y guardar |
| CA-ACR-13-18 | RN-ACR-SA-28 | Una acción sin evidencias y cinco archivos PDF de exactamente 10 MB cada uno | El actor guarda la carga | Se crean cinco evidencias con el sufijo (1) a (5) |
| CA-ACR-13-19 | RN-ACR-SA-28, RN-ACR-SA-05 | Una descripción vacía y un archivo que supera el tamaño | El actor guarda la carga | Se muestra primero "Completa la descripción y selecciona al menos un archivo." |
| CA-ACR-13-20 | RN-ACR-SA-29 | Un actor autorizado con una acción habilitada para cargar evidencias | Abre la carga de archivos | Se muestra "No adjuntes archivos que contengan información sensible." antes de confirmar la carga |
| CA-ACR-13-21 | RN-ACR-SA-01, RN-ACR-SA-05, RN-ACR-SA-23 | Una acción con una evidencia Observada y cupo para otra | El responsable guarda un archivo nuevo sin enviarlo | El archivo se registra como evidencia En preparación y la acción mantiene Evidencia observada y "Subsanar evidencia" |
| CA-ACR-13-22 | RN-ACR-SA-01, RN-ACR-SA-28 | Una acción Pendiente de evidencia con cupo para tres evidencias | Desde Mis pendientes se pulsa "Guardar y enviar a revisión" con tres archivos válidos. El Repositorio confirma primero dos y después el tercero | Mientras falta una confirmación, se informa que el guardado está pendiente y no se crean evidencias, no se ocupa cupo ni se inicia la revisión. Al confirmar los tres, se crean tres evidencias y pasan a revisión una sola vez; la acción pasa directamente a En revisión, sin quedar Pendiente de envío |
| CA-ACR-13-23 | RN-ACR-SA-28 | Una acción con una evidencia previamente guardada y cupo para tres nuevas | De tres archivos válidos, el Repositorio confirma dos y devuelve un fallo definitivo para el tercero | Se informa el fallo, no se crea ni envía ninguna evidencia de la carga, no cambia el cupo y se conserva la evidencia anterior |
| CA-ACR-13-24 | RN-ACR-SA-26, RN-ACR-SA-28 | Una acción de Calidad sin fecha de inicio | ACR recibe la primera carga el 16/12 y el Repositorio confirma todos sus archivos el 17/12, en hora de Lima | Hasta la confirmación no se registra inicio; luego el plan muestra 16/12 como fecha de inicio |
| CA-ACR-13-05 | RN-ACR-SA-04 | Un expediente cuyo plan no está aprobado | El actor abre Evidencias | Se muestra "El coordinador aprueba el plan para habilitar la ejecución y la carga de evidencias." |
| CA-ACR-13-06 | RN-ACR-SA-04 | Una acción asignada a otra persona | El actor intenta cargar | No puede: el servidor rechaza |
| CA-ACR-13-07 | RN-ACR-SA-04 | Una acción Completada | El actor busca el botón | No hay botón Cargar evidencia |
| CA-ACR-13-08 | RN-ACR-SA-03 | Los cuatro estados de evidencia | Se consulta la pestaña Evidencias | Se muestran En preparación, Pendiente de revisión, Observada y Aprobada según corresponda |
| CA-ACR-13-09 | RN-ACR-SA-01 | Una acción sin evidencias | Se consulta el plan | El progreso es Pendiente de evidencia |
| CA-ACR-13-10 | RN-ACR-SA-01 | Una acción con una evidencia En preparación | Se consulta el plan | El progreso es Pendiente de envío |

### CU-ACR-14 · Enviar una evidencia a revisión

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-14-01 | RN-ACR-SA-06 | Una evidencia En preparación de SIGTASA Calidad | El actor la envía | Queda Pendiente de revisión en el nivel Local y el diálogo indica "La primera revisión corresponde al nivel Local." |
| CA-ACR-14-03 | RN-ACR-SA-07 | Una evidencia de SHO | El actor la envía | El primer nivel es Higiene Ocupacional |
| CA-ACR-14-04 | RN-ACR-SA-07 | Una evidencia de SIGTASA SSOMA | El actor la envía | El primer nivel es Local y el segundo es Corporativa |
| CA-ACR-14-05 | RN-ACR-SA-07 | Una evidencia de SIGTASA Auditorías | El actor la envía | El primer nivel es Local y el segundo Corporativa |
| CA-ACR-14-07 | RN-ACR-SA-07, RN-ACR-SA-06 | Los cuatro orígenes del catálogo | Se consultan sus niveles de revisión | Cada origen tiene al menos un nivel y toda evidencia enviada queda Pendiente de revisión en su primer nivel |
| CA-ACR-14-08 | RN-ACR-SA-01, RN-ACR-SA-06, RN-ACR-SA-23 | Una acción con dos evidencias En preparación y una Observada | El responsable confirma el envío de una evidencia En preparación | Solo la seleccionada pasa a Pendiente de revisión; la otra sigue En preparación y la acción conserva Evidencia observada y "Subsanar evidencia" |

### CU-ACR-15 · Revisar una evidencia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-15-01 | RN-ACR-SA-08, RN-ACR-SA-12 | Una evidencia en nivel Local de Calidad | El evaluador Local aprueba | Pasa a Corporativa; la evidencia y su versión siguen Pendientes de revisión y se informa "Evidencia aprobada y derivada al siguiente nivel" |
| CA-ACR-15-02 | RN-ACR-SA-08, RN-ACR-SA-12 | Una evidencia en nivel Corporativa | El evaluador Corporativa aprueba | La evidencia y su versión quedan Aprobadas, sin alterar el archivo ni la descripción, y se informa "Evidencia aprobada" |
| CA-ACR-15-03 | RN-ACR-SA-02 | Una acción con dos evidencias, una Aprobada y otra Pendiente de revisión | Se aprueba la segunda | La acción queda Completada con estado Finalizado |
| CA-ACR-15-04 | RN-ACR-SA-02 | Una acción con una evidencia Aprobada y otra Observada | Se consulta el plan | La acción no está Completada |
| CA-ACR-15-05 | RN-ACR-SA-09 | Un evaluador del nivel Corporativa y una evidencia en nivel Local | El evaluador intenta revisar | No puede revisar: no es su nivel |
| CA-ACR-15-06 | RN-ACR-SA-09 | Una acción cuyo responsable es el propio evaluador | El evaluador intenta revisar | No puede revisar esa evidencia |
| CA-ACR-15-07 | RN-ACR-SA-10, RN-ACR-SA-12 | Una evidencia Pendiente de revisión | El evaluador observa con un motivo | La evidencia y su versión quedan Observadas sin alterar el archivo ni la descripción; vuelve al responsable y se informa "Evidencia observada" |
| CA-ACR-15-08 | RN-ACR-SA-10 | Una observación sin motivo | El evaluador registra | Se muestra "Escribe el motivo de la observación." |
| CA-ACR-15-09 | RN-ACR-SA-12 | Una evidencia con decisiones registradas | Se busca modificar una decisión | No existe operación para modificarla |
| CA-ACR-15-10 | RN-ACR-SA-25 | La última acción pendiente de un plan | Se aprueba su última evidencia | Se informa "Evidencias completas · ACR cerrado automáticamente" |
| CA-ACR-15-11 | RN-ACR-31, RN-ACR-SA-09 | Un usuario con los perfiles Coordinador ACR y Coordinador evaluador Local, y responsable de una acción | Intenta revisar la evidencia de esa acción | No puede: la separación de funciones aplica a la persona aunque tenga el perfil de evaluador |
| CA-ACR-15-12 | RN-ACR-SA-07, RN-ACR-31 | Una persona con los perfiles Coordinador ACR de SHO y Coordinador evaluador · Higiene Ocupacional | Revisa una evidencia Pendiente de revisión de otra persona en SHO | Puede aprobarla u observarla en el nivel Higiene Ocupacional |
| CA-ACR-15-13 | RN-ACR-SA-09 | Una persona con solo el perfil Coordinador ACR de SHO | Intenta revisar una evidencia | No puede: no tiene el perfil de evaluador del nivel Higiene Ocupacional |
| CA-ACR-15-14 | RN-ACR-SA-09 | Un evaluador habilitado revisa evidencias con archivos PDF, DOCX, PNG, JPG y XLSX | Consulta cada archivo en el diálogo de revisión | PDF y DOCX abren el visor de documentos; PNG y JPG abren el visor de imágenes; XLSX se descarga sin vista previa. Consultar no cambia el estado ni registra una decisión |

### CU-ACR-16 · Subsanar una evidencia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-16-01 | RN-ACR-SA-11 | Una evidencia Observada por Corporativa | El responsable sube un archivo corregido | Se crea la versión 2, vuelve al nivel Local y se informa "Nueva versión enviada a revisión local" |
| CA-ACR-16-02 | RN-ACR-SA-11 | Una subsanación sin archivo | El responsable intenta enviar | Se muestra "Selecciona un archivo y verifica la regla de revisión del origen." |
| CA-ACR-16-03 | RN-ACR-SA-12 | Una evidencia con la versión 1 observada | Se subsana y se consulta el detalle | La versión 1 conserva su archivo, descripción, estado Observada y decisiones; la versión 2 queda Pendiente de revisión y determina el estado de la evidencia |
| CA-ACR-16-04 | RN-ACR-SA-04 | Una evidencia observada de otra persona | El actor busca el botón | No hay botón Subsanar |
| CA-ACR-16-05 | RN-ACR-SA-28 | Una evidencia Observada y un archivo corregido de 11 MB | El actor envía la nueva versión | Se muestra el mensaje de tamaño, no se crea la versión y la evidencia sigue Observada |
| CA-ACR-16-06 | RN-ACR-SA-11, RN-ACR-SA-28 | Una acción con cinco evidencias, una de ellas Observada, y un archivo corregido válido | El actor envía la subsanación y consulta el historial con autorización | Se registra la nueva versión, se mantienen cinco evidencias en la acción y el archivo anterior sigue consultable |

### CU-ACR-17 · Solicitar la reprogramación

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-17-01 | RN-ACR-SA-13 | Una acción con compromiso 20/12 | El responsable pide el 27/12 con sustento | Se registra la solicitud pendiente y se informa "Solicitud enviada al coordinador" |
| CA-ACR-17-02 | RN-ACR-SA-13 | Una fecha propuesta igual o anterior a la vigente | El responsable envía | Se muestra "Indica una fecha posterior y el sustento." |
| CA-ACR-17-03 | RN-ACR-SA-13 | Una solicitud pendiente | El responsable pulsa de nuevo "Solicitar reprogramación" | Se muestra "Solicitud en revisión" con el motivo |
| CA-ACR-17-04 | RN-ACR-SA-13 | Una acción Completada | El actor busca el botón | No hay botón Solicitar reprogramación |
| CA-ACR-17-05 | RN-ACR-SA-28 | Una solicitud con un archivo de sustento en formato no permitido | El actor envía la solicitud | Se muestra el mensaje de formato y no se registra la solicitud |

### CU-ACR-18 · Evaluar la reprogramación

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-18-01 | RN-ACR-SA-14 | Una solicitud pendiente por el 27/12 | El coordinador aprueba con el 27/12 y un comentario | La fecha vigente pasa al 27/12, la original sigue siendo 20/12 y se informa "Decisión registrada" |
| CA-ACR-18-02 | RN-ACR-SA-14 | Una solicitud pendiente | El coordinador rechaza con un comentario | La fecha vigente no cambia |
| CA-ACR-18-03 | RN-ACR-SA-14 | Una decisión sin comentario | El coordinador registra | Se muestra "Registra el sustento de la decisión." |
| CA-ACR-18-04 | RN-ACR-SA-14 | Una nueva fecha igual a la vigente | El coordinador aprueba | Se muestra "Indica una nueva fecha posterior a la vigente." |
| CA-ACR-18-05 | RN-ACR-SA-14 | Un coordinador es la misma persona que presentó la solicitud pendiente | Consulta el plan e intenta abrir o registrar la evaluación por otra vía | La solicitud es visible sin "Evaluar reprogramación"; el servidor rechaza el intento con "No puedes evaluar tu propia solicitud." y conserva la solicitud sin cambios |
| CA-ACR-18-06 | RN-ACR-SA-14, RN-ACR-IO-15 | Un expediente de Calidad con fecha de eficacia 31/12 | El coordinador aprueba el 05/01 | Se muestra "La fecha no puede superar la fecha de eficacia vigente. Modifica primero la programación de eficacia si corresponde." |
| CA-ACR-18-07 | RN-ACR-SA-15 | Una solicitud pendiente y la última evidencia aprobada | La acción queda Completada | La solicitud pasa a cancelled |
| CA-ACR-18-08 | RN-ACR-SA-14, RN-ACR-25 | Un expediente de Calidad con fecha de eficacia 31/12 y una solicitud pendiente por el 05/01 | El coordinador modifica la designación al 10/01 con motivo y luego aprueba la solicitud | La reprogramación se aprueba y no cambian las fechas compromiso de las demás acciones |
| CA-ACR-18-09 | RN-ACR-SA-14 | Una solicitud de reprogramación pendiente en un expediente de Calidad | Se consulta el plan | La fecha compromiso vigente y la fecha de eficacia no cambian y se conserva la fecha original |
| CA-ACR-18-10 | RN-ACR-SA-14, RN-ACR-IO-15 | Una solicitud pendiente de un expediente de SIGTASA Auditorías En ejecución sin fecha de eficacia en ACR, con una acción no completada | Un coordinador habilitado, distinto del solicitante, aprueba una fecha posterior al compromiso vigente con comentario | Se actualiza el compromiso, se conserva la fecha original y no se solicita ni se consulta una fecha de eficacia de Auditorías |
| CA-ACR-18-11 | RN-ACR-SA-14 | Solicitudes pendientes con un DOCX, una imagen, un XLSX o sin archivo de sustento | Un coordinador autorizado abre cada evaluación y consulta el adjunto cuando existe | El DOCX abre el visor de documentos, la imagen abre el visor de imágenes, el XLSX se descarga sin vista previa y la solicitud sin adjunto no ofrece acciones de archivo. Ninguna consulta decide la solicitud |
| CA-ACR-18-12 | RN-ACR-SA-14 | Una persona sin permiso para evaluar la solicitud | Intenta acceder al archivo por la ruta de evaluación | El servidor no entrega el archivo ni su referencia técnica y no modifica la solicitud |

### CU-ACR-19 · Consultar el seguimiento

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-19-01 | RN-ACR-SA-01 | Un expediente cuyo plan no está aprobado | Se consulta el plan | El progreso es Plan por aprobar y no se muestran tarjetas |
| CA-ACR-19-02 | RN-ACR-SA-16 | Un plan con 3 de 4 acciones completadas | Se consulta el plan | El avance es 75 % |
| CA-ACR-19-03 | RN-ACR-SA-17 | Una acción completada cuya última evidencia se envió el 18/12 con compromiso 20/12 | Se consulta el plan | La fecha de cumplimiento es 18/12 y el estado es Completada en plazo |
| CA-ACR-19-04 | RN-ACR-SA-17 | Una acción con compromiso hoy | Se consulta el plan durante el día | El estado es Vence hoy y no Vencida |
| CA-ACR-19-05 | RN-ACR-SA-18 | Una acción no completada con compromiso ayer | Se consulta el plan | El estado es Vencida |
| CA-ACR-19-06 | RN-ACR-SA-18 | Una acción completada con cumplimiento posterior al compromiso | Se consulta el plan | El estado es Completada fuera de plazo |
| CA-ACR-19-07 | RN-ACR-SA-18 | Una acción completada sin fecha de envío en alguna evidencia | Se consulta el plan | El estado es Sin fecha de cumplimiento |
| CA-ACR-19-08 | RN-ACR-SA-19 | Un expediente abierto con dos acciones exigibles al corte, ambas Completadas, una en plazo y otra fuera de plazo | Se consulta el plan | La adherencia es 50 % |
| CA-ACR-19-09 | RN-ACR-SA-19 | Un expediente abierto con una acción exigible al corte Completada cuya evidencia no tiene fecha de envío | Se consulta el plan | La adherencia muestra "No aplica" |
| CA-ACR-19-14 | RN-ACR-SA-19 | Una acción exigible vencida y no completada, y otra exigible cumplida en plazo | Se consulta el plan | La adherencia es 50 %: la vencida entra en el denominador y no suma al numerador |
| CA-ACR-19-15 | RN-ACR-SA-19 | Tres acciones exigibles, todas vencidas y sin completar | Se consulta el plan | La adherencia es 0 % y no "No aplica" |
| CA-ACR-19-16 | RN-ACR-SA-16, RN-ACR-SA-19 | Un plan de diez acciones: 3 completadas en plazo y exigibles al corte, 1 completada fuera de plazo, 1 pendiente vencida y 5 con compromiso futuro | Se consulta el plan | El avance es 40 % y la adherencia es 60 % |
| CA-ACR-19-17 | RN-ACR-SA-19 | Un expediente abierto con plan aprobado cuyas acciones tienen todas compromiso futuro | Se consulta el plan | La adherencia muestra "No aplica" y no 0 % ni 100 % |
| CA-ACR-19-18 | RN-ACR-SA-17 | Una acción con una evidencia observada o pendiente de aprobación | Se consulta el plan | La acción no está Completada para el avance ni para la adherencia |
| CA-ACR-19-19 | RN-ACR-SA-17 | Una acción con solicitud de reprogramación pendiente | Se consulta el plan | La fecha compromiso vigente no cambia y la adherencia usa esa fecha |
| CA-ACR-19-20 | RN-ACR-28 | Un plan de cuatro acciones, dos asignadas al actor y dos a otra persona | El Responsable de acción abre Plan de acción | Ve las cuatro acciones con sus responsables y fechas y los indicadores del plan completo |
| CA-ACR-19-21 | RN-ACR-28 | El mismo plan | El Responsable de acción mira las filas | "Ver evidencias" y "Solicitar reprogramación" aparecen solo en las dos acciones suyas |
| CA-ACR-19-22 | RN-ACR-28 | El mismo plan | El Responsable de acción abre la pestaña Evidencias | Ve solo las evidencias de sus dos acciones |
| CA-ACR-19-23 | RN-ACR-28 | Un Responsable de acción sin acciones en un expediente con plan aprobado | Abre la bandeja | No ve ese expediente |
| CA-ACR-19-24 | RN-ACR-SA-20 | Una acción completada el 18/12 con compromiso el 20/12 | Se consulta el plan | El retraso es 0, no se muestra "día(s) de retraso" y no suma al acumulado |
| CA-ACR-19-25 | RN-ACR-SA-20 | Una acción completada el 20/12 con compromiso el 20/12 | Se consulta el plan | El retraso es 0 y no suma al acumulado |
| CA-ACR-19-26 | RN-ACR-SA-20 | Una acción no completada con compromiso futuro o con compromiso hoy | Se consulta el plan | El retraso es 0, no se muestra y no suma al acumulado |
| CA-ACR-19-27 | RN-ACR-SA-20 | Una acción no completada con compromiso 4 días antes del corte | Se consulta el plan | El retraso es 4 días y suma 4 al acumulado |
| CA-ACR-19-28 | RN-ACR-SA-20 | Una acción completada sin fecha de cumplimiento | Se consulta el plan | El retraso queda sin calcular, no se muestra y no suma al acumulado |
| CA-ACR-19-29 | RN-ACR-SA-20 | Un plan sin aprobar | Se consulta el plan | No se muestran retrasos ni tarjetas |
| CA-ACR-19-30 | RN-ACR-SA-20 | Tres acciones con retrasos de 3, 4 y 0 días | Se consulta el plan | El retraso acumulado es 7 días, el mayor retraso es 4 días y hay 2 acciones con retraso |
| CA-ACR-19-31 | RN-ACR-SA-19, RN-ACR-SA-24 | Un expediente Cerrado con dos acciones Completadas en plazo y ambos compromisos posteriores al corte | Se consulta en la Bandeja y en el Plan de acción y se exporta la fila | Avance y adherencia de 100 % en las tres salidas; el Plan muestra "2 de 2 acciones del plan cumplidas en plazo". Los tres recuentos de acciones exigibles al corte son cero |
| CA-ACR-19-32 | RN-ACR-SA-19 | Un expediente Cerrado con dos acciones Completadas: una en la fecha compromiso vigente y otra después de su compromiso vigente | Se consulta en la Bandeja y en el Plan de acción | Avance de 100 % y adherencia final de 50 %; el Plan muestra "1 de 2 acciones del plan cumplidas en plazo" |
| CA-ACR-19-33 | RN-ACR-SA-19 | Un expediente Cerrado con dos acciones Completadas, una sin fecha efectiva de cumplimiento o sin compromiso vigente | Se consulta en la Bandeja y en el Plan de acción | Avance de 100 %; la adherencia muestra "No aplica" y el Plan indica "Faltan datos de compromiso o cumplimiento" |
| CA-ACR-19-10 | RN-ACR-SA-20 | Una acción cumplida 3 días después del compromiso | Se consulta el plan | El retraso es 3 días y el retraso acumulado suma los retrasos de todas las acciones |
| CA-ACR-19-11 | RN-ACR-SA-20 | Una acción reprogramada | Se consulta el plan | La fecha original se muestra bajo la vigente y el retraso se mide contra la vigente |
| CA-ACR-19-12 | RN-ACR-IO-17 | Un corte a las 00:30 UTC del día siguiente (19:30 hora de Lima) | Se consulta el plan | El corte usa la fecha de Lima |
| CA-ACR-19-13 | RN-ACR-SA-02 | Una acción sin evidencias | Se consulta el plan | El estado de la acción es En proceso |

### CU-ACR-20 · Cerrar el expediente y retornar el resultado

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-20-01 | RN-ACR-26 | Un plan con dos acciones y la segunda se completa | Se aprueba su última evidencia | El expediente pasa a Cerrado, se registra la fecha de cierre y el historial "ACR cerrado automáticamente" |
| CA-ACR-20-02 | RN-ACR-26 | Un plan con una acción En revisión que tiene una última evidencia por aprobar y otra acción sin completar | Se registra la aprobación final de la última evidencia pendiente de la primera acción | La primera acción queda Completada y el expediente sigue En ejecución por la otra acción sin completar |
| CA-ACR-20-03 | RN-ACR-26 | Un expediente Cerrado | Se intenta cargar una evidencia o editar el plan | La operación se rechaza |
| CA-ACR-20-04 | RN-ACR-26, RN-ACR-IO-10 | Un expediente de Calidad con verificador designado | El expediente se cierra | No se espera la evaluación de eficacia y no se declara eficaz el hallazgo |
| CA-ACR-20-05 | RN-ACR-01 | Un expediente En elaboración | Se intenta cerrar sin aprobar | No existe transición de En elaboración a Cerrado y se rechaza |
| CA-ACR-20-06 | RN-ACR-IO-08 | Un expediente que se cierra | Se genera el retorno | Se registra el retorno con resultado Simulado |
| CA-ACR-20-07 | RN-ACR-IO-09 | Un expediente de SIGTASA Auditorías con evidencias aprobadas | Se cierra | El historial registra "PAC completado · Retorno al origen simulado" y el retorno no contiene detalle de evidencias ni evaluaciones |
| CA-ACR-20-08 | RN-ACR-IO-09 | Un expediente de SIGTASA Calidad con dos evidencias de la misma acción cuya última versión aprobada tiene el mismo número | Se cierra | El historial registra "Plan completado · Retorno a Calidad simulado" con verificador y fecha. El retorno incluye solo la última versión aprobada de cada evidencia y distingue sus decisiones por nivel, sin versiones anteriores, archivos ni referencias al Repositorio Digital |
| CA-ACR-20-09 | RN-ACR-IO-09 | Un expediente de SHO | Se cierra | El historial registra "Resultado de cierre disponible para SHO · Simulación" |
| CA-ACR-20-10 | RN-ACR-IO-09, RN-ACR-IO-14 | Un expediente de SIGTASA SSOMA | Se cierra | Auditorías recibe un único retorno Resultado vinculado al evento, lo pone a disposición de SSOMA y no cierra el evento en el origen |
| CA-ACR-20-11 | RN-ACR-IO-15 | Un expediente de SIGTASA Calidad con reprogramación de acciones | Se cierra | El módulo no impone al origen una regla de reprogramación nueva |
| CA-ACR-20-12 | RN-ACR-IO-16 | Un expediente de SHO | Se cierra | Los controles vinculados quedan completados y el módulo no gestiona controles de SHO por separado |
| CA-ACR-20-13 | RN-ACR-IO-10 | Una evaluación de eficacia no eficaz en Auditorías | El origen la registra | El expediente Cerrado del módulo no se reabre |
| CA-ACR-20-14 | RN-ACR-IO-10 | Un expediente de SIGTASA SSOMA con enfoque de Seguridad | Se cierra | No existe verificación de eficacia y el cierre del evento lo decide SIGTASA SSOMA |
| CA-ACR-20-15 | RN-ACR-IO-10, RN-ACR-IO-09 | Un expediente de SIGTASA SSOMA con enfoque de Medio Ambiente | Se cierra | Los resultados quedan disponibles para SIGTASA Auditorías, que designa el verificador y evalúa desde su funcionalidad correspondiente; el módulo no ofrece una pantalla de verificación de eficacia |
| CA-ACR-20-25 | RN-ACR-IO-09, RN-ACR-IO-12 | Un expediente de SSOMA de Medio Ambiente Cerrado | Se comunica el resultado | Se envía a Auditorías un único Resultado vinculado al evento con origen SSOMA y código del evento; Auditorías lo pone a disposición de SSOMA y de su funcionalidad de eficacia |
| CA-ACR-20-16 | RN-ACR-IO-14 | Un expediente cuyo hallazgo sigue abierto en el origen | Se completan todas las acciones y se aprueban sus evidencias | El expediente pasa a Cerrado sin esperar el cierre del hallazgo, del evento ni la conclusión de eficacia |
| CA-ACR-20-17 | RN-ACR-IO-21, RN-ACR-IO-09 | Un expediente de Calidad con la última evidencia aprobada | Se cierra | Se pone a disposición el estado final, la fecha de cierre, el plan completado, los resultados y las evidencias y el verificador y la fecha vigentes, sin declarar eficacia ni cerrar el hallazgo |
| CA-ACR-20-18 | RN-ACR-IO-21 | Un expediente de Calidad cuya designación se modificó en ejecución | Se cierra | El retorno trae el verificador y la fecha modificados |
| CA-ACR-20-19 | RNF-ACR-14 | Un receptor procesa el primer envío, pero ACR agota el tiempo de respuesta y recibe la confirmación recién en el tercer reintento | Se cierra el expediente | El sistema reintenta con esperas de 1, 2 y 4 minutos y la misma identificación del hito, registra el retorno sin duplicar el efecto en el receptor y no muestra mensajes a los usuarios |
| CA-ACR-20-20 | RNF-ACR-14 | Un receptor temporalmente indisponible en todos los intentos | Se cierra el expediente | Tras el quinto reintento, con espera de 16 minutos, queda disponible para soporte un archivo `.txt` con los datos de P-15, sin envío automático; el retorno queda pendiente de reencolado y el expediente sigue Cerrado |
| CA-ACR-20-21 | RNF-ACR-14, RNF-ACR-15 | Un receptor que rechaza el retorno por un dato obligatorio faltante, incompatibilidad con el contrato vigente o falta de permisos | Se cierra el expediente | No hay reintentos automáticos; ACR genera el `.txt` para consulta restringida, sin credenciales, adjuntos ni el contenido completo del envío. El retorno queda pendiente de reencolado y el expediente sigue Cerrado |
| CA-ACR-20-22 | RNF-ACR-26 | Un retorno pendiente de reencolado | Soporte lo reencola y el origen responde | Se registra el retorno y el expediente no cambia |
| CA-ACR-20-23 | RNF-ACR-14, RNF-ACR-27 | Una falla del retorno al cerrarse el expediente | El evaluador que aprobó la última evidencia mira la pantalla | No ve un mensaje de error y el expediente aparece Cerrado |
| CA-ACR-20-24 | RNF-ACR-14, RN-ACR-IO-21 | La comunicación de aprobación a Calidad se interrumpe o se rechaza por falta de permisos | El coordinador aprueba el plan | La aprobación se mantiene y el expediente queda En ejecución. La interrupción se reintenta con la misma identificación; el rechazo no se reintenta y genera el reporte de P-15 sin envío automático. El coordinador no ve un mensaje de error |

### CU-ACR-21 · Consultar el historial e imprimir el formato

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-21-01 | RN-ACR-27 | Un expediente con eventos del 03/12 al 10/12 | Se abre el Historial | Se listan del 10/12 al 03/12 con etiqueta, nombre, fecha y comentario |
| CA-ACR-21-02 | RN-ACR-27 | Cualquier perfil | Busca una operación para editar un evento | No existe |
| CA-ACR-21-03 | RN-ACR-28 | Un usuario sin acceso al expediente | Intenta imprimir | No se imprime |
| CA-ACR-21-04 | RN-ACR-27 | Un expediente con datos de avería registrados | Se imprime | La hoja incluye los datos de avería |

### CU-ACR-22 · Vista en espejo

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-22-01 | RN-ACR-IO-11 | Un hallazgo propio de Auditorías con plan aprobado, dos evidencias de la misma acción con versiones enviadas de igual número y otra evidencia En preparación | Auditorías consulta por la referencia | Recibe todas las versiones enviadas con sus decisiones local y corporativa asociadas a su evidencia y número de versión, sin incluir la evidencia En preparación, archivos ni referencias al Repositorio Digital. Conserva los demás datos del espejo, sin verificador ni fecha de eficacia de ACR |
| CA-ACR-22-02 | RN-ACR-IO-11 | Una referencia sin expediente | El origen consulta | Recibe que no existe un ACR para esa referencia |
| CA-ACR-22-03 | RN-ACR-IO-05 | Una consulta del origen | El módulo responde | No devuelve datos propios del origen que el módulo no conserva |
| CA-ACR-22-04 | RN-ACR-IO-11, RN-ACR-IO-12 | Un expediente de SIGTASA SSOMA con el plan aprobado, reprogramaciones y evidencias evaluadas | Auditorías consulta en nombre de SSOMA con el origen funcional y el código del evento | Recibe para SSOMA código, responsable, estado, causas, plan, avance, cumplimiento y resumen de evidencias sin archivos; no recibe reprogramaciones, evaluaciones detalladas, fechas efectivas de cumplimiento ni designación de eficacia. El expediente no cambia |
| CA-ACR-22-05 | RN-ACR-IO-11 | Un expediente de SIGTASA SSOMA aún sin el plan aprobado | Auditorías consulta en nombre de SSOMA por el código del evento | SSOMA recibe por Auditorías el estado y la lista de causas raíz vacía |
| CA-ACR-22-07 | RN-ACR-IO-11, RN-ACR-IO-12 | Un expediente SSOMA vinculado a un hallazgo de Auditorías | Auditorías consulta mediante la integración | Obtiene los datos del expediente vinculado para SSOMA; esto no concede al Coordinador ACR de Auditorías acceso de gestión sobre el expediente |
| CA-ACR-22-06 | RN-ACR-IO-11, RN-ACR-IO-21 | Un expediente de Calidad En ejecución con reprogramaciones aprobadas y una evidencia subsanada | Calidad consulta por la referencia del hallazgo | Recibe estado, causas, acciones con responsables y fechas original y vigente, reprogramaciones aprobadas, todas las versiones enviadas con sus decisiones asociadas a su evidencia y número de versión y sin archivos, fechas efectivas de cumplimiento, avance, adherencia y el verificador y la fecha vigentes |
| CA-ACR-22-08 | RN-ACR-IO-11 | Un expediente vinculado a SHO | SHO consulta antes de asignar, con el plan aprobado y después del cierre | Antes de asignar recibe código, estado y fecha límite de presentación, sin controles; tras aprobar recibe también responsable, controles con su código, fecha compromiso vigente y progreso, y causas raíz aprobadas si se incluyen; al cierre recibe también resultado y fecha de cierre. En ninguna etapa recibe evidencias ni archivos ni se modifica el expediente |
| CA-ACR-22-09 | RNF-ACR-15 | Un origen autorizado con un expediente vinculado | El origen consulta primero conforme al contrato vigente sin indicar una versión y después con una consulta incompatible | ACR devuelve la vista autorizada en la primera consulta y solo el motivo del rechazo en la segunda. El expediente se conserva sin cambios |

### Reglas transversales

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-ACR-RT-01 | RT-05 | Un usuario con perfil sin permiso sobre el expediente | Llama directamente al servicio de aprobar | El servidor rechaza sin cambios aunque el botón estuviera oculto |
| CA-ACR-RT-02 | RT-03 | Una fecha guardada en UTC | Se muestra en pantalla | Se muestra en la hora de Lima |
| CA-ACR-RT-03 | RT-06 | Cualquier expediente | Se intenta modificar el historial | No existe operación para modificarlo |
