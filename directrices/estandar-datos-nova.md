---
inclusion: always
---

# Lineamientos de modelado y estandarización de datos — NOVA

Versión 1.1 | Referencia: SIGTASA Calidad, con los acuerdos del administrador de base de datos (DBA) del 04/12/2026 | 02/12/2026

> **Precedencia.** Donde este documento y la sección 13 (acuerdos del DBA) difieren, rige la sección 13. Las secciones 4 a 7 ya están alineadas con ella; las diferencias que se conservan de Calidad se indican como tales.

## 1. Propósito y aplicación

Estas instrucciones orientan al agente en el análisis, diseño, revisión y construcción del modelo de datos de cada iniciativa NOVA. Son una guía de trabajo derivada de Calidad, no una nueva directriz corporativa aprobada ni un sustituto de las reglas del negocio de cada aplicativo. Aplicar durante el diseño lógico, la elaboración del DER y DBML, la preparación del diccionario y la revisión de la implementación. No copiar las entidades de Calidad a otro sistema sin justificar su existencia.

Fuentes de referencia: `SIGTASA_Calidad_Modelo_Unificado_V2.dbml` (contenido actualizado del estándar de auditoría) y `SIGTASA_Calidad_Documento_Funcional_V1.docx`, capítulos 2, 3, 6 y 7. El segundo, sección 6.2.1, confirma los nombres, tipos y presencia de metadatos. Ante un conflicto con un contrato físico o una instrucción vigente del proyecto destino, documentar la discrepancia y solicitar una decisión; no combinar convenciones por cuenta propia.

## 2. Procedimiento previo al modelado

- Revisar minutas, transcripciones, compromisos, reglas, interfaces, casos de uso y modelo existente, cuando estén disponibles. Distinguir AS IS observado de TO BE propuesto.
- Identificar actores, acciones, datos de entrada/salida, objetos de negocio, estados, dependencias, persistencia, versiones y evidencias. No inferir una entidad solo por un botón o una pantalla.
- Para cada entidad registrar finalidad, fuente funcional, responsabilidad del BC, ciclo de vida y razón de cada relación. Distinguir una necesidad del negocio de la descomposición técnica elegida para representarla.
- Antes de modificar un modelo existente, inventariar tablas, atributos, tipos, PK, FK, UQ, IX, CK, relaciones y referencias externas. Exponer diferencias, impactos y propuesta; aplicar únicamente los cambios aprobados. Conservar la versión previa.
- Si una fuente no está disponible, declarar la limitación. No afirmar que se ha contrastado el AS IS ni preparar una migración basada en supuestos.

## 3. Bounded Contexts y entidades

- Delimitar BC por responsabilidad de negocio, no por menú, pantalla o número de tablas. Identificar lenguaje ubicuo y dependencias entre contextos.
- Mantener un modelo unificado. Una tabla que reaparece en distintas zonas del diagrama es la misma entidad, no una segunda definición ni una segunda tabla física.
- Colocar catálogos y configuraciones en la zona que consume o mantiene su información; identificar recursos comunes de forma explícita.
- Separar datos operativos actuales, relaciones de configuración, decisiones históricas, versiones y recursos externos cuando tengan ciclos de vida diferentes.
- Evitar duplicar información calculable o proveniente de un maestro. Conservar instantáneas cuando la interpretación histórica exija datos de una versión o decisión específica.
- Documentar cardinalidades, obligatoriedad y restricciones de cada relación. No presumir que los BC requieren bases físicas separadas.

## 4. Nomenclatura

### 4.1 Tablas

Usar nombres lógicos en español, en plural, minúsculas y `snake_case`. Los nombres deben describir el concepto persistido. En Calidad se utiliza la siguiente clasificación:

| Prefijo | Uso en la referencia | Ejemplo real de Calidad |
|---|---|---|
| `ms_` (o `m_`) | Maestras y registros principales o de detalle del negocio | `ms_auditorias`, `ms_resultados_requisitos` |
| `cat_` | Catálogos y valores controlados | `cat_normas_versiones`, `cat_tipos_acciones_calidad` |
| `config_` | Relaciones de configuración, asociación y aplicabilidad | `config_equipos_auditorias`, `config_ambitos_estados_flujos` |
| `h_` (o `hs_`) | Históricos, hechos, decisiones, envíos, revisiones e instantáneas | `h_evaluaciones_auditorias`, `h_revisiones_planes` |

El largo del prefijo se elige una vez por tipo y se mantiene en todo el modelo: todas las maestras con `m_` o todas con `ms_`, y todas las históricas con `h_` o todas con `hs_`. Las dos elecciones son independientes (`ms_` con `h_` es la combinación de Seguridad y de la mayoría de módulos NOVA). No se mezclan `m_` y `ms_`, ni `h_` y `hs_`, en un mismo modelo. En un modelo existente se sigue el prefijo que ya usa. Los nombres físicos externos pueden diferir del alias lógico y deben preservarse en su origen.

### 4.2 Atributos y claves de negocio

- Usar `snake_case`, nombres descriptivos y sin abreviaturas ambiguas. Mantener una denominación para un mismo concepto.
- Usar `id` como identificador de la tabla cuando corresponda al patrón del modelo; separar `codigo` de negocio del identificador interno.
- Indicadores booleanos: usar `bit` y nombre que exprese la condición (por ejemplo, `es_informe_emitido`). Aplicar prefijos `es_`, `tiene_` o `ind_` según sentido cuando corresponda; no usar un indicador para sustituir un estado complejo.
- FK de negocio (acuerdo DBA 04/12/2026): nombre de la tabla referenciada en singular, sin su prefijo, + `_id`, como `auditoria_id`, `reserva_id` o `estado_id`; no `ms_auditorias_id` ni `cat_estados_id`. Cuando haya varias relaciones con el mismo destino, añadir un calificador que distinga la función y conservar la referencia reconocible.
- Excepción: actores de auditoría técnica conservan `creado_por`, `actualizado_por`, `autorizado_por` y `eliminado_por`.
- Nombres específicos: evitar `fecha`, `tipo`, `texto`, `clave`, `version` u `operacion`; usar nombres que digan qué son (`fecha_reserva`, `tipo_reaccion`).
- Otros objetos: vistas `vw_`, procedimientos `usp_` y funciones `ufn_`; los procedimientos y funciones empiezan por un verbo (`usp_obtener_reservas`).
- Las FK de Calidad con nombre completo de tabla (`ms_auditorias_id`) son una diferencia conocida con esta convención; se registra en el Anexo B del módulo que la encuentre y la decide el DBA.

## 5. Tipos de datos y nulabilidad

| Tipo de SQL Server | Aplicación |
|---|---|
| `bigint` | Actores de auditoría (tipo de `seguridad.ms_usuario.id`), tablas `h_` de alto volumen y referencias lógicas cuyo dueño usa `bigint`. |
| `smallint` | Identificadores de catálogos propios; usar el mismo tipo en FK. |
| `int` | Identificadores de maestras, configuración y `h_` de volumen moderado, y otros enteros según necesidad. |
| `bit` | Indicadores verdaderos/falsos. |
| `date` | Fechas sin componente horario. |
| `datetime2(3)` | Marcas de tiempo propias de auditoría y eventos que requieran fecha y hora. |
| `varchar(n)` / `nvarchar(n)` | Códigos y textos, con longitud justificada y compatibilidad con el origen. |
| `nvarchar(max)` | Texto libre de extensión no acotada, cuando la necesidad funcional lo justifique. |
| `decimal(p,s)` | Pesos, calificaciones y cantidades con precisión definida; validar escala y redondeo. |

La referencia al usuario lleva el tipo de la PK de `seguridad.ms_usuario`, hoy `BIGINT` (acuerdo DBA 04/12/2026). La proyección de Calidad usa `INT`; esa diferencia se registra y la decide el DBA. Si Seguridad cambia el tipo, se actualizan en una sola decisión todas las referencias. No sustituir identificadores externos por nombres de usuario o correos.

Definir `NOT NULL` cuando el dato sea requerido desde la creación. Si solo se exige al presentar, aprobar o finalizar, admitir nulo en borrador cuando corresponda y establecer la validación de transición. Una condición funcional no equivale automáticamente a una columna físicamente no nula. Los tamaños propuestos, las escalas, los valores predeterminados y las políticas de tiempo se validan con el equipo técnico y el negocio; no inventar fórmulas.

## 6. Metadatos de auditoría

### 6.1 Bloque común de tablas propias y configuración compartida

Mantener los nombres exactos y el orden lógico actor/fecha. Estos metadatos son independientes de las fechas y actores propios del hecho de negocio.

| Atributo | Tipo | Nulo | Valor predeterminado / comportamiento |
|---|---|---|---|
| `creado_por` | `bigint` | No | Referencia lógica a `seguridad.ms_usuario.id`; actor real. |
| `creado_el` | `datetime2(3)` | No | `DEFAULT SYSUTCDATETIME()` (UTC). |
| `actualizado_por` | `bigint` | Sí | Referencia lógica; nulo hasta modificación real. |
| `actualizado_el` | `datetime2(3)` | Sí | Nulo hasta modificación real. |

La creación se registra una sola vez. La actualización se informa con su actor y fecha juntos. No poblar la actualización al crear ni inventar usuarios para completar el metadato. El actor de operaciones automáticas es una cuenta de servicio (sección 13.5). Todas las fechas con hora se guardan en UTC.

### 6.2 Autorización y eliminación condicionales

| Operación | Actor | Momento | Nulabilidad |
|---|---|---|---|
| Autorización | `autorizado_por bigint` | `autorizado_el datetime2(3)` | Ambos nulos hasta autorizar |
| Eliminación | `eliminado_por bigint` | `eliminado_el datetime2(3)` | Ambos nulos hasta la eliminación permitida |

Incorporar estos pares únicamente si la entidad admite esa operación. En Calidad la autorización se aplica a auditorías, ACR y evidencias; la eliminación lógica a auditorías, hallazgos, evidencias, grupos de correo e integrantes de grupos. Son ejemplos de aplicabilidad, no reglas universales del nuevo negocio. No usar `fecha_autorizo` ni `autorizado_en` como reemplazo: la sección 6.2.1 y el DBML de referencia utilizan `autorizado_el`.

Cada par se llena completo o queda vacío, y se declara con un `check` nombrado `CK_<tabla>_<par>`. No usar `autorizado_por NOT NULL` copiando al creador. Ejemplo ilustrativo:

```sql
CHECK (
  (actualizado_por IS NULL AND actualizado_el IS NULL)
  OR (actualizado_por IS NOT NULL AND actualizado_el IS NOT NULL)
)
```

No presentar esta expresión como una CK ya materializada en todas las tablas de Calidad. Verificar su existencia y nombre al preparar el DDL.

### 6.3 Históricos y referencias externas

- Las tablas `h_` de solo inserción llevan únicamente `creado_por` y `creado_el` (acuerdo DBA 04/12/2026). Calidad conserva los cuatro campos comunes en sus 18 tablas `h_`; esa diferencia se registra y la decide el DBA. Sin autorizaciones o eliminaciones genéricas.
- Una tabla histórica conserva hechos/decisiones anteriores. La existencia de `actualizado_por` y `actualizado_el` no habilita reescribir una revisión presentada, decisión confirmada o comunicación emitida. Implementar la inmutabilidad según su ciclo de vida.
- No confundir un historial de hechos con una relación que se cierra por vigencia. Conservar las asignaciones anteriores y permitir solo las modificaciones sustentadas.
- Los recursos externos mantienen sus metadatos de origen. No añadirles campos de auditoría de Calidad ni desplegarlos desde un consumidor.

## 7. Claves, restricciones e índices

- Declarar PK para cada tabla propia. Definir generación del identificador en el diseño de implementación, sin asumir que el DBML implica `IDENTITY`.
- Las FK deben apuntar a claves existentes, tener tipos compatibles y representar relaciones válidas. Una FK compuesta puede asegurar que dos referencias pertenecen al mismo objeto de negocio.
- Usar UQ para códigos o combinaciones que no puedan repetirse. Usar IX para consultas justificadas. Un IX no sustituye una regla de unicidad.
- Nombrar explícitamente PK, FK, UQ, IX y CK: `PK_<tabla>`, `FK_<tabla_hija>_<tabla_padre>`, `UQ_<tabla>_<columna>`, `IX_<tabla>_<columna>`, `CK_<tabla>_<columna>`. Toda FK lleva un índice. Diferenciar relaciones repetidas al mismo destino; revisar longitud y colisiones en SQL Server.
- Validar fechas de inicio/fin, límites de valores y pares de campos. Documentar restricciones entre filas, transiciones, no traslape y unicidades filtradas; indicar si corresponden a DDL, aplicación o control transaccional.
- No introducir borrado en cascada sin sustento. La eliminación lógica conserva la información relacionada.
- Verificar exportación SQL: la prueba registrada en Calidad omitió nombres PK y tradujo UQ a índices únicos. No utilizar el SQL exportado directamente como script definitivo. Revisar y declarar PK/UQ explícitas y verificar FK, IX, CK y acciones referenciales.

Ejemplo adaptado del patrón de asociación del modelo, con la nomenclatura de Calidad (solo ilustrativo; en módulos nuevos las FK siguen la sección 4.2):

```dbml
Table config_auditorias_normas {
  id bigint [not null]
  ms_auditorias_id bigint [not null]
  cat_normas_versiones_id smallint [not null]
  creado_por bigint [not null]
  creado_el datetime2(3) [not null, default: `SYSUTCDATETIME()`]
  actualizado_por bigint [null]
  actualizado_el datetime2(3) [null]
  indexes {
    id [pk, name: 'PK_config_auditorias_normas']
    (ms_auditorias_id, cat_normas_versiones_id) [unique, name: 'UQ_config_auditorias_normas_ms_auditorias_id_cat_normas_versiones_id']
  }
}
Ref FK_config_auditorias_normas_ms_auditorias: config_auditorias_normas.ms_auditorias_id > ms_auditorias.id
```

El ejemplo omite atributos y relaciones reales que no son relevantes para ilustrar la convención. No utilizarlo como tabla completa ni como migración.

## 8. Estados, vigencias e historia

- Separar estado técnico (por ejemplo, activo/inactivo) de evaluación, ejecución, aprobación, eficacia u otros estados de negocio. No reutilizar el catálogo técnico como catálogo de flujo.
- En Calidad `cat_estados_flujos_calidad` contiene estados funcionales y `config_ambitos_estados_flujos` delimita su aplicabilidad. FK compuestas de ámbito y estado, UQ por ámbito/código y CK de ámbito fijo en el consumidor evitan asociaciones inválidas. Aplicar el patrón cuando el nuevo negocio requiera el mismo control; no copiar códigos/ámbitos de Calidad.
- Definir para cada estado su significado, evento de entrada, transiciones permitidas, actor, restricciones y efectos. El catálogo por sí solo no valida transiciones.
- Para asignaciones con vigencia: conservar historial, interpretar el fin nulo según la regla definida y evitar traslapes incompatibles. Verificar unicidad vigente independientemente de índices de consulta.
- Conservar las versiones utilizadas para evaluar un registro, los integrantes de cada revisión y la evidencia de decisiones/emisiones. No reconstruir información histórica usando valores actuales.
- La baja lógica, suspensión, cierre y desactivación son operaciones distintas. Modelar la que corresponda; no inventar una baja universal ni reactivar un registro sin regla.

## 9. Seguridad, maestros y recursos compartidos

- Consumir los perfiles efectivos y el usuario desde NOVA Seguridad. No crear credenciales, roles, perfiles o catálogos corporativos duplicados para resolver una necesidad local.
- Diferenciar autorización de Seguridad, alcance organizacional y responsabilidad asignada al registro. Las tres se validan según la operación y sus reglas.
- Identificar recursos propios, configuración compartida y proyecciones externas (REF / por homologar). Para cada externo indicar propietario, fuente, identificador, atributos consumidos, tipo, obligatoriedad, vigencia y contrato pendiente.
- En Calidad `config_usuarios_unidades_operativas` es compartida con Auditorías; no se despliegan dos copias. Los maestros corporativos y de Averías son referencias candidatas a homologar; no asumir equivalencia por nombre.
- No convertir una relación lógica externa en FK física entre bases o un servicio en integración en línea sin contrato. No generar DDL de tablas externas desde el aplicativo consumidor.
- Para archivos y comunicaciones distinguir recurso, asociación al objeto, envío y destinatarios históricos. Definir almacenamiento, recuperación y servicios de correo mediante los contratos correspondientes; no inventar rutas, credenciales o APIs.

## 10. Entregables y trazabilidad

Generar y mantener alineados:

1. DER editable (Draw.io), organizado por BC y recursos comunes; la misma entidad puede proyectarse en varias vistas sin duplicarse.
2. DBML unificado con atributos, tipos, restricciones, relaciones y notas de negocio. Es un artefacto de diseño, no DDL listo para despliegue.
3. Diccionario de datos (capítulo 6 del documento funcional): índice por BC, tabla, naturaleza, propósito, atributos, tipo, longitud/precisión, nulabilidad, generación/default, PK/FK/UQ/IX/CK y condiciones funcionales. Consolidar los metadatos comunes y señalar excepciones.
4. Contexto de entidades por BC para Desarrollo y DBA: qué representa, por qué existe, ciclo de vida, dependencias y origen funcional; separar decisiones de diseño y pendientes.
5. Matriz de revisión: tabla, elemento, regla, valor actual, esperado, resultado (Conforme/No conforme/No aplica/Por validar), propuesta e impacto.

No cambiar atributos, relaciones, nombres o alcance de una versión aprobada sin registrar el motivo. Si la solicitud es una corrección acotada, modificar solo lo afectado y verificar impactos en el resto de los artefactos.

## 11. Control antes de construir o entregar

- [ ] Cada entidad y relación tiene propósito funcional o técnico sustentado.
- [ ] Tablas en plural, nombres `snake_case`, clasificación y FK coherentes con la base Calidad.
- [ ] PK/FK compatibles; UQ e IX diferenciados y nombrados; CK/controles de aplicación definidos.
- [ ] Metadatos propios correctos, autorización/eliminación condicionales y recursos externos intactos.
- [ ] Nulabilidad funcional distinguida de la física, incluyendo borradores y transiciones.
- [ ] Estados, vigencias, inmutabilidad y conservación de versiones verificados.
- [ ] Contratos externos, tipos y límites sin validar identificados; no se despliegan maestros ajenos.
- [ ] Draw.io, DBML y diccionario equivalentes en definiciones y relaciones.
- [ ] Pruebas de integridad y escenarios negativos derivados de RN; no declarar pruebas ejecutadas sin evidencia.
- [ ] Revisión de DDL, migración y despliegue separada del modelo lógico, con aprobación del responsable técnico.

## 12. Aplicación en AI-DLC (adaptación de trabajo, no regla de Calidad)

En Inception, identificar datos, actores, objetos de negocio y preguntas pendientes. En Construction, diseñar por unidad aprobada, presentar el modelo y las restricciones antes de generar persistencia o migraciones, y verificar que los escenarios de prueba protejan las invariantes. En Operations, entregar contratos y cambios aprobados con evidencias; no autorizar despliegues por la mera existencia de un DBML. El flujo AI-DLC instalado y las aprobaciones humanas siguen gobernando las fases.

## 13. Acuerdos del DBA (04/12/2026)
Fuente: guía de la API del modelo de datos de drawDB, sección 9, y acuerdos del DBA vigentes. Son obligatorios en los modelos de SIGTASA y rigen sobre las secciones anteriores si hay diferencia.

### 13.1 Esquemas y nombres
- Un esquema por módulo, con el nombre del módulo en español, `snake_case`, sin prefijo ni versión (`seguridad`, `configuraciones`). Las tablas se escriben `esquema.tabla`. El DBA confirma el esquema de un módulo nuevo; el documento lo propone y lo lista en el Anexo B.
- Nombres en español, `snake_case`, minúsculas, sin tildes, espacios ni palabras reservadas de SQL.
- PK: `id`. Booleanos con `es_`, `tiene_` o `ind_`.

### 13.2 Lista de valores: `check` o tabla `cat_`
- `check`: la lista es cerrada y corta, sus valores no tienen atributos propios y solo cambia con un despliegue porque el código depende de cada valor. Valores en mayúsculas, sin tildes ni espacios (`EN_PROCESO`).
- Tabla `cat_`: si cada valor tiene atributos (nombre visible, descripción, orden, estado), se muestra en pantallas o reportes, lo usan varias tablas, o un administrador puede agregar valores sin desplegar. Lleva `id` fijo sin `IDENTITY`, o una columna `codigo` con `UQ`.
- Si los usuarios agregan valores mientras operan, la lista es una maestra (`ms_`) con auditoría.
- En caso de duda, si el funcional muestra el valor al usuario, `cat_`.
- Las reglas del funcional (dominios, rangos, obligatorios condicionales, `fecha_fin >= fecha_inicio`) van como `check`. La unicidad condicional (asignación vigente, no eliminados) va como índice único filtrado.

### 13.3 Tipo de las claves
- El tipo entero de la PK se elige por las filas que tendrá la tabla en toda su vida (filas por año por años de retención, con margen de 10): `SMALLINT` (hasta 32 767) para `cat_`; `INT` (hasta 2 147 483 647) para `ms_`, `config_` y `h_` de volumen moderado; `BIGINT` para `h_` de alto volumen (trazabilidad, eventos, bitácoras, integraciones).
- Las FK llevan exactamente el tipo de la PK que referencian. `TINYINT` no se usa en PK. Si hay duda en una `h_`, `BIGINT`.
- El `comment` de la tabla documenta el volumen estimado que justifica el tipo.
- Las PK `UNIQUEIDENTIFIER` se generan secuenciales o se dejan `NONCLUSTERED`.

### 13.4 Referencias a otros módulos
- Son referencias lógicas documentadas en el `comment`, sin FK física hacia tablas de otro módulo.
- Una referencia lleva el tipo de la PK del módulo dueño, aunque no haya FK. Hoy son `BIGINT`: el usuario (`seguridad.ms_usuario.id`) y las unidades de negocio, centros operativos, ubicaciones técnicas y equipos (`configuraciones.cat_*`).
- Si el maestro no tiene dueño publicado (cargos, sedes fuera de Configuraciones): no se copia la tabla, se usa `INT` provisional, el `comment` dice "tipo pendiente de MDM" y se reporta.

### 13.5 Procesos automáticos
El actor de jobs, integraciones y sincronizaciones es una cuenta de servicio registrada en `seguridad.ms_usuario` (tipo de cuenta de servicio, sin `persona_id`), una por proceso o microservicio. No se usa `NULL`, `0`, `-1` ni un texto como `'SISTEMA'`. Mientras Seguridad no publique esas cuentas, el `comment` de la tabla indica qué proceso la escribe y se reporta como pendiente con Seguridad.

### 13.6 Datos sensibles y tipos
- Los datos personales y sensibles (DNI, salud, contenido privado) se marcan en el `comment` y se cifran con AES-256 o se enmascaran (Ley 29733). El DNI no es clave ni referencia de usuario.
- No se guardan URL firmadas, tokens ni credenciales en columnas; las contraseñas solo como hash BCrypt o Argon2.
- `BIT` para booleanos, `NVARCHAR` para texto que escribe el usuario, `NVARCHAR(MAX)` solo si se justifica, nunca `TEXT`; ninguna columna `VARCHAR` sin tamaño. El mismo dato lleva el mismo tipo en todas las tablas.
