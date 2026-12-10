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

Notación: los diagramas usan pata de gallo. `||` significa uno y solo uno, `o|` cero o uno, `|{` uno o muchos y `o{` cero o muchos.

### 6.1.1 BC01 Expediente ACR, figura (a): núcleo del expediente

```mermaid
erDiagram
  cat_origenes ||--o{ ms_expedientes : "origina N expedientes"
  cat_enfoques o|--o{ ms_expedientes : "clasifica N expedientes"
  cat_estados_expediente ||--o{ ms_expedientes : "clasifica N expedientes"
  ms_expedientes ||--|| ms_analisis : "tiene un análisis"
  ms_expedientes ||--o| ms_contextos_origen : "tiene un contexto"
  ms_expedientes ||--o{ h_asignaciones : "registra N asignaciones"
  ms_expedientes ||--o{ h_envios_propuestas : "registra N envíos"
  h_envios_propuestas ||--o| h_decisiones_propuestas : "recibe una decisión"
  ms_expedientes ||--o{ h_eventos_expediente : "registra N eventos"
  ms_expedientes ||--o| ms_programaciones_eficacia : "tiene una programación (Calidad)"
  ms_programaciones_eficacia ||--o{ h_programaciones_eficacia_cambios : "conserva N cambios"
  ms_expedientes {
    int id PK
    varchar codigo UK
    smallint origen_id FK
    smallint enfoque_id FK
    varchar referencia_origen UK
    smallint estado_expediente_id FK
    bigint responsable_id
    date fecha_gatillado
  }
  ms_analisis {
    int id PK
    int expediente_id UK
  }
```

Texto de apoyo: el expediente pertenece a un origen y a un estado, y puede tener un enfoque; tiene un análisis, un contexto de origen opcional y una programación de eficacia solo en SIGTASA Calidad; registra asignaciones, envíos, decisiones y eventos del historial. La pareja `origen_id` más `referencia_origen` es única (UK1).

### 6.1.2 BC01 Expediente ACR, figura (b): análisis, mapa de causas y causas raíz

```mermaid
erDiagram
  ms_analisis ||--o{ config_analisis_integrantes : "tiene N integrantes"
  ms_expedientes ||--o{ ms_causas_nodos : "tiene N porqués"
  ms_causas_nodos ||--o{ config_causas_relaciones : "es efecto de N conexiones"
  ms_causas_nodos ||--o{ config_causas_relaciones : "es explicación de N conexiones"
  ms_causas_nodos ||--o| ms_causas_raiz : "origina una causa raíz"
  ms_expedientes ||--o{ ms_causas_raiz : "tiene N causas raíz"
  ms_causas_raiz ||--o{ config_causas_medidas : "marca N medidas"
  cat_medidas_cero_fallas ||--o{ config_causas_medidas : "se marca en N causas"
  cat_estados_validacion_causa ||--o{ ms_causas_raiz : "clasifica N causas"
  ms_expedientes ||--o{ ms_documentos : "tiene N documentos"
  ms_causas_raiz ||--o{ ms_documentos : "respalda con N documentos"
```

### 6.1.3 BC02 Seguimiento de acciones

```mermaid
erDiagram
  ms_expedientes ||--o{ ms_acciones : "tiene N acciones"
  ms_causas_raiz ||--o{ ms_acciones : "se trata con N acciones"
  cat_tipos_accion ||--o{ ms_acciones : "clasifica N acciones"
  cat_plazos_accion ||--o{ ms_acciones : "clasifica N acciones"
  cat_tipos_control_sho ||--o{ ms_acciones : "clasifica N acciones SHO"
  ms_acciones ||--o| ms_controles_sho : "genera un control (SHO)"
  ms_acciones ||--o{ ms_evidencias : "tiene N evidencias"
  cat_estados_evidencia ||--o{ ms_evidencias : "clasifica N evidencias"
  ms_evidencias ||--|{ h_evidencias_versiones : "tiene N versiones"
  h_evidencias_versiones ||--o{ h_evidencias_decisiones : "recibe N decisiones"
  cat_niveles_revision ||--o{ h_evidencias_decisiones : "se aplica en N decisiones"
  ms_acciones ||--o{ h_reprogramaciones : "tiene N reprogramaciones"
  cat_estados_reprogramacion ||--o{ h_reprogramaciones : "clasifica N solicitudes"
```

### 6.1.4 BC03 Integración con orígenes

```mermaid
erDiagram
  cat_origenes ||--|{ config_origenes_niveles_revision : "define N niveles"
  cat_niveles_revision ||--o{ config_origenes_niveles_revision : "se usa en N orígenes"
  cat_origenes ||--o{ h_casos_recibidos : "envía N casos"
  ms_expedientes ||--o{ h_casos_recibidos : "recibe N reenvíos"
  ms_expedientes ||--o| h_retornos_origen : "genera un retorno"
```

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
