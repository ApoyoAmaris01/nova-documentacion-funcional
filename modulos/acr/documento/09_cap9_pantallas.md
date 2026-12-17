# 9. Mockups y wireframes

El prototipo HTML V14 de `fuentes/` es la referencia de interfaz. Las figuras de este capítulo se capturaron en su copia editable, `documento/mockups/Modulo_ACR_V14_Release_Final.html`, seleccionando los perfiles y estados indicados. Muestran datos de demostración con nombres de usuario anonimizados; los adjuntos se representan por su nombre. Las reglas, avisos y condiciones de habilitación aplicables son los que especifica el documento. [HTML V14] [ESTÁNDAR FUNCIONAL NOVA §10]

## 9.1 Inventario de pantallas por rol

### Estructura general de la interfaz

| Zona | Contenido |
|---|---|
| Enlace de salto | "Ir al contenido" |
| Menú lateral NOVA | Marca NOVA con "Ecosistema de aplicaciones"; grupo GESTIÓN DE CASOS con los accesos "Bandeja de ACR" y "Mis pendientes"; al pie "Guía de presentación" y la etiqueta ENTORNO DE DEMOSTRACIÓN |
| Barra superior | Botón de colapso del menú, texto "Módulo ACR", indicador de notificaciones, selector "Simular perfil", nombre y avatar de la persona |
| Contenido | Pantalla activa |
| Diálogo | Contenedor modal de los formularios y confirmaciones |
| Aviso breve | Mensaje de estado de operación, visible 4 segundos y anunciado a lectores de pantalla |

### Pantallas

| ID | Pantalla | Rol que la usa | Casos de uso |
|---|---|---|---|
| P01 | Bandeja de ACR (Mis ACR para el Responsable del ACR) | Todos los perfiles | CU-ACR-02, CU-ACR-03 |
| P02 | Mis pendientes (Evidencias por revisar para el Coordinador evaluador) | Responsable de acción, Responsable del ACR, Coordinador evaluador | CU-ACR-12 |
| P03 | Detalle del ACR, pestaña Formato ACR | Todos los perfiles con acceso | CU-ACR-04, CU-ACR-05, CU-ACR-06, CU-ACR-07, CU-ACR-10, CU-ACR-11 |
| P04 | Detalle del ACR, pestaña Plan de acción | Todos los perfiles con acceso | CU-ACR-08, CU-ACR-09, CU-ACR-17, CU-ACR-18, CU-ACR-19 |
| P05 | Detalle del ACR, pestaña Evidencias | Todos los perfiles con acceso | CU-ACR-13, CU-ACR-14, CU-ACR-15, CU-ACR-16 |
| P06 | Detalle del ACR, pestaña Historial | Todos los perfiles con acceso | CU-ACR-21 |
| P07 | Impresión del formato ACR | Todos los perfiles con acceso | CU-ACR-21 |

### Diálogos

| ID | Diálogo | Casos de uso |
|---|---|---|
| M01 | Asignar ACR o Reasignar responsable | CU-ACR-04 |
| M02 | Cargar evidencia | CU-ACR-13 |
| M03 | Revisar evidencia · <nivel> | CU-ACR-15 |
| M04 | Observar evidencia | CU-ACR-15 |
| M05 | Subsanar evidencia | CU-ACR-16 |
| M06 | Detalle de evidencia | CU-ACR-15, CU-ACR-16 |
| M07 | Revisar y aprobar propuesta | CU-ACR-11 |
| M08 | Devolver propuesta | CU-ACR-11 |
| M09 | Agregar acción al plan o Editar acción | CU-ACR-08 |
| M10 | Solicitar reprogramación | CU-ACR-17 |
| M11 | Evaluar reprogramación | CU-ACR-18 |
| M12 | Modificar designación de eficacia; la designación inicial forma parte de M07 | CU-ACR-09, CU-ACR-11 |
| M13 | Notificaciones pendientes | CU-ACR-12 |
| M14 | Confirmaciones: Enviar propuesta, Enviar evidencia, Retirar acción, Solicitud en revisión y avisos de completar | CU-ACR-08, CU-ACR-10, CU-ACR-14, CU-ACR-17 |
| M15 | Guía de presentación por perfil · V14 (solo prototipo) | No forma parte de la funcionalidad de producción |
| M16 | Simular registro formal de hallazgo en SIGTASA Auditorías (solo prototipo) | No forma parte de la funcionalidad de producción |

## 9.2 Índice de pantallas del prototipo

Cada pantalla se abre en el prototipo con el perfil que se indica.

| Pantalla | Cómo abrirla en el prototipo |
|---|---|
| P01 | Seleccionar cualquier perfil; es la pantalla de inicio |
| P02 | Menú lateral "Mis pendientes", con el perfil Responsable de acción · Almacén o un Coordinador evaluador |
| P03 | Abrir un caso desde la bandeja con "Ver ACR" o "Elaborar ACR" |
| P04 | Abrir un caso y la pestaña "Plan de acción" |
| P05 | Abrir un caso aprobado y la pestaña "Evidencias" |
| P06 | Abrir un caso y la pestaña "Historial" |
| M01 a M14 | Se abren desde las acciones de las pantallas anteriores con el perfil que corresponda |

## 9.3 Especificación de cada pantalla

### P01 · Bandeja de ACR

![Figura 9.1. Bandeja de ACR: tarjetas de estado, filtros y primer resultado para el coordinador global.](capturas/09-p01-bandeja.png)

Los expedientes se muestran por fecha de gatillado, del más reciente al más antiguo. En una misma fecha se ordenan por consecutivo numérico ACR de mayor a menor. El Excel conserva ese orden y reúne todas las páginas del resultado filtrado (RN-ACR-33 y RN-ACR-SA-24).

- **Objetivo:** consultar los casos del ámbito del perfil y atender el siguiente paso del flujo.
- **Actor:** todos los perfiles.
- **Acceso:** menú Gestión de casos, "Bandeja de ACR"; título "Mis ACR" para el Responsable del ACR. El subtítulo es "Consulta los casos de tu ámbito y atiende el siguiente paso del flujo." y, para el Coordinador ACR global, "Consulta consolidada de los orígenes. Alcance operativo global por validar.".
- **Zona de resumen:** línea de perfil "<nombre> · <perfil>" y cuatro tarjetas pulsables que filtran por estado: Pendientes de asignación para el Coordinador ACR (o Mis pendientes para los demás perfiles), Pendientes de aprobación, En ejecución y Cerrados.
- **Formulario Buscar casos:**

| Campo | Tipo | Obligatorio | Origen de datos | Edición |
|---|---|---|---|---|
| Buscar ACR | Marcador "Código, asunto u origen". Busca en el código ACR, el título del expediente y la referencia de origen; no en el nombre del sistema (RN-ACR-33) | No | Usuario | Editable |
| Sistema de origen | Lista (Todos los autorizados y los orígenes permitidos al perfil) | No | Catálogo | Editable |
| Estado | Lista (Todos los estados, Mis pendientes y los seis estados) | No | Catálogo | Editable |
| Responsable del ACR | Lista (Todos los responsables, Sin asignar y los responsables) | No | Directorio | Editable |
| Enfoque | Lista (Todos, Calidad, Medio Ambiente, Seguridad y Salud, Sin enfoque informado) | No | Catálogo y expediente | Editable |
| Unidad operativa | Lista de unidades de expedientes visibles; la presentación conserva el nombre registrado en el expediente | No | Expediente | Editable |
| Área responsable | Lista de áreas de expedientes visibles, acotada por Unidad operativa | No | Expediente | Editable |
| Período de gatillado | Fecha Desde / Hasta (dd/mm/aaaa, extremos inclusivos) | No | Expediente | Editable |
| Cumplimiento del plazo de presentación | Lista (Todos y los cinco estados de RN-ACR-20) | No | Vista de bandeja | Editable |

- **Acciones:** "Limpiar filtros", "Buscar" y "Exportar a Excel" (deshabilitado si no hay casos; una hoja con 23 columnas según RN-ACR-SA-24). El usuario puede configurar qué filtros muestra, consultar y retirar criterios activos y restablecer la distribución predeterminada según RN-ACR-33. La distribución visual sigue UX-08.2 a UX-08.6; la personalización de filtros es una decisión funcional D-47.
- **Tabla Casos registrados:** columnas ID ACR (con Gatillado, Vence y estado del plazo), Caso de origen (título y referencia), Sistema de origen, Enfoque, Área responsable (con unidad), Responsable del ACR, Estado (con progreso del plan), Avance, Adherencia y Acceso. Adherencia muestra el mismo valor que el Plan de acción según RN-ACR-SA-19. El botón de acceso dice Asignar, Revisar propuesta, Elaborar ACR o Ver ACR.
- **Personalización de columnas:** botón "Columnas" con contador; selector con visibilidad, orden, una columna fija a elección, Aplicar y Restablecer; alternativas accesibles al arrastre, cabeceras y celdas alineadas. Acceso al detalle permanece disponible (UX-08.13 y UX-09.1 a UX-09.10). El orden de datos y el archivo Excel no cambian por personalizar la tabla.
- **Paginación:** "Mostrar 5 u 8 de N casos", "Mostrando a–b de N casos", botones Anterior, números y Siguiente.
- **Estados vacíos:** "Aún no hay casos" y "No encontramos casos".
- **Pie:** "Datos ficticios para la validación por perfil · Actualizado el <fecha y hora>".

### P02 · Mis pendientes y Evidencias por revisar

- **Objetivo:** atender las acciones asignadas o las evidencias del nivel de revisión.
- **Actor:** Responsable de acción, Responsable del ACR, Coordinador evaluador. El Coordinador ACR de origen y el global no tienen esta pantalla; sus pendientes están en la bandeja P01.
- **Contenido:** tres contadores informativos por perfil (RN-ACR-SA-23; literales en el Anexo D), independientes de los filtros de la tabla; filtros Origen y Mostrar (En seguimiento, Completadas, Todas las acciones; no aplica al evaluador); tabla con Acción o control, Expediente, Origen, Fecha compromiso, Cumplimiento de plazo, Seguimiento y Acceso.
- **Acciones por fila:** botón principal según el progreso de la acción (Pendiente de evidencia, Cargar evidencia con envío directo; Evidencia observada, Subsanar evidencia; Pendiente de envío, En revisión y Completada, Ver seguimiento; evaluador, Revisar evidencia), Solicitar reprogramación (solo si el actor puede gestionar la acción) y Ver ACR (siempre). Las acciones de planes sin aprobar no se listan.
- **Acceso a subsanación:** "Subsanar evidencia" abre M05 si hay una sola evidencia Observada de la acción. Si hay varias, abre P05 filtrada por esa acción y el estado Observada, sin elegir una fila.
- **Estado vacío:** "Sin resultados para esta vista".

![Figura 9.2. Mis pendientes del responsable de acción: accesos para cargar y subsanar una evidencia.](capturas/09-p02-pendientes.png)

![Figura 9.3. Evidencias por revisar: relación de sustentos para el evaluador local.](capturas/09-p02-revision.png)

### P03 · Detalle del ACR, pestaña Formato ACR

![Figura 9.4. Formato ACR: cabecera del expediente, pestañas y contexto de integración.](capturas/09-p03-formato.png)

- **Objetivo:** elaborar y consultar el análisis del problema.
- **Actor:** Responsable del ACR (edición), los demás perfiles (consulta).
- **Cabecera:** título del caso; código ACR, sistema de origen y referencia; estado, progreso y marca Vencido; botones de control (Asignar ACR, Revisar propuesta, Reasignar responsable, Cargar ejemplo de análisis, Enviar propuesta o Reenviar propuesta) e "Imprimir formato". Avisos: "Motivo de devolución" y "Gestión del ACR finalizada · Retorno al origen simulado".
- **Pestañas:** Formato ACR, Plan de acción, Evidencias e Historial.
- **Guardado de documentos:** informa si la carga está pendiente de confirmación o si falla (Anexo D). Los adjuntos nuevos no se muestran como guardados antes de confirmarse toda la carga.
- **Paneles del Formato ACR (FTO-117):**

| Panel | Contenido | Condiciones |
|---|---|---|
| Contexto de integración · Datos comunes | Sistema de origen, Registro de origen, Clasificación de origen, Unidad operativa, Área responsable, Reportante, Fecha de gatillado, Responsable del ACR, Primera asignación, Última asignación, Plazo de presentación, Fecha límite del ACR, Primer envío de propuesta, Cumplimiento del plazo | Solo lectura |
| Información | Título del problema, Aprobación del plan, Problema informado por el origen, Tema, Zona, Fecha de inicio del análisis, Equipo / máquina, Código SAP del equipo, Otra pérdida · ¿Cuál?, Integrantes del análisis, Ceros y pérdidas (Cero defectos, Cero accidentes, Cero averías) y Datos de avería (sección opcional, contraída mientras no tiene información) | Editable para el responsable en En elaboración u Observado |
| 5W + 1H · Complementar el problema | Seis preguntas, botón "Generar descripción desde 5W + 1H", Descripción del problema (fenómeno) y Acciones inmediatas. El botón genera un borrador editable y pide confirmación si reemplaza texto (RN-ACR-06) | Ídem |
| Análisis del problema · Mapa de causas / 5 porqués | Editor de nodos con leyenda de niveles y campo de nivel por caja, botones "+ Primer porqué" y "Ampliar mapa", conectores arrastrables | Ídem |
| Causas y medidas para cero fallas | Tabla N.º, Causas y las cinco medidas | Ídem |
| Complementos metodológicos | Documentación complementaria opcional | Ídem |
| Información complementaria · SHO | Efecto (opcional) | Solo SHO |

- **Acciones:** Guardar análisis, Enviar propuesta, Imprimir formato.
- **Mensajes:** ver el Anexo D.

![Figura 9.5. Formato ACR: mapa con el problema, los porqués conectados y la causa raíz.](capturas/09-p03-mapa.png)

### P04 · Detalle del ACR, pestaña Plan de acción

![Figura 9.6. Plan de acción: indicadores al corte y seguimiento de una acción.](capturas/09-p04-plan.png)

- **Objetivo:** registrar el plan y dar seguimiento a sus acciones.
- **Tarjetas de seguimiento:** Avance del plan, Adherencia al plan, Pendientes vencidas y Retraso acumulado, con la nota del corte y las definiciones. En Cerrado, la nota de adherencia y el recuento usan el plan aprobado completo (RN-ACR-SA-19); en expedientes abiertos se conserva la referencia al corte.
- **Tabla del plan:** N.º de causa, Acción, Plazo acción, Tipo de acción, Responsable, Fecha de inicio, Fecha compromiso (y Original si cambió), Estado acción (y progreso), Tipo de control (SHO o cuando exista), Cumplimiento de plazo y Acceso.
- **Acciones por fila:** Editar acción, Retirar (solo el responsable del ACR antes de aprobar), Solicitar reprogramación (responsable de la acción), Evaluar reprogramación (coordinador), Ver evidencias. El Responsable de acción ve todas las filas del plan en solo lectura y los botones Ver evidencias y Solicitar reprogramación solo en sus propias acciones.
- **Botón de panel:** Agregar acción.
- **Avisos por origen:** Retorno a SIGTASA Auditorías · Simulación; Retorno a SIGTASA Calidad · Simulación; Controles vinculados en Registro de Controles de SHO · integración simulada.
- **Panel Programación de verificación de eficacia (solo SIGTASA Calidad):** Verificador de eficacia, Fecha de eficacia, Último compromiso del plan, Estado de la designación y la acción Modificar designación, que solo ve el Coordinador ACR de Calidad con el expediente En ejecución. El estado se calcula según RN-ACR-25 y usa los literales del Anexo D. En otros estados o perfiles el panel muestra solo la información; no indica el resultado de la verificación de eficacia ni la recepción del retorno.

### P05 · Detalle del ACR, pestaña Evidencias

![Figura 9.7. Evidencias por acción: filtro, versiones, estados y nivel de revisión.](capturas/09-p05-evidencias.png)

- **Objetivo:** cargar, enviar, subsanar y revisar evidencias.
- **Contenido:** aviso según el estado ("El coordinador aprueba el plan para habilitar la ejecución y la carga de evidencias." o "El sustento queda asociado al control en SHO. Revisión de Higiene Ocupacional simulada."), subtítulo según el perfil, lista Acción del plan, tabla con Evidencia (título y archivo), Acción del plan, Versión, Estado, Nivel actual y Acceso, y el botón Cargar evidencia.
- **Acciones por fila:** Ver detalle, Enviar, Subsanar, Revisar.
- **Acceso desde Mis pendientes con varias observadas:** la tabla muestra solo las evidencias Observadas de la acción seleccionada. El responsable elige la fila con "Subsanar".
- **Estado vacío:** "Aún no hay evidencias".
- **Nota sobre SHO:** el aviso "Revisión de Higiene Ocupacional simulada." es del prototipo y se refiere al vínculo del control con SHO; la revisión de evidencias funciona en el módulo con sus reglas y estados.

### P06 · Detalle del ACR, pestaña Historial

- **Contenido:** línea de tiempo con etiqueta, nombre, fecha y comentario, del hecho más reciente al más antiguo.

![Figura 9.8. Historial: hechos del expediente ordenados del más reciente al más antiguo.](capturas/09-p06-historial.png)

### P07 · Impresión del formato ACR

- **Contenido:** hoja con el código y el título, el Formato ACR en modo impresión (mapa como tabla Porqué, Descripción y Explica a), el plan de acción y el Anexo cuando aplica.

## 9.4 Especificación de los diálogos

| Diálogo | Campos | Botones | Condición de habilitación |
|---|---|---|---|
| M01 Asignar ACR o Reasignar responsable | Responsable del ACR (obligatorio) | Cancelar, Asignar ACR | Coordinador ACR del origen; estado Pendiente de asignación, En elaboración u Observado. Solo puede seleccionarse a sí mismo si cumple las condiciones de autoasignación de RN-ACR-02 |
| M02 Cargar evidencia | Acción del plan (obligatorio), Descripción de la evidencia (obligatorio, 1000), Archivos de sustento (obligatorio, múltiple hasta el cupo disponible de la acción; RN-ACR-SA-28) y aviso de guardado pendiente o fallido según el resultado (Anexo D) | Cancelar, Guardar evidencia (desde la pestaña Evidencias) o Guardar y enviar a revisión (desde Mis pendientes) | Responsable de acción; expediente En ejecución |
| M03 Revisar evidencia · <nivel> | Estado, acción, versiones con descripción, archivo, fecha y decisiones | Vista previa o descarga según formato (sección 8.4), Cancelar, Observar evidencia, Aprobar evidencia | Evaluador del nivel actual |
| M04 Observar evidencia | Motivo de la observación (obligatorio, 600) | Cancelar, Registrar observación | Evaluador del nivel actual |
| M05 Subsanar evidencia | Descripción de la evidencia (obligatorio), Archivo corregido (obligatorio) | Cancelar, Enviar nueva versión | Responsable de la acción; evidencia Observada |
| M06 Detalle de evidencia | Estado, acción, versiones y decisiones | Cerrar | Cualquier perfil con acceso |
| M07 Revisar y aprobar propuesta | Botón Devolver propuesta; en SIGTASA Calidad, Verificador de eficacia y Fecha de eficacia, obligatorios para aprobar y no para devolver | Cancelar, Aprobar y habilitar ejecución | Coordinador ACR; estado Pendiente de aprobación |
| M08 Devolver propuesta | Motivo de la observación (obligatorio, 600) | Cancelar, Devolver propuesta | Coordinador ACR |
| M09 Agregar acción al plan o Editar acción | Acción (220), Número de causa, Plazo de acción, Tipo de acción, Responsable, Fecha compromiso (Fecha de ejecución en SHO), Fecha de inicio (obligatoria solo en SHO), Estado de la acción (solo lectura), Tipo de control (solo SHO) | Cancelar, Guardar acción | Responsable del ACR; En elaboración u Observado; el compromiso no puede ser anterior al inicio informado (RN-ACR-16) |
| M10 Solicitar reprogramación | Fecha propuesta, Motivo / sustento, Archivo de sustento (opcional) | Cancelar, Enviar solicitud | Responsable de la acción; expediente En ejecución |
| M11 Evaluar reprogramación | Acción, Motivo, Archivo de sustento si existe, Solicitante, Fecha vigente, Fecha propuesta, Decisión (Aprobar o Rechazar), Nueva fecha, Comentario de decisión | Vista previa o descarga si hay adjunto (sección 8.4), Cancelar, Registrar decisión | Coordinador ACR habilitado, distinto del solicitante |
| M12 Modificar designación de eficacia | Verificador de eficacia, Fecha de eficacia, Motivo del cambio (obligatorio), Último compromiso | Cancelar, Guardar designación | Coordinador ACR de Calidad; expediente En ejecución |
| M13 Notificaciones pendientes | Lista de avisos con el botón Abrir; destino, filtro y diálogo según el Anexo D | Cerrar | Todos los perfiles; el acceso al destino se valida al abrir |
| M14 Confirmaciones | Mensaje de la acción | Cancelar y botón de confirmación | Según la acción |

![Figura 9.9. M02: carga de evidencia con envío directo desde Mis pendientes.](capturas/09-m02-cargar.png)

![Figura 9.10. M03: revisión local de una versión de evidencia y sus acciones de decisión.](capturas/09-m03-revisar.png)

![Figura 9.11. M05: subsanación con descripción y archivo corregido para una nueva versión.](capturas/09-m05-subsanar.png)

## 9.5 Condiciones de los controles

| Control | Se habilita cuando | Regla |
|---|---|---|
| Asignar ACR | El perfil coordina el origen y el estado es Pendiente de asignación | RN-ACR-02 |
| Reasignar responsable | El perfil coordina el origen y el estado es En elaboración u Observado | RN-ACR-02 |
| Revisar propuesta | El usuario está habilitado según RN-ACR-24 y el estado es Pendiente de aprobación; los demás usuarios con visibilidad acceden en solo lectura | RN-ACR-21, RN-ACR-24 |
| Enviar propuesta o Reenviar propuesta | El perfil es el responsable asignado y el estado es En elaboración u Observado | RN-ACR-04, RN-ACR-19 |
| Guardar análisis | El perfil puede editar el Formato ACR; el 5W + 1H se guarda aunque aún no exista un mapa. Los cinco adjuntos nuevos como máximo se cuentan entre los de validación y complementarios | RN-ACR-04 |
| Agregar acción, Editar acción, Retirar | El perfil puede editar el Formato ACR | RN-ACR-SA-22 |
| Verificador de eficacia y Fecha de eficacia | Solo dentro de M07, para un expediente de SIGTASA Calidad Pendiente de aprobación con acciones, cuando el Coordinador ACR de Calidad está habilitado para aprobar. No hay un botón independiente de designación inicial. | RN-ACR-24, RN-ACR-25 |
| Modificar designación | Solo en el panel del Plan de acción para el Coordinador ACR de Calidad, con el expediente de ese origen En ejecución. Abre M12 y exige motivo del cambio. | RN-ACR-25 |
| Cargar evidencia | El expediente está En ejecución y el perfil tiene una acción no completada | RN-ACR-SA-04 |
| Enviar | La evidencia está En preparación y es del perfil | RN-ACR-SA-06 |
| Subsanar | La evidencia está Observada y es del perfil | RN-ACR-SA-11 |
| Revisar | La evidencia está Pendiente de revisión en el nivel del perfil y la acción no es suya | RN-ACR-SA-09 |
| Solicitar reprogramación | El perfil es el responsable de la acción y la acción no está completada | RN-ACR-SA-13 |
| Evaluar reprogramación | Se muestra si el perfil coordina el origen, el expediente está En ejecución, la acción no está Completada y hay una solicitud pendiente de otra persona. El solicitante no ve el botón aunque tenga perfil de coordinador | RN-ACR-SA-14 |
| Exportar a Excel | La bandeja tiene al menos un caso | RN-ACR-SA-24 |
| Cargar ejemplo de análisis | Solo en casos de demostración del prototipo; no forma parte de la funcionalidad de producción | Sin regla |
