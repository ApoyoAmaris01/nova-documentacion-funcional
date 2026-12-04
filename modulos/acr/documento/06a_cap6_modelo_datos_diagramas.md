# 6. Modelo de datos

Este capítulo es el modelo lógico propuesto del módulo. Sigue los lineamientos de modelado de datos de NOVA, derivados de SIGTASA Calidad, y lo certifica el administrador de base de datos. No es un script de despliegue. [ESTÁNDAR DATOS NOVA §1, §10]

## Convenciones aplicadas

| Tema | Convención | Fuente |
|---|---|---|
| Motor | Azure SQL (SQL Server). El módulo usa un esquema propio dentro de la base de la gerencia; el nombre del esquema lo define el administrador de base de datos. | ACR-FE Q3; ESTÁNDAR DATOS NOVA §3 |
| Nombres de tablas | Plural, minúsculas, `snake_case`, con el prefijo de clasificación: `ms_` maestras y registros principales, `cat_` catálogos, `config_` relaciones de configuración, `h_` históricos, decisiones, envíos e instantáneas. Todas las tablas del módulo llevan además la marca `acr_`. | ESTÁNDAR DATOS NOVA §4.1; DEF. ANALISTA 03/12/2026 |
| Nombres de columnas | `snake_case`, descriptivos, sin abreviaturas ambiguas. Booleanos con `bit` y prefijo `es_`, `tiene_` o `ind_`. | ESTÁNDAR DATOS NOVA §4.2 |
| Claves foráneas de negocio | Nombre completo de la tabla referenciada más `_id`, por ejemplo `ms_acr_expedientes_id`. Si hay dos relaciones con la misma tabla se añade un calificador. | ESTÁNDAR DATOS NOVA §4.2 |
| Identificadores | `bigint` en maestras, registros de negocio e históricos; `smallint` en catálogos propios. | ESTÁNDAR DATOS NOVA §5 |
| Referencias a personas | `int`, referencia lógica a `ms_usuarios.id` de Seguridad NOVA. No es una FK física entre bases. | ESTÁNDAR DATOS NOVA §5, §9 |
| Fechas | `date` para fechas sin hora; `datetime2(3)` para marcas de tiempo. Las marcas de tiempo se guardan en UTC y se muestran en la hora de Lima. | ESTÁNDAR DATOS NOVA §5; ACR-FE Q19 |
| Auditoría | Toda tabla propia lleva `creado_por int NOT NULL`, `creado_el datetime2(3) NOT NULL DEFAULT SYSDATETIME()`, `actualizado_por int NULL` y `actualizado_el datetime2(3) NULL`. Ambas columnas de actualización son nulas hasta la primera modificación real. | ESTÁNDAR DATOS NOVA §6.1 |
| Auditoría condicional | El módulo no usa `autorizado_*` porque la aprobación del plan es un hecho de negocio con sus propias columnas, ni `eliminado_*` porque no hay eliminación lógica: los registros del historial no se eliminan y los datos editables se reemplazan antes de la aprobación. | ESTÁNDAR DATOS NOVA §6.2 |
| Restricciones | Nombres explícitos: `PK_<tabla>`, `FK_<tabla_hija>_<tabla_destino>`, `UQ_<tabla>_<atributos>`, `IX_<tabla>_<atributos>`, `CK_<tabla>_<condición>`. | ESTÁNDAR DATOS NOVA §7 |
| Eliminación | Sin borrado en cascada. | ESTÁNDAR DATOS NOVA §7 |
| Históricos | Las tablas `h_` conservan los cuatro campos de auditoría comunes y no se reescriben una vez emitido el hecho que registran. | ESTÁNDAR DATOS NOVA §6.3 |
| Estados | Cada estado de flujo tiene su catálogo propio, separado del estado técnico activo o inactivo. La validación de transiciones se hace en la aplicación. | ESTÁNDAR DATOS NOVA §8 |
| Zona horaria | El default `SYSDATETIME()` devuelve UTC en Azure SQL. | ACR-FE Q19; ESTÁNDAR DATOS NOVA §6.1 |

Diferencia con la guía de documento funcional de Vales: esa guía propone claves `INT IDENTITY`, `DATETIME2` y prefijos de clave `estado_id`. Este modelo aplica el estándar de datos de NOVA del repositorio, que prevalece para el módulo ACR; la diferencia está registrada en el Anexo B.

## 6.1 Diagramas entidad-relación por dominio

Notación: los diagramas usan pata de gallo. `||` significa uno y solo uno, `o|` cero o uno, `|{` uno o muchos y `o{` cero o muchos.

### 6.1.1 BC01 Expediente ACR, figura (a): núcleo del expediente

```mermaid
erDiagram
  cat_acr_origenes ||--o{ ms_acr_expedientes : "origina N expedientes"
  cat_acr_estados_expediente ||--o{ ms_acr_expedientes : "clasifica N expedientes"
  ms_acr_expedientes ||--|| ms_acr_analisis : "tiene un análisis"
  ms_acr_expedientes ||--o| ms_acr_contextos_origen : "tiene un contexto"
  ms_acr_expedientes ||--o{ h_acr_asignaciones : "registra N asignaciones"
  ms_acr_expedientes ||--o{ h_acr_envios_propuestas : "registra N envíos"
  h_acr_envios_propuestas ||--o| h_acr_decisiones_propuestas : "recibe una decisión"
  ms_acr_expedientes ||--o{ h_acr_eventos_expediente : "registra N eventos"
  ms_acr_expedientes ||--o| ms_acr_programaciones_eficacia : "tiene una programación (Calidad)"
  ms_acr_programaciones_eficacia ||--o{ h_acr_programaciones_eficacia_cambios : "conserva N cambios"
  ms_acr_expedientes {
    bigint id PK
    varchar codigo UK
    smallint cat_acr_origenes_id FK
    varchar referencia_origen UK
    smallint cat_acr_estados_expediente_id FK
    int responsable_id
    date fecha_gatillado
    date fecha_limite
  }
  ms_acr_analisis {
    bigint id PK
    bigint ms_acr_expedientes_id UK
  }
```

Texto de apoyo: el expediente pertenece a un origen y a un estado; tiene un análisis, un contexto de origen opcional y una programación de eficacia solo en SIGTASA Calidad; registra asignaciones, envíos, decisiones y eventos del historial. La pareja `cat_acr_origenes_id` más `referencia_origen` es única (UK1).

### 6.1.2 BC01 Expediente ACR, figura (b): análisis, mapa de causas y causas raíz

```mermaid
erDiagram
  ms_acr_analisis ||--o{ config_acr_analisis_integrantes : "tiene N integrantes"
  ms_acr_expedientes ||--o{ ms_acr_causas_nodos : "tiene N porqués"
  ms_acr_causas_nodos ||--o{ config_acr_causas_relaciones : "es efecto de N conexiones"
  ms_acr_causas_nodos ||--o{ config_acr_causas_relaciones : "es explicación de N conexiones"
  ms_acr_causas_nodos ||--o| ms_acr_causas_raiz : "origina una causa raíz"
  ms_acr_expedientes ||--o{ ms_acr_causas_raiz : "tiene N causas raíz"
  ms_acr_causas_raiz ||--o{ config_acr_causas_medidas : "marca N medidas"
  cat_acr_medidas_cero_fallas ||--o{ config_acr_causas_medidas : "se marca en N causas"
  cat_acr_estados_validacion_causa ||--o{ ms_acr_causas_raiz : "clasifica N causas"
  ms_acr_expedientes ||--o{ ms_acr_documentos : "tiene N documentos"
  ms_acr_causas_raiz ||--o{ ms_acr_documentos : "respalda con N documentos"
```

### 6.1.3 BC02 Seguimiento de acciones

```mermaid
erDiagram
  ms_acr_expedientes ||--o{ ms_acr_acciones : "tiene N acciones"
  ms_acr_causas_raiz ||--o{ ms_acr_acciones : "se trata con N acciones"
  cat_acr_tipos_accion ||--o{ ms_acr_acciones : "clasifica N acciones"
  cat_acr_plazos_accion ||--o{ ms_acr_acciones : "clasifica N acciones"
  cat_acr_tipos_control_sho ||--o{ ms_acr_acciones : "clasifica N acciones SHO"
  ms_acr_acciones ||--o| ms_acr_controles_sho : "genera un control (SHO)"
  ms_acr_acciones ||--o{ ms_acr_evidencias : "tiene N evidencias"
  cat_acr_estados_evidencia ||--o{ ms_acr_evidencias : "clasifica N evidencias"
  ms_acr_evidencias ||--|{ h_acr_evidencias_versiones : "tiene N versiones"
  h_acr_evidencias_versiones ||--o{ h_acr_evidencias_decisiones : "recibe N decisiones"
  cat_acr_niveles_revision ||--o{ h_acr_evidencias_decisiones : "se aplica en N decisiones"
  ms_acr_acciones ||--o{ h_acr_reprogramaciones : "tiene N reprogramaciones"
  cat_acr_estados_reprogramacion ||--o{ h_acr_reprogramaciones : "clasifica N solicitudes"
```

### 6.1.4 BC03 Integración con orígenes

```mermaid
erDiagram
  cat_acr_origenes ||--|{ config_acr_origenes_niveles_revision : "define N niveles"
  cat_acr_niveles_revision ||--o{ config_acr_origenes_niveles_revision : "se usa en N orígenes"
  cat_acr_origenes ||--o{ h_acr_casos_recibidos : "envía N casos"
  ms_acr_expedientes ||--o{ h_acr_casos_recibidos : "recibe N reenvíos"
  ms_acr_expedientes ||--o| h_acr_retornos_origen : "genera un retorno"
```

## 6.2 Diagrama de clases de las entidades del capítulo 3

```mermaid
classDiagram
  class ExpedienteACR {
    codigo
    estado
    fecha_gatillado
    fecha_limite
    responsable
  }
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
  Origen "1" --> "N" ExpedienteACR
  Origen "1" --> "N" NivelRevisionOrigen
  ExpedienteACR "1" --> "N" CasoRecibido
  ExpedienteACR "1" --> "0..1" RetornoOrigen
```
