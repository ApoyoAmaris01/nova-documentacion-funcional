#### CU-ACR-16 · Subsanar una evidencia observada

- **Actor:** Responsable de acción.
- **Dominio:** BC02.
- **Pantallas:** P05 Evidencias, P02 Mis pendientes, M05 Subsanar evidencia, M06 Detalle de evidencia.
- **Reglas:** RN-ACR-SA-04, RN-ACR-SA-11, RN-ACR-SA-12, RN-ACR-SA-28.
- **Precondiciones:** la evidencia está Observada, la acción es del actor y el expediente está En ejecución.
- **Flujo principal:**
  1. El actor pulsa "Subsanar" (o "Subsanar evidencia" en Mis pendientes).
  2. El sistema muestra el diálogo "Subsanar evidencia" con el comentario de la última observación, la descripción actual y el campo Archivo corregido (obligatorio).
  3. El actor ajusta la descripción, adjunta el archivo y pulsa "Enviar nueva versión".
  4. El sistema crea la versión siguiente, conserva las anteriores y la envía al primer nivel de revisión.
  5. El sistema registra "Evidencia subsanada y reenviada" e informa "Nueva versión enviada a revisión <nivel>".
- **Flujos alternativos:** FA-01 Ver detalle. El actor consulta las versiones y las observaciones antes de subsanar.
- **Flujos de excepción:**
  - FE-01 Sin archivo corregido. El sistema muestra "Selecciona un archivo y verifica la regla de revisión del origen." y no envía.
  - FE-02 Evidencia que no está Observada. El botón "Subsanar" no se muestra.
  - FE-03 Archivo corregido que supera el tamaño o tiene un formato no permitido. El sistema muestra "El archivo «<nombre>» supera el tamaño máximo de <P-04> MB." o "El archivo «<nombre>» tiene un formato no permitido. Formatos permitidos: <P-06>.", no crea la versión y la evidencia sigue Observada.
- **Postcondiciones:** la evidencia tiene una versión nueva Pendiente de revisión; las versiones anteriores permanecen consultables.
- **Entidades involucradas:** Evidencia, Versión de evidencia, Decisión sobre la evidencia, Evento del historial.

#### CU-ACR-17 · Solicitar la reprogramación de una acción

- **Actor:** Responsable de acción.
- **Dominio:** BC02.
- **Pantallas:** P04 Plan de acción, P02 Mis pendientes, M10 Solicitar reprogramación.
- **Reglas:** RN-ACR-SA-13, RN-ACR-SA-28.
- **Precondiciones:** el expediente está En ejecución y la acción del actor no está Completada.
- **Flujo principal:**
  1. El actor pulsa "Solicitar reprogramación" en la fila de la acción.
  2. El sistema muestra el diálogo "Solicitar reprogramación" con el compromiso vigente y los campos Fecha propuesta (posterior a la vigente), Motivo / sustento y Archivo de sustento (opcional).
  3. El actor completa los campos y pulsa "Enviar solicitud".
  4. El sistema registra la solicitud pendiente, el historial "Reprogramación solicitada" e informa "Solicitud enviada al coordinador".
  5. El sistema muestra "Reprogramación solicitada" bajo el plazo de la acción y avisa al Coordinador ACR del origen.
- **Flujos alternativos:** FA-01 Solicitud ya pendiente. El actor pulsa "Solicitar reprogramación" y el sistema muestra "Solicitud en revisión" con el motivo registrado.
- **Flujos de excepción:**
  - FE-01 Fecha no posterior o sustento vacío. El sistema muestra "Indica una fecha posterior y el sustento." y no registra.
  - FE-02 Acción completada o expediente no En ejecución. El botón no se muestra.
  - FE-03 Archivo de sustento que supera el tamaño o tiene un formato no permitido. El sistema muestra "El archivo «<nombre>» supera el tamaño máximo de <P-04> MB." o "El archivo «<nombre>» tiene un formato no permitido. Formatos permitidos: <P-06>." y no registra la solicitud.
- **Postcondiciones:** la acción tiene una solicitud pendiente y la fecha vigente no cambia.
- **Entidades involucradas:** Reprogramación, Acción, Evento del historial.

#### CU-ACR-18 · Evaluar una reprogramación

- **Actor:** Coordinador ACR de origen.
- **Dominio:** BC02.
- **Pantallas:** P04 Plan de acción, M11 Evaluar reprogramación.
- **Reglas:** RN-ACR-SA-14, RN-ACR-SA-15, RN-ACR-IO-15, RN-ACR-25.
- **Precondiciones:** la acción tiene una solicitud pendiente, no está Completada y el expediente está En ejecución; el actor no es el solicitante.
- **Flujo principal:**
  1. El actor pulsa "Evaluar reprogramación" en la fila de la acción.
  2. El sistema muestra "Evaluar reprogramación" con la acción, el motivo, el archivo de sustento, el solicitante, la fecha vigente y la fecha propuesta.
  3. El actor elige la decisión (Aprobar o Rechazar), la nueva fecha si aprueba y el comentario de la decisión (obligatorio).
  4. El actor pulsa "Registrar decisión".
  5. El sistema conserva la fecha original, actualiza la fecha vigente si aprobó, guarda la decisión en el historial de reprogramaciones y registra "Reprogramación aprobada" o "Reprogramación rechazada" con el cambio de fechas.
  6. El sistema informa "Decisión registrada".
- **Flujos alternativos:**
  - FA-01 Aprobar con una fecha distinta de la propuesta. El actor modifica la nueva fecha antes de registrar.
  - FA-02 Fecha posterior a la de eficacia en Calidad. El Coordinador ACR de Calidad ajusta antes la designación con CU-ACR-09 y vuelve a evaluar; el ajuste no modifica las fechas compromiso.
  - FA-03 SIGTASA Auditorías. Al aprobar, ACR exige una fecha posterior al compromiso vigente y aplica las demás validaciones comunes. No solicita, consulta ni aplica una fecha de eficacia de Auditorías (RN-ACR-SA-14).
- **Flujos de excepción:**
  - FE-01 El solicitante también es coordinador. Puede consultar la solicitud, pero no ve "Evaluar reprogramación". Si intenta abrir o registrar la evaluación por otra vía, el servidor rechaza la operación con "No puedes evaluar tu propia solicitud.", sin mostrar el diálogo ni modificar la solicitud.
  - FE-02 Comentario vacío. El sistema muestra "Registra el sustento de la decisión.".
  - FE-03 Nueva fecha no posterior a la vigente. El sistema muestra "Indica una nueva fecha posterior a la vigente.".
  - FE-04 Nueva fecha mayor que la fecha de eficacia (SIGTASA Calidad). El sistema muestra "La fecha no puede superar la fecha de eficacia vigente. Modifica primero la programación de eficacia si corresponde.".
- **Postcondiciones:** la solicitud queda approved o rejected; la fecha original se conserva; el indicador de retraso usa la fecha vigente.
- **Entidades involucradas:** Reprogramación, Acción, Programación de eficacia, Evento del historial.

#### CU-ACR-19 · Consultar el seguimiento del plan

- **Actor:** Coordinador ACR de origen, Coordinador ACR global, Responsable del ACR, Responsable de acción, Coordinador evaluador.
- **Dominio:** BC02.
- **Pantallas:** P04 Plan de acción.
- **Reglas:** RN-ACR-SA-01, RN-ACR-SA-02, RN-ACR-SA-16, RN-ACR-SA-17, RN-ACR-SA-18, RN-ACR-SA-19, RN-ACR-SA-20, RN-ACR-IO-17.
- **Precondiciones:** el actor puede ver el expediente y el plan está aprobado.
- **Flujo principal:**
  1. El actor abre la pestaña "Plan de acción".
  2. El sistema muestra cuatro tarjetas: Avance del plan, Adherencia al plan, Pendientes vencidas y Retraso acumulado, con el corte del día en hora de Lima.
  3. El sistema muestra la tabla del plan con N.º de causa, Acción, Plazo acción, Tipo de acción, Responsable, Fecha de inicio, Fecha compromiso (con la fecha original si cambió), Estado acción, Tipo de control (SHO o cuando exista), Cumplimiento de plazo y Acceso.
  4. El sistema muestra, bajo cada plazo, la fecha de cumplimiento, los días de retraso solo si son mayores que 0 y la marca "Reprogramación solicitada" cuando corresponde. La tarjeta Retraso acumulado muestra la suma de esos retrasos, el mayor retraso y el número de acciones con retraso (RN-ACR-SA-20).
  5. El actor pulsa "Ver evidencias" para abrir la pestaña Evidencias filtrada por la acción. El Responsable de acción ve todas las acciones del plan y los indicadores del plan completo, pero el botón "Ver evidencias" aparece solo en las filas de sus acciones (RN-ACR-28).
- **Flujos alternativos:**
  - FA-01 Plan sin aprobar. El sistema no muestra tarjetas ni plazos; el progreso es "Plan por aprobar".
  - FA-03 Responsable de acción. El sistema muestra todas las acciones del plan en solo lectura y las opciones de operación solo en las filas de las acciones que tiene asignadas.
  - FA-02 Retorno al origen simulado. En SIGTASA Auditorías se muestra "Retorno a SIGTASA Auditorías · Simulación"; en SIGTASA Calidad, "Retorno a SIGTASA Calidad · Simulación"; en SHO, "Controles vinculados en Registro de Controles de SHO · integración simulada".
- **Flujos de excepción:**
  - FE-01 Responsable de acción sin acciones en el expediente. El sistema no le muestra el expediente.
  - FE-02 Sin acciones exigibles. La tarjeta Adherencia muestra "No aplica" y "Sin acciones exigibles al corte".
  - FE-03 Acción exigible vencida y no completada. Cuenta como no cumplida: la tarjeta Adherencia muestra el porcentaje con esa acción en el denominador.
- **Postcondiciones:** ninguna modificación.
- **Entidades involucradas:** Acción, Evidencia, Reprogramación, Expediente ACR.

### Dominio BC01 y BC03 · Casos de sistema

#### CU-ACR-20 · Cerrar el expediente y retornar el resultado al origen

- **Actor:** Sistema (disparado por la aprobación de la última evidencia pendiente).
- **Dominio:** BC01, BC02 y BC03.
- **Pantallas:** ninguna; el resultado se ve en P03 Detalle del ACR y en P06 Historial.
- **Reglas:** RN-ACR-26, RN-ACR-SA-25, RN-ACR-IO-08, RN-ACR-IO-09, RN-ACR-IO-10, RN-ACR-IO-14, RN-ACR-IO-15, RN-ACR-IO-16, RN-ACR-IO-21.
- **Precondiciones:** el expediente está En ejecución y se aprobó una evidencia en el último nivel.
- **Flujo principal:**
  1. El sistema deja la acción Completada cuando todas sus evidencias están Aprobadas.
  2. El sistema comprueba si todas las acciones están Completadas y si existe al menos una.
  3. El sistema pasa el expediente a Cerrado, registra la fecha de cierre y el historial "ACR cerrado automáticamente" con el comentario "Evidencias requeridas aprobadas. Resultado disponible para que el origen continúe cuando corresponda." (para SHO: "Evidencias requeridas aprobadas. Resultado disponible para el seguimiento de origen.").
  4. El sistema genera el retorno al origen según su tipo y registra el historial correspondiente: "PAC completado · Retorno al origen simulado" (Auditorías), "Plan completado · Retorno a Calidad simulado" (Calidad) o "Resultado de cierre disponible para SHO · Simulación" (SHO).
  5. El sistema muestra el aviso de cierre en el detalle del expediente.
- **Flujos alternativos:**
  - FA-01 Quedan acciones pendientes. El sistema mantiene el expediente En ejecución y el avance refleja el porcentaje alcanzado.
  - FA-02 SIGTASA Auditorías. El aviso indica que Auditorías habilita en su funcionalidad de verificación de eficacia la designación del verificador, la fecha y el envío de la evaluación, que la conclusión es única por PAC y que el cierre del ACR no declara eficaz el hallazgo.
  - FA-03 SIGTASA SSOMA. El sistema envía a SIGTASA Auditorías un único retorno Resultado vinculado al evento, conservando SIGTASA SSOMA como origen y la referencia del evento. Auditorías lo pone a disposición de SIGTASA SSOMA y, para Medio Ambiente, lo utiliza en su funcionalidad de verificación de eficacia. El cierre del evento lo hace SIGTASA SSOMA.
  - FA-04 SIGTASA Calidad. El retorno trae el estado final, la fecha de cierre, el plan completado, los resultados y las evidencias, y el verificador y la fecha de eficacia vigentes. Calidad continúa con la verificación de eficacia por acción; el cierre no es una conclusión de eficacia ni cierra el hallazgo, y el módulo no modifica la designación.
- **Flujos de excepción:**
  - FE-01 Falla transitoria del retorno: tiempo de respuesta agotado, conexión interrumpida o receptor temporalmente indisponible. El sistema conserva el expediente Cerrado y reintenta con la misma identificación del hito hasta 5 veces, con esperas de 1, 2, 4, 8 y 16 minutos (P-13, P-14). Si recibe la confirmación, registra el retorno y su historial sin duplicar el efecto en el receptor. No muestra ningún mensaje a los usuarios.
  - FE-02 Falla permanente o reintentos agotados. El sistema no reintenta automáticamente un rechazo que requiere corregir los datos, la versión del contrato o los permisos. Si el fallo es permanente o se agotan los reintentos, genera el reporte de P-15 para consulta restringida de soporte, sin envío automático, conserva el expediente Cerrado y deja el retorno pendiente de reencolado manual tras atender la causa (RNF-ACR-26). Ningún perfil del módulo ve un mensaje de error.
- **Postcondiciones:** el expediente está Cerrado y no admite cambios; el origen tiene el resultado disponible para continuar con su verificación de eficacia.
- **Entidades involucradas:** Expediente ACR, Acción, Retorno al origen, Evento del historial.

#### CU-ACR-21 · Consultar el historial e imprimir el formato

- **Actor:** Cualquier perfil con acceso al expediente.
- **Dominio:** BC01.
- **Pantallas:** P06 Historial, P07 Impresión del formato ACR.
- **Reglas:** RN-ACR-27, RN-ACR-28.
- **Precondiciones:** el actor puede ver el expediente.
- **Flujo principal:**
  1. El actor abre la pestaña "Historial".
  2. El sistema muestra la línea de tiempo del expediente, del hecho más reciente al más antiguo, con etiqueta, nombre, fecha y comentario.
  3. El actor pulsa "Imprimir formato".
  4. El sistema genera la hoja de impresión con el código y el título, el Formato ACR (con el mapa en forma de tabla Porqué · Descripción · Explica a) y el plan de acción, y abre el diálogo de impresión.
- **Flujos alternativos:** FA-01 Datos de avería. Si el expediente tiene datos de avería registrados, la impresión los incluye.
- **Flujos de excepción:** FE-01 Expediente no visible. El sistema no imprime.
- **Postcondiciones:** ninguna modificación.
- **Entidades involucradas:** Evento del historial, Expediente ACR, Análisis del problema, Acción.

#### CU-ACR-22 · Consultar el ACR desde el sistema de origen (vista en espejo)

- **Actor:** Sistema de origen.
- **Dominio:** BC03.
- **Pantallas:** ninguna en el módulo; es una consulta conceptual del origen.
- **Reglas:** RN-ACR-IO-05, RN-ACR-IO-11, RN-ACR-IO-12, RN-ACR-IO-21, RNF-ACR-15.
- **Precondiciones:** el expediente fue derivado por ese origen o por SIGTASA Auditorías en nombre de SIGTASA SSOMA según RN-ACR-IO-12.
- **Flujo principal:**
  1. El origen consulta por la pareja sistema de origen y referencia de origen. Para SSOMA, SIGTASA Auditorías consulta con SIGTASA SSOMA y el código del evento.
  2. El sistema devuelve los datos del expediente vinculado según el origen funcional y el estado (Anexo A.3). Para SHO aplica la vista de controles y plazo, sin evidencias ni archivos. Para Calidad, Auditorías y SSOMA aplica el alcance básico, con resumen de evidencias sin archivos desde la aprobación. Para Calidad y Auditorías incluye las reprogramaciones aprobadas, los resultados de las evaluaciones local y corporativa y las fechas efectivas de cumplimiento; solo Calidad consulta el verificador y la fecha de eficacia vigentes (RN-ACR-IO-21).
  3. El origen muestra esos datos en su propio sistema sin duplicar la gestión. Para SSOMA, Auditorías pone los datos a disposición de SSOMA; los casos ambientales completados quedan disponibles para la funcionalidad de verificación de eficacia de Auditorías.
- **Flujos alternativos:** FA-01 El origen consulta un expediente Cerrado y recibe también el resultado de cierre.
- **Flujos de excepción:**
  - FE-01 Referencia sin expediente vinculado. El sistema devuelve que no existe un ACR para esa referencia.
  - FE-02 Consulta incompatible con el contrato vigente. ACR informa al emisor el motivo, sin devolver datos del expediente ni modificarlo. No exige un campo de versión (RNF-ACR-15).
- **Postcondiciones:** ninguna modificación.
- **Entidades involucradas:** Expediente ACR, Causa raíz, Acción, Evidencia, Retorno al origen.

## 5.2 Diagramas de flujo

Los diagramas de contexto de los casos entre dominios están en el capítulo 4. Los siguientes representan las decisiones de los casos de usuario con más ramas.

### CU-ACR-06 · Conectar porqués en el mapa

```mermaid
flowchart TD
  A([Actor conecta dos porqués]) --> B{¿Son el mismo porqué?}
  B -- Sí --> X1([Selecciona otro porqué.])
  B -- No --> C{¿La conexión ya existe?}
  C -- Sí --> X2([La conexión ya existe.])
  C -- No --> D{¿Forma un ciclo?}
  D -- Sí --> X3([Esta conexión formaría un ciclo causal.])
  D -- No --> E{¿La causa de origen tiene acción vinculada?}
  E -- Sí --> X4([Retira o reasigna la acción vinculada.])
  E -- No --> F[Crea la conexión]
  F --> G{¿El nivel destino es posterior al del origen?}
  G -- No --> H[Reubica el destino y conserva sus conexiones]
  G -- Sí --> I
  H --> I[Actualiza causas raíz terminales]
  I --> J([Guarda el análisis])
```

### CU-ACR-10 · Enviar la propuesta

```mermaid
flowchart TD
  A([Actor pulsa Enviar propuesta]) --> B{¿Hay cambios sin guardar?}
  B -- Sí --> X1([Aviso: Cambios sin guardar])
  B -- No --> C{¿5W+1H, mapa, causas y acciones completos?}
  C -- No --> X2([Aviso: Completar la propuesta])
  C -- Sí --> F[Confirma el envío]
  F --> G[Registra fecha de envío]
  G --> H[Estado Pendiente de aprobación]
  H --> I([Avisa a coordinadores habilitados según RN-ACR-24])
```

### CU-ACR-11 · Revisar la propuesta

```mermaid
flowchart TD
  A([Coordinador abre la propuesta]) --> B{¿Es su propio análisis?}
  B -- Sí --> X1([No puedes aprobar tu propio análisis.])
  B -- No --> B2{¿Habilitado según RN-ACR-24 y propuesta pendiente?}
  B2 -- No --> X5([Rechaza la operación])
  B2 -- Sí --> C{¿Aprueba?}
  C -- No --> D{¿Escribió el motivo?}
  D -- No --> X2([Escribe el motivo de devolución.])
  D -- Sí --> E[Estado Observado; avisa al responsable]
  C -- Sí --> F{¿Sigue Pendiente de aprobación?}
  F -- No --> X3([La propuesta ya fue procesada.])
  F -- Sí --> F2{¿Origen Calidad?}
  F2 -- Sí --> F3{¿Verificador y fecha de eficacia válidos?}
  F3 -- No --> X4([Aviso: Completar programación de eficacia; no se aprueba])
  F3 -- Sí --> G[Estado En ejecución; guarda la designación; fija fechas originales]
  F2 -- No --> G
  G --> H{¿Origen SHO?}
  H -- Sí --> I[Genera un control por acción]
  H -- No --> J
  I --> J([Avisa a los responsables de acción; en Calidad pone a disposición el plan aprobado])
```

### CU-ACR-15 · Revisar una evidencia

```mermaid
flowchart TD
  A([Evaluador abre la evidencia]) --> B{¿Aprueba?}
  B -- No --> C{¿Escribió el motivo?}
  C -- No --> X1([Escribe el motivo de la observación.])
  C -- Sí --> D[Evidencia Observada; vuelve al responsable]
  B -- Sí --> E{¿Es el último nivel?}
  E -- No --> F[Pasa al nivel siguiente]
  E -- Sí --> G[Evidencia Aprobada]
  G --> H{¿Todas las evidencias de la acción aprobadas?}
  H -- No --> Z([Fin])
  H -- Sí --> I[Acción Completada]
  I --> J{¿Todas las acciones completas?}
  J -- No --> Z
  J -- Sí --> K[Expediente Cerrado y retorno al origen]
```

### CU-ACR-17 y CU-ACR-18 · Reprogramar una acción

```mermaid
flowchart TD
  A([Responsable de acción solicita reprogramación]) --> B{¿Fecha posterior y sustento?}
  B -- No --> X1([Indica una fecha posterior y el sustento.])
  B -- Sí --> C[Registra solicitud pendiente y avisa al coordinador]
  C --> D{¿El coordinador es el solicitante?}
  D -- Sí --> X2([El servidor rechaza el intento: No puedes evaluar tu propia solicitud.])
  D -- No --> E{¿Aprueba?}
  E -- No --> F[Rechaza con comentario; fecha vigente sin cambio]
  E -- Sí --> G{¿Origen Calidad y nueva fecha supera la eficacia?}
  G -- Sí --> X3([La fecha no puede superar la fecha de eficacia vigente.])
  G -- No --> H[Actualiza fecha vigente; conserva la original]
```
