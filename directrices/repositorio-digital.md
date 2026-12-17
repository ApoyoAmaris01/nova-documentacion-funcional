# Repositorio Digital · Ficha funcional común

Esta ficha describe el servicio de almacenamiento de archivos adjuntos que usan los módulos de NOVA. Es transversal: no pertenece a ACR ni a SIGTASA Auditorías. Cada módulo que adjunta archivos define sus propias reglas de formato, tamaño y cupo (D-34), y debe citar esta ficha para el almacenamiento.

Origen de la ficha: sección 8.4 del módulo ACR, trasladada por D-19 y ajustada por D-03 y D-34 de SIGTASA Auditorías. Reglas vigentes: D-76, D-86 y D-89 de ACR, y las decisiones de este documento. [DEF. ANALISTA 16/12/2026]

## 1. Alcance

Todo archivo adjunto de un módulo de NOVA (análisis, evidencia, plan, informe, documento de eficacia) se guarda y se recupera a través del Repositorio Digital. El módulo conserva la relación de negocio con su expediente o con la versión del archivo. El Repositorio no decide permisos, estados ni reglas de negocio; eso corresponde al módulo que lo usa. No se incluyen los enlaces externos registrados como referencia. [DEF. ANALISTA 16/12/2026 · D-76 y D-03]

## 2. Operaciones

| Operación | Qué envía el módulo | Qué debe recibir el módulo | Condición de aceptación |
|---|---|---|---|
| Guardar archivos | Los archivos validados y los metadatos acordados con el Repositorio | Resultado que distinga recepción pendiente, confirmación con identificador recuperable por archivo y fallo definitivo | El módulo distingue recepción de guardado y asocia los archivos solo cuando se confirma la carga completa |
| Recuperar un archivo | El identificador del archivo asociado al expediente o a la versión consultada | El archivo solicitado, o un resultado que permita distinguir una recuperación fallida | El módulo verifica el permiso y la visibilidad antes de pedir el archivo. Un usuario sin acceso no obtiene el archivo ni su referencia técnica |
| Guardar una subsanación o una nueva versión | El archivo corregido para una versión existente | Confirmación e identificador recuperable del archivo corregido | El módulo asocia el archivo confirmado a la nueva versión. El archivo anterior sigue consultable y no se sobrescribe |

## 3. Carga en cola y confirmación (D-86)

Mientras falte una confirmación, el módulo informa que la carga está pendiente de guardado. No presenta los archivos como guardados, no crea registros, no consume cupos y no inicia el flujo de revisión. Solo confirma el guardado cuando el Repositorio ha confirmado todos los archivos y el módulo puede asociarlos juntos sin superar su cupo, incluso ante cargas simultáneas.

Si un archivo falla de forma definitiva, el módulo no registra ninguno de esa carga, conserva sus registros y adjuntos previos, e informa el fallo. Se puede reintentar sin duplicar registros. La conciliación de archivos ya recibidos, el seguimiento del estado y el tratamiento de confirmaciones tardías se homologan en B-71 del módulo ACR, sin presumir que el Repositorio admita borrado. [DEF. ANALISTA 16/12/2026]

## 4. Consulta de archivos

El usuario autorizado puede ver el archivo en el visor del módulo cuando el formato lo permite, o descargarlo. El servidor del módulo vuelve a validar el permiso y la vinculación del archivo con la versión o solicitud en cada acceso. Abrir o descargar un archivo no registra una decisión. Si no hay archivo, no se muestran acciones de archivo. [DEF. ANALISTA 16/12/2026 · D-89 de ACR]

## 5. Seguridad de la información

Solo se admiten adjuntos sin información sensible. El usuario debe verificar el contenido antes de cargarlo, porque no hay detección automática. Los módulos no aplican cifrado adicional por archivo; permanecen vigentes el cifrado en tránsito y los controles de almacenamiento y acceso de NOVA y del Repositorio. Esta regla no cambia el tratamiento de datos personales o sensibles estructurados (B-33 de ACR). [DEF. ANALISTA 16/12/2026 · RN-ACR-SA-29 de ACR]

## 6. Acceso desde la interfaz

La interfaz consume las operaciones del módulo por las rutas que publica el Host de NOVA. No invoca directamente al Repositorio ni recibe credenciales para hacerlo. Los permisos efectivos del Host no sustituyen la validación del servicio del módulo sobre el expediente, la acción y su archivo.

## 7. Puntos pendientes de homologación (B-71)

- Operaciones y campos del contrato, identificador persistente y su tipo.
- Autenticación entre servicios, resultados y errores.
- Límites reales de la interfaz del Repositorio.
- Plazo sin respuesta y momento para reintentar sin duplicar registros.
- Retención y, si aplica, borrado.
- Visores de documento: qué formatos y quién los provee.

Hasta cerrar B-71, esta ficha expresa el intercambio funcional y no un contrato de interfaz publicado. [DEF. ANALISTA 16/12/2026]

## 8. Reglas por módulo

Cada módulo define, en su propio documento, sus formatos permitidos, su tamaño máximo por archivo y su cupo. No se heredan entre módulos. Al momento de esta ficha:

| Módulo | Formatos | Tamaño por archivo | Cupo | Fuente |
|---|---|---|---|---|
| ACR | DOCX, XLSX, PDF, PNG, JPG | 10 MB | 5 evidencias distintas por acción | D-77 y P-04, P-06, P-23 de ACR |
| SIGTASA Auditorías | DOCX, XLSX, PDF, PNG, JPG y PPT | 10 MB | Plan e informe: un archivo. Eficacia: hasta 5 archivos | D-34 y D-35 de SIGTASA Auditorías |
