## 3.5 EFI · Eficacia

### 3.5.1 Descripción del dominio

- **Responsabilidad y propósito:** verificar si las acciones de un plan completado lograron su resultado y registrar una sola conclusión de eficacia por plan de acción.
- **Límites del contexto:** EFI no elabora el análisis, el plan de acción ni sus evidencias (módulo ACR), no crea hallazgos sucesores (HAL), no administra expedientes ACR y no cierra el evento de incidente o accidente (SIGTASA SSOMA).
- **Reglas generales:** la verificación se crea cuando el módulo ACR comunica el cierre del expediente y el tratamiento del hallazgo exige eficacia, y su evaluación se habilita cuando además tiene responsable y fecha programada; la conclusión es única por plan de acción; el Responsable de Eficacia es una asignación por registro, no un perfil de NOVA Seguridad. (RT-04, RT-08) [DECISIÓN D-02] [DECISIÓN D-83] [DECISIÓN D-84]

### 3.5.2 Entidades principales

#### Verificación de eficacia

**Definición:** evaluación del resultado del plan de acción de un expediente ACR, vinculada a la versión del hallazgo que le dio origen. [BITÁCORA CU-AU-06-01] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Hallazgo | Referencia a Hallazgo | Sí | Sistema, al recibir el cierre | DECISIÓN D-76; DECISIÓN D-81 |
| Código del expediente ACR | Texto | Sí; único | Módulo ACR, por contrato | DECISIÓN D-76; DECISIÓN D-81 |
| Fecha programada | Fecha | Sí para evaluar | Usuario que asigna | BITÁCORA F05-3.3.11; BITÁCORA F06-3.6.54 |
| Resultado | Objeto de valor | Sí al finalizar | Usuario que evalúa | BITÁCORA F05-3.3.15 |
| Fecha de evaluación (efectiva) | Fecha | Sí al finalizar; no posterior a hoy en Lima | Usuario que evalúa | BITÁCORA F05-3.3.15 y F05-3.3.18 |
| Detalle de la evaluación | Texto largo | Sí al finalizar; máximo 1000 palabras | Usuario que evalúa | BITÁCORA F05-3.3.15 |
| Estado | Texto controlado | Sí | Sistema | BITÁCORA F05-3.3.8 |
| Fecha y hora de finalización | Fecha y hora | Al finalizar | Sistema | MODELO UNIFICADO |
| Usuario que finaliza | Referencia a Usuario de NOVA Seguridad | Al finalizar | Sistema | DEF. ANALISTA 22/12/2026; Anexo B, B-46 |

La fecha programada, la fecha de evaluación y la fecha de finalización son datos distintos; la fecha de evaluación no tiene que coincidir con la programada.

**Identificadores:** clave primaria interna; el código del expediente ACR es el identificador único de negocio. [DECISIÓN D-76] [DECISIÓN D-81]

**Relaciones:** N:1 con Hallazgo, donde cada versión de hallazgo tiene cero o una verificación; 1:1 con el expediente ACR, por referencia; 1:N con Asignación de verificador y con Evidencia de eficacia.

**Invariantes:**

- Existe como máximo una verificación por expediente ACR y por versión de hallazgo. No existe si el tratamiento no exige eficacia o el expediente no ha concluido. (RN-AU-EFI-01 y RN-AU-EFI-02)
- Una verificación concluida no se modifica ni se reabre. (RN-AU-EFI-08)
- La versión sucesora tiene su propio expediente y, cuando corresponda, su propia verificación. (RN-AU-EFI-10)

**Ciclo de vida:**

| N.º | Estado de origen | Estado de destino | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Sin registro | Pendiente | Cierre del expediente ACR de un hallazgo que requiere eficacia | RN-AU-EFI-01 |
| 2 | Pendiente | Pendiente | Asignación, reasignación o reprogramación de la fecha | RN-AU-EFI-03 |
| 3 | Pendiente | Eficaz | Se finaliza con resultado Eficaz | RN-AU-EFI-06 |
| 4 | Pendiente | No eficaz | Se finaliza con resultado No eficaz | RN-AU-EFI-06 |

Eficaz y No eficaz son terminales. Los valores del catálogo de estados del modelo se validan en el Anexo B, B-43.

```mermaid
stateDiagram-v2
    state "Pendiente" as Pendiente
    state "Eficaz" as Eficaz
    state "No eficaz" as NoEficaz
    [*] --> Pendiente: Cierre del expediente ACR
    Pendiente --> Pendiente: Asignación o reprogramación
    Pendiente --> Eficaz: Finalizar como Eficaz
    Pendiente --> NoEficaz: Finalizar como No eficaz
    Eficaz --> [*]
    NoEficaz --> [*]
```

**Operaciones clave:** crear desde el cierre, asignar, programar, consultar el expediente, registrar, finalizar y consultar la conclusión.

**Semáforo de las verificaciones Pendientes:** representa el cumplimiento del plazo respecto de la fecha programada y no es un estado. Las verificaciones concluidas muestran su resultado definitivo, sin importar las fechas. [BITÁCORA F05-3.3.9] [BITÁCORA F16-3.3.9] [DEF. ANALISTA 22/12/2026]

| Color | Condición, en días calendario de Lima |
|---|---|
| Verde | Faltan más de 14 días para la fecha programada |
| Amarillo | Faltan 14 días o menos, incluida la fecha programada |
| Rojo | La fecha programada ha vencido |

Una verificación sin fecha programada no muestra semáforo y no existe un estado Vencido.

#### Asignación de verificador

**Definición:** periodo durante el cual un usuario es el Responsable de Eficacia de la verificación. [DECISIÓN D-83] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Verificación | Referencia a Verificación | Sí | Sistema | MODELO UNIFICADO |
| Responsable de Eficacia | Referencia a Usuario de NOVA Seguridad | Sí | Coordinador o Propietario | DECISIÓN D-83 |
| Fecha de inicio y fecha de fin | Fecha | Inicio sí; fin al reasignar | Sistema | MODELO UNIFICADO |
| Motivo del cambio | Texto | Por validar | Usuario | MODELO UNIFICADO; Anexo B, B-44 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Verificación de eficacia.

**Invariantes:** una verificación tiene como máximo un Responsable de Eficacia vigente; la historia de asignaciones se conserva. (RN-AU-EFI-03)

**Ciclo de vida:** Vigente y Cerrada (con fecha de fin). **Operaciones clave:** asignar, reasignar y consultar el historial.

Cambiar la fecha programada no es una reasignación: no cierra ni crea asignaciones. Se conservan la fecha anterior, la nueva, quién la cambió y cuándo. [DEF. ANALISTA 22/12/2026] (Anexo B, B-46)

#### Evidencia de eficacia

**Definición:** archivo que sustenta la conclusión, distinto de las evidencias de ejecución del plan de acción, que administra el módulo ACR. [MODELO UNIFICADO] [DECISIÓN D-02] [DECISIÓN D-03]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Verificación | Referencia a Verificación | Sí | Sistema | MODELO UNIFICADO |
| Documento | Referencia a documento del Repositorio Digital | Sí | Usuario | DECISIÓN D-03 |
| Descripción | Texto | No | Usuario | MODELO UNIFICADO |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Verificación de eficacia.

**Invariantes:** pertenece a una sola verificación; entre uno y cinco archivos al finalizar, de hasta 10 MB cada uno. (RN-AU-EFI-07)

**Ciclo de vida:** mientras la verificación esté Pendiente se puede adjuntar y retirar; concluida la verificación, los archivos quedan solo para consulta y descarga. **Operaciones clave:** adjuntar, ver, descargar y retirar.

### 3.5.3 Objetos de valor

| Objeto de valor | Atributos y validaciones | Usado por |
|---|---|---|
| Resultado de eficacia | Eficaz o No eficaz. Respuesta a «¿Fue eficaz?». [BITÁCORA F05-3.3.8] [BITÁCORA F05-3.3.15] | Verificación de eficacia |
| Fecha programada | Fecha prevista para verificar; distinta de la fecha en que se evalúa. [BITÁCORA F05-3.3.11] | Verificación de eficacia |

**Aplicación según norma, tipo y procedencia:** la verificación solo se crea cuando el tratamiento del hallazgo exige eficacia (HAL, sección 3.4.3). En BASC aplica a las no conformidades y no a las observaciones ni a las oportunidades de mejora. En los hallazgos de SIGTASA SSOMA aplica en Medio Ambiente y no en Seguridad y Salud en el Trabajo. [BITÁCORA F07-3.4.6] [BITÁCORA F07-3.4.7] [BITÁCORA F07-3.4.8] [DECISIÓN D-85] (Anexo B, B-32)

### 3.5.4 Reglas de negocio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-AU-EFI-01 | Al recibir el cierre de un expediente ACR cuyo hallazgo requiere eficacia se crea una verificación Pendiente, vinculada al código del expediente y al hallazgo. Si el tratamiento no la exige, no se crea. El cierre acredita el plan ejecutado por completo y las revisiones concluidas; no equivale a la aprobación del plan ni a avances parciales. | Política | [DECISIÓN D-76] [DECISIÓN D-81] [DECISIÓN D-84] [DECISIÓN D-85] | Firme; configuración por norma: Supuesto B-32 |
| RN-AU-EFI-02 | Recibir de nuevo el cierre del mismo expediente conserva la verificación, sin crear otra ni reiniciar su asignación, fecha o resultado. | Validación | [DECISIÓN D-77] [DECISIÓN D-79] | Firme; contrato de reenvío por confirmar en ACR |
| RN-AU-EFI-03 | El Coordinador y el Propietario de la norma asignan al Responsable de Eficacia y la fecha programada. El Auditor Líder y el Responsable del ACR solo pueden evaluar si son designados expresamente; la designación no es un perfil. El responsable y la fecha se cambian solo mientras la verificación esté Pendiente, y cada cambio conserva el historial. | Validación | [DECISIÓN D-83] [BITÁCORA F06-3.6.54] [BITÁCORA F05-3.3.11] [DEF. ANALISTA 22/12/2026] | Firme; motivo del cambio: Supuesto B-44; otros candidatos: Supuesto B-41 |
| RN-AU-EFI-04 | Registran y finalizan la evaluación el Responsable de Eficacia vigente, o el Coordinador o el Propietario de la norma. El servidor valida la norma y la asignación. Se conserva quién finalizó, aunque no sea el responsable asignado. | Validación | [DECISIÓN D-83] [BITÁCORA F05-3.3.10] [DEF. ANALISTA 22/12/2026] | Firme; almacenamiento: Supuesto B-46 |
| RN-AU-EFI-05 | La evaluación se habilita solo cuando se cumple todo: plan de acción completamente ejecutado, revisiones de evidencias concluidas, cierre del expediente comunicado por ACR, Responsable de Eficacia asignado y fecha programada. Crear la verificación Pendiente no habilita por sí sola la evaluación. | Validación | [BITÁCORA F06-3.3.19] [BITÁCORA F06-3.6.54] [DECISIÓN D-84] | Firme |
| RN-AU-EFI-06 | «Finalizar» guarda y concluye solo con resultado, fecha de evaluación no posterior a la fecha actual de Lima, detalle de hasta 1000 palabras y al menos una evidencia; si falta algo, indica qué completar y la verificación sigue Pendiente. La fecha de evaluación no tiene que coincidir con la programada. | Validación | [BITÁCORA F05-3.3.12] [BITÁCORA F05-3.3.13] [BITÁCORA F05-3.3.15] [BITÁCORA F05-3.3.18] [DEF. ANALISTA 22/12/2026] | Firme; límite inferior de la fecha y guardado sin concluir: Supuesto B-44 |
| RN-AU-EFI-07 | Las evidencias admiten Word, PowerPoint, Excel, PDF, JPG y PNG, hasta 5 archivos de 10 MB cada uno, y se guardan en el Repositorio Digital. | Validación | [BITÁCORA F05-3.3.14] [DECISIÓN D-35] [DECISIÓN D-03] | Firme |
| RN-AU-EFI-08 | Hay una sola conclusión por plan de acción. Una solicitud repetida de finalización no genera otra conclusión. Finalizada la evaluación, la verificación queda de solo consulta y no se reabre. | Política | [BITÁCORA CU-AU-06-01] [BITÁCORA F05-3.3.19] [DEF. ANALISTA 22/12/2026] | Firme |
| RN-AU-EFI-09 | La conclusión es un resultado funcional único, aunque su comunicación se reintente. Eficaz queda registrada en la versión evaluada. No eficaz hace que HAL cierre esa versión y genere una sola sucesora; los reintentos no duplican el efecto. | Política | [BITÁCORA P2-01] [BITÁCORA CU-AU-06-02] [BITÁCORA CU-X08] [DEF. ANALISTA 22/12/2026] | Firme |
| RN-AU-EFI-10 | La versión sucesora sigue el tratamiento ordinario con su propio expediente; cuando este concluya se crea una verificación nueva, si su tratamiento la exige. La verificación, el resultado y las evidencias de la versión anterior no cambian. | Política | [BITÁCORA P2-01] [BITÁCORA P3-02] [DEF. ANALISTA 22/12/2026] | Firme; identidad y precarga del expediente sucesor: Supuesto B-39 |
| RN-AU-EFI-11 | La visibilidad se limita a las normas autorizadas. El Coordinador y el Propietario consultan las verificaciones de sus normas por su perfil; el Responsable de Eficacia consulta las que tiene asignadas expresamente. | Validación | [BITÁCORA F04-3.3.14] [BITÁCORA F05-3.3.17] [BITÁCORA F10-3.10.2] [DECISIÓN D-54] [DEF. ANALISTA 22/12/2026] | Firme; responsable anterior, Responsable Local, Usuario Básico y matriz de vistas: Supuesto B-41 |
| RN-AU-EFI-12 | El Responsable de Eficacia recibe aviso de su asignación y recordatorios mientras la verificación esté Pendiente. Al cambiar el responsable o la fecha se actualizan las comunicaciones y el responsable anterior deja de recibir recordatorios. Al concluir cesan los recordatorios, sin esperar los efectos en HAL, y el Coordinador de la norma recibe el resultado. Antes de enviar o reintentar un aviso al responsable se comprueba que la verificación sigue Pendiente y que él sigue vigente. | Política | [BITÁCORA F12-3.3.39] [BITÁCORA F12-3.3.43] [BITÁCORA F12-3.3.44] [BITÁCORA CU-AU-06-01] [DEF. ANALISTA 22/12/2026] | Firme; inicio y periodicidad de los recordatorios: Supuesto B-43 |
| RN-AU-EFI-13 | El semáforo de una verificación Pendiente se calcula respecto de la fecha programada: verde con más de 14 días, amarillo con 14 días o menos, incluida la fecha, y rojo vencida. No es un estado ni determina el envío de avisos. | Cálculo | [BITÁCORA F05-3.3.9] [BITÁCORA F16-3.3.9] [DEF. ANALISTA 22/12/2026] | Firme |
| RN-AU-EFI-14 | Un resultado Eficaz o No eficaz no cierra ni modifica el incidente o accidente de SIGTASA SSOMA, cuyo ciclo de vida corresponde a ese sistema. | Política | [DECISIÓN D-85] [DEF. ANALISTA 22/12/2026] | Firme; comunicación del resultado: Supuesto B-45 |
| RN-AU-EFI-15 | Si el cierre recibido no permite identificar inequívocamente el hallazgo y su versión, o su código de expediente ya está vinculado a otra versión, no se crea la verificación ni se asocia el resultado por aproximación; la incidencia se registra para regularizarla y procesar el cierre después. | Política | [DEF. ANALISTA 22/12/2026] | Mecanismo: Supuesto B-54 |

### 3.5.5 Eventos de dominio

**Publica:**

| Evento | Cuándo ocurre | Consumidores | Efecto | Información |
|---|---|---|---|---|
| Responsable de Eficacia asignado | Primera asignación | Servicio de Comunicaciones | Aviso al responsable | Verificación, hallazgo, responsable, fecha programada |
| Responsable de Eficacia reasignado | Cambio del responsable vigente | Servicio de Comunicaciones | Aviso al nuevo responsable; cesan los recordatorios al anterior | Verificación, responsable anterior y nuevo |
| Fecha de verificación reprogramada | Cambio de la fecha programada | Servicio de Comunicaciones | Actualiza las comunicaciones del responsable | Verificación, fecha anterior y nueva |
| Eficacia concluida | Una sola conclusión funcional, al finalizar | HAL, Servicio de Comunicaciones | HAL registra la conclusión o abre la versión sucesora; aviso al Coordinador; los reintentos no duplican efectos | Verificación, hallazgo, código del expediente, resultado, fecha de evaluación, usuario que finalizó |

**Consume:** EFI no consume eventos de dominio de otros contextos del módulo.

**Integraciones y consultas por contrato**, que no son eventos de dominio:

| Operación | Sentido | Contenido |
|---|---|---|
| Cierre del expediente ACR | Desde el módulo ACR | Código del expediente, origen y referencia, fecha de cierre y acciones completadas. Para Auditorías, el retorno es «PAC completado»; para SIGTASA SSOMA, «Resultado vinculado al evento» |
| Consulta del expediente vinculado | Desde EFI hacia el módulo ACR | Causas, plan de acción, resumen de evidencias y resultados, sin copia ni modificación |

El cierre no incluye archivos de evidencia; el Responsable de Eficacia consulta el expediente y adjunta sus propias evidencias. [ACR RN-ACR-IO-13] [DECISIÓN D-02]
