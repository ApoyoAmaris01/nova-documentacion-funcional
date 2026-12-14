# 6. Modelo de datos

Este capítulo es el modelo lógico propuesto del módulo. Sigue los lineamientos de modelado de datos de NOVA, derivados de SIGTASA Calidad, y lo certifica el administrador de base de datos. No es un script de despliegue. [ESTÁNDAR DATOS NOVA §1, §10]

## Convenciones aplicadas

| Tema | Convención | Fuente |
|---|---|---|
| Motor y esquema | Azure SQL (SQL Server). El módulo usa el esquema `acr`, propuesto por este documento y confirmado por el administrador de base de datos (B-29). Las tablas se escriben `acr.ms_expedientes`; el documento las cita sin esquema. | ACR-FE Q3; ESTÁNDAR DATOS NOVA §13.1; DEF. ANALISTA 04/12/2026 |
| Nombres de tablas | Plural, minúsculas, `snake_case`, con el prefijo de clasificación: `ms_` maestras y registros principales, `cat_` catálogos, `config_` relaciones de configuración, `h_` históricos, decisiones, envíos e instantáneas. El largo del prefijo es único en el modelo (`ms_` y `h_`). El esquema `acr` identifica el módulo, por lo que los nombres de tabla no llevan marca propia. | ESTÁNDAR DATOS NOVA §4.1, §13.1; DEF. ANALISTA 04/12/2026 |
| Nombres de columnas | `snake_case`, descriptivos, sin abreviaturas ambiguas y sin nombres genéricos como `fecha`, `tipo` o `texto`. Booleanos con `bit` y prefijo `es_`, `tiene_` o `ind_`; el prefijo `ind_` no se usa en columnas que no sean booleanas. | ESTÁNDAR DATOS NOVA §4.2, §13 |
| Claves foráneas de negocio | Nombre de la tabla referenciada en singular y sin su prefijo, más `_id`, por ejemplo `expediente_id` y `estado_expediente_id`. Si hay dos relaciones con la misma tabla se añade un calificador, por ejemplo `causa_nodo_efecto_id`. | ESTÁNDAR DATOS NOVA §4.2; acuerdo DBA 04/12/2026 |
| Identificadores | `smallint` en catálogos, con `id` fijo y sin `IDENTITY`; `int` en maestras, configuración y los históricos de volumen moderado; `bigint` en los históricos de eventos, de integración y de evidencias. Las claves foráneas llevan el tipo de la clave que referencian. El volumen que lo justifica está en 6.3. | ESTÁNDAR DATOS NOVA §13.3; DEF. ANALISTA 04/12/2026 |
| Referencias a personas | `bigint`, referencia lógica a `seguridad.ms_usuario.id` de Seguridad NOVA. No es una FK física entre bases. | ESTÁNDAR DATOS NOVA §5, §9, §13.4 |
| Fechas | `date` para fechas sin hora; `datetime2(3)` para marcas de tiempo. Las marcas de tiempo se guardan en UTC y se muestran en la hora de Lima. | ESTÁNDAR DATOS NOVA §5; ACR-FE Q19 |
| Auditoría | Toda tabla propia lleva `creado_por bigint NOT NULL` y `creado_el datetime2(3) NOT NULL DEFAULT SYSUTCDATETIME()`. Las tablas que se modifican llevan además `actualizado_por bigint NULL` y `actualizado_el datetime2(3) NULL`, nulas hasta la primera modificación real. El actor de un proceso automático es una cuenta de servicio de Seguridad (B-31). | ESTÁNDAR DATOS NOVA §6.1, §13.5 |
| Auditoría condicional | El módulo no usa `autorizado_*` porque la aprobación del plan es un hecho de negocio con sus propias columnas, ni `eliminado_*` porque no hay eliminación lógica: los registros del historial no se eliminan y los datos editables se reemplazan antes de la aprobación. | ESTÁNDAR DATOS NOVA §6.2 |
| Restricciones | Nombres explícitos: `PK_<tabla>`, `FK_<tabla_hija>_<tabla_padre>`, `UQ_<tabla>_<columna>`, `IX_<tabla>_<columna>`, `CK_<tabla>_<columna>`. Toda clave foránea lleva un índice. Las reglas de una sola fila se declaran como `check`; las que cruzan filas o tablas se validan en la aplicación. | ESTÁNDAR DATOS NOVA §7, §13 |
| Eliminación | Sin borrado en cascada. | ESTÁNDAR DATOS NOVA §7 |
| Históricos | Las tablas `h_` no se reescriben una vez emitido el hecho que registran. Las de solo inserción llevan dos columnas de auditoría; las tres que cambian de estado (`h_evidencias_versiones`, `h_reprogramaciones` y `h_retornos_origen`) conservan las cuatro (B-35). | ESTÁNDAR DATOS NOVA §6.3 |
| Estados y listas de valores | Cada estado de flujo tiene su catálogo propio, separado del estado técnico activo o inactivo. Las listas con atributos o que se muestran en pantalla son catálogos `cat_`; las cerradas y cortas son restricciones `check` con códigos en mayúsculas. La validación de transiciones se hace en la aplicación. | ESTÁNDAR DATOS NOVA §8, §13.2 |
| Zona horaria | El default `SYSUTCDATETIME()` guarda la marca en UTC; la hora de Lima se calcula al mostrar. | ACR-FE Q19; ESTÁNDAR DATOS NOVA §6.1 |

Diferencia con SIGTASA Calidad y con la guía de Vales: Calidad usa claves foráneas con el nombre completo de la tabla, referencias de usuario `int` y cuatro campos de auditoría en todas las `h_`; este modelo aplica los acuerdos del administrador de base de datos del 04/12/2026. La diferencia está registrada en el Anexo B (B-14).

## 6.1 Diagramas entidad-relación por dominio

Las figuras muestran las tablas con el detalle del diccionario, incluidas las columnas de auditoría que les corresponden. Las relaciones usan pata de gallo y cardinalidades escritas. Los recuadros identificados como referencias remiten a la figura donde se describe la tabla completa.

El expediente pertenece a un origen y a un estado, y puede tener un enfoque. La pareja `origen_id` más `referencia_origen` es única. La programación de eficacia en ACR solo corresponde a SIGTASA Calidad.

### 6.1.1 BC01 · Expediente ACR

![Figura 6.1-01. Núcleo del expediente](diagramas/drawio/06a_acr_der_01.png)

![Figura 6.1-02. Asignaciones, revisión y eventos](diagramas/drawio/06a_acr_der_02.png)

![Figura 6.1-03. Programación de eficacia](diagramas/drawio/06a_acr_der_03.png)

![Figura 6.1-04. Integrantes, mapa de causas y causas raíz](diagramas/drawio/06a_acr_der_04.png)

![Figura 6.1-05. Medidas y documentos del análisis](diagramas/drawio/06a_acr_der_05.png)

### 6.1.2 BC02 · Seguimiento de acciones

![Figura 6.1-06. Acciones y controles SHO](diagramas/drawio/06a_acr_der_06.png)

![Figura 6.1-07. Evidencias, versiones y decisiones](diagramas/drawio/06a_acr_der_07.png)

![Figura 6.1-08. Reprogramación de acciones](diagramas/drawio/06a_acr_der_08.png)

### 6.1.3 BC03 · Integración con orígenes

![Figura 6.1-09. Configuración, recepción y retorno al origen](diagramas/drawio/06a_acr_der_09.png)

## 6.2 Diagrama de clases de las entidades del capítulo 3

```mermaid
classDiagram
  class ExpedienteACR {
    codigo
    enfoque
    estado
    fecha_gatillado
    fecha_limite
    responsable
  }
  class Enfoque
  class Asignacion
  class AnalisisProblema
  class NodoCausa {
    nivel
    texto
  }
  class RelacionCausa
  class CausaRaiz {
    numero
    estado_validacion
  }
  class ProgramacionEficacia
  class Accion {
    plazo
    tipo
    fecha_compromiso
  }
  class ControlSHO
  class Evidencia {
    estado
  }
  class VersionEvidencia
  class DecisionEvidencia
  class Reprogramacion
  class Origen {
    plazo_dias
  }
  class NivelRevisionOrigen
  class CasoRecibido
  class RetornoOrigen
  ExpedienteACR "1" --> "1" AnalisisProblema
  ExpedienteACR "1" --> "N" Asignacion
  ExpedienteACR "1" --> "N" NodoCausa
  NodoCausa "N" --> "N" NodoCausa : RelacionCausa
  NodoCausa "1" --> "0..1" CausaRaiz
  ExpedienteACR "1" --> "0..1" ProgramacionEficacia
  CausaRaiz "1" --> "N" Accion
  ExpedienteACR "1" --> "N" Accion
  Accion "1" --> "0..1" ControlSHO
  Accion "1" --> "N" Evidencia
  Evidencia "1" --> "N" VersionEvidencia
  VersionEvidencia "1" --> "N" DecisionEvidencia
  Accion "1" --> "N" Reprogramacion
  Enfoque "0..1" --> "N" ExpedienteACR
  Origen "1" --> "N" ExpedienteACR
  Origen "1" --> "N" NivelRevisionOrigen
  ExpedienteACR "1" --> "N" CasoRecibido
  ExpedienteACR "1" --> "0..1" RetornoOrigen
```
