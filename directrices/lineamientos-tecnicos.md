# Lineamientos técnicos para los documentos funcionales NOVA

Versión 1.1 · 04/12/2026. Reúne los lineamientos técnicos que un documento funcional debe respetar al describir datos, seguridad, integraciones, fechas y requisitos no funcionales. Es una guía para redactar y revisar; no sustituye las decisiones del Arquitecto de software ni del administrador de base de datos, que prevalecen cuando las hay.

## 1. Modelo de datos

- Se sigue `estandar-datos-nova.md`, que incorpora los acuerdos del DBA del 04/12/2026 (sección 13 de ese estándar): nombres en plural y `snake_case`; prefijos `ms_` (o `m_`), `cat_`, `config_` y `h_` (o `hs_`), con un mismo largo de prefijo en todo el modelo; un esquema por módulo; claves foráneas con la tabla referenciada en singular sin prefijo más `_id` (`auditoria_id`); tipo de PK según el volumen (`SMALLINT`, `INT`, `BIGINT`); tipos de SQL Server; auditoría `creado_por` (`BIGINT`), `creado_el` (`DATETIME2(3)`, UTC), `actualizado_por` y `actualizado_el`, con solo `creado_por` y `creado_el` en las `h_` de solo inserción; restricciones nombradas `PK_`, `FK_`, `UQ_`, `IX_` y `CK_`; índice en toda clave foránea; reglas del funcional como `check`.
- Las listas de valores siguen la regla `check` o tabla `cat_` del estándar (13.2). Las referencias a otros módulos llevan el tipo de la PK del dueño. El actor de un proceso automático es una cuenta de servicio de Seguridad.
- Los estados de flujo tienen su propio catálogo, separado del estado técnico activo o inactivo; las transiciones se validan en la aplicación.
- Nada derivable se almacena: los indicadores y descripciones calculables se obtienen con vistas.
- Las referencias a datos de otro sistema son lógicas (por identificador) y no claves foráneas físicas entre bases; se documentan en una tabla de referencias externas con propietario y estado del contrato.
- Nulabilidad funcional y física se distinguen: un dato exigido solo al enviar, aprobar o cerrar puede ser nulo antes y se valida en la transición.
- Si un módulo toma otra convención (por ejemplo la de Calidad o la del documento de Vales), la diferencia se registra en el Anexo B y la decide el administrador de base de datos.

## 2. Seguridad y autorización

Según el Documento Funcional del Módulo de Seguridad NOVA V2 (`referencias/`):

- El acceso funcional se resuelve con la cadena usuario, perfil vigente, rol vigente, permiso vigente, interfaz y acción, considerando exclusiones y excepciones vigentes.
- Un usuario puede tener varias asignaciones de perfil, cada una con su vigencia. Un perfil agrupa roles; un rol agrupa permisos sobre interfaces de un módulo.
- La administración de perfiles la hace un administrador de Seguridad con alcance administrativo sobre el módulo. Un módulo no crea credenciales, perfiles ni roles propios.
- El documento distingue tres niveles: acceso general (perfil), alcance organizacional (origen, gerencia, unidad) y asignación sobre el registro (responsable de un caso).
- La separación de funciones se escribe por persona, no por perfil: nadie aprueba lo que elaboró ni revisa lo que ejecutó.
- Cada operación se valida en el servidor; ocultar un botón no es un control.
- Los permisos se documentan como pares pantalla y acción por rol (capítulo 7).

## 3. Contratos de integración

Para cada intercambio con otro sistema el documento define, a nivel funcional:

| Elemento | Qué se documenta |
|---|---|
| Operación | Nombre, quién la inicia, quién responde |
| Campos | Nombre, tipo funcional, obligatoriedad, descripción y dónde se guarda |
| Identificación e idempotencia | Qué clave identifica el envío y qué pasa ante un reenvío |
| Respuesta | Datos que devuelve en éxito |
| Errores | Cada rechazo con su motivo y su literal; qué hace el emisor |
| Versión | Cómo se versiona y qué es un cambio incompatible |
| Reintentos | Política: reintentos con espera creciente y tope ante fallos transitorios; alerta y reencolado manual ante fallos permanentes; valores en el capítulo 8 |
| Estado | Real, simulado o por construir |

El protocolo, el formato de mensaje, la autenticación entre sistemas y las rutas los define Arquitectura; el documento no los inventa. Si la integración se simula en una versión, se dice qué se simula y qué funciona de verdad.

## 4. Fechas, horas y plazos

- Las marcas de tiempo se guardan en UTC (`datetime2(3)`); las fechas sin hora como `date`.
- Los plazos se calculan y muestran en la hora de la operación (Lima, UTC-5) con un corte diario explícito.
- Cada plazo indica: desde qué hecho corre, si es en días calendario o hábiles, a qué hora vence y si se reinicia o no ante cambios.
- Una fecha compromiso reprogramada conserva la fecha original para no borrar el incumplimiento histórico.

## 5. Requisitos no funcionales

- Cada requisito tiene identificador, valor medible y condición de prueba.
- Los valores sin fuente se adoptan como referencia de diseño, se listan en la tabla de parámetros con su dueño (Líder Técnica, Arquitecto, soporte u Owner) y se registran en el Anexo B.
- Temas mínimos: rendimiento (percentil 95), concurrencia sobre el mismo registro, disponibilidad, seguridad, auditoría y trazabilidad, integraciones y reintentos, archivos (tamaño, cantidad, formatos), usabilidad y accesibilidad según `estandar-ux-nova.md`, escalabilidad.

## 6. Archivos y documentos adjuntos

- Se documenta qué es el recurso, a qué objeto se asocia, quién lo carga, si tiene versiones y qué límites aplica.
- El almacenamiento y su servicio los define Arquitectura; el documento no inventa rutas ni credenciales.

## 7. Prototipos y datos de ejemplo

- Un prototipo es la referencia de literales y comportamiento de interfaz, pero un valor fijo en el código del prototipo no es una regla oficial salvo que una fuente lo confirme.
- Las funciones exclusivas de demostración (cargar ejemplo, simular recepción, restablecer) se marcan como fuera de la funcionalidad de producción.
- Los datos de ejemplo del documento son ficticios.

## 8. Stack de referencia

Cuando el documento menciona tecnología, se limita a lo confirmado por el proyecto. Para el módulo ACR: backend en Python, interfaz en Angular y base de datos Azure SQL. El documento funcional no prescribe diseño técnico más allá del modelo de datos lógico; las decisiones de arquitectura de aplicación viven en el repositorio de desarrollo de cada módulo.
