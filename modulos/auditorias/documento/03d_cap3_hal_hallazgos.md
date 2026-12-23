## 3.4 HAL · Hallazgos

### 3.4.1 Descripción del dominio

- **Responsabilidad y propósito:** registrar y clasificar cada hallazgo, asignar a su responsable y conservar su procedencia, su relación con el expediente ACR y la trazabilidad entre versiones.
- **Límites del contexto:** HAL no elabora el análisis de causa raíz, el plan de acción ni las evidencias (módulo ACR), no designa al Responsable del ACR, no concluye la eficacia (EFI), no registra resultados del informe (PLA) y no gestiona el evento de incidente o accidente (SIGTASA SSOMA).
- **Reglas generales:** todo hallazgo pertenece a una sola norma; el responsable del hallazgo y el Responsable del ACR son responsabilidades de contextos distintos, aunque inicialmente puedan ser la misma persona; el estado del análisis, del plan de acción y de la eficacia se consulta, no se copia; las eliminaciones son lógicas. (RT-01, RT-04 y RT-07)

### 3.4.2 Entidades principales

#### Hallazgo

**Definición:** resultado que requiere registro y tratamiento, detectado en una auditoría o por otra fuente habilitada. [BITÁCORA CU-AU-04-01] [MODELO UNIFICADO]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Código | Texto | Sí | Sistema | BITÁCORA F07-3.5.4; MODELO UNIFICADO |
| Norma | Referencia a Norma | Sí | Usuario, informe o integración | BITÁCORA F08-3.6.7 |
| Procedencia | Objeto de valor | Sí | Sistema, según la vía de ingreso | DEF. ANALISTA 22/12/2026; Anexo B, B-42 |
| Tipo de hallazgo | Objeto de valor | Sí | Usuario, informe o integración | BITÁCORA F08-3.6.12; DECISIÓN D-37 |
| Fuente de hallazgo | Objeto de valor | Sí | Usuario o sistema | BITÁCORA F08-3.6.8; DECISIÓN D-41 |
| Descripción | Texto largo | Sí desde el informe; por validar en las demás procedencias | Informe, usuario o integración | RN-AU-PLA-11; Anexo B, B-28 |
| Unidad Operativa | Referencia a Unidad Operativa | Sí en el registro manual | Catálogo | BITÁCORA F08-3.6.9 y F08-3.6.10; DECISIÓN D-20 |
| Área | Referencia a Área | Sí en el registro manual | Catálogo | BITÁCORA F08-3.6.11 |
| Proceso auditable | Referencia a Proceso | No | Informe o usuario | MODELO UNIFICADO |
| Fecha de detección | Fecha | Sí; origen por validar | Depende de la procedencia | MODELO UNIFICADO; Anexo B, B-29 |
| Fecha de registro | Fecha y hora | Sí | Sistema, al incorporar el hallazgo | BITÁCORA F08-3.6.5 |
| Auditoría y resultado de origen | Referencias | No | Sistema | MODELO UNIFICADO |
| Versión anterior | Referencia a Hallazgo | Solo en una versión sucesora | Sistema | BITÁCORA P2-01 |
| Reportante y Reportante externo | Texto | No | Usuario | DECISIÓN D-52; DECISIÓN D-55; Anexo B, B-30 |
| Estado | Texto controlado | Sí | Sistema | BITÁCORA F08-3.6.2 |

**Identificadores:** clave primaria interna; clave única por código.

**Relaciones:** N:1 con Norma; N:1 con Auditoría, opcional; N:1 con Resultado de auditoría, opcional; 1:N con Asignación de hallazgo y con Documento del hallazgo; 1:0..1 con su versión sucesora; 1:0..1 con el expediente ACR, por contrato; 1:0..1 con Verificación de eficacia (EFI).

Un resultado de auditoría genera un único hallazgo inicial. Las versiones posteriores conservan la referencia a ese resultado y la procedencia original, por lo que un resultado puede quedar relacionado con una cadena de versiones.

**Invariantes:**

- El tipo y la fuente están habilitados para la norma. (RN-AU-HAL-02)
- Un hallazgo no es su propia versión anterior y tiene a lo sumo una versión sucesora. (RN-AU-HAL-14)
- Si tiene resultado de origen, su auditoría es la de ese resultado. (RN-AU-HAL-03)
- La procedencia y la relación con el origen inicial no cambian entre versiones. (RN-AU-HAL-14)

**Ciclo de vida:**

| N.º | Estado de origen | Estado de destino | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | Sin registro | Pendiente | Registro sin responsable o incorporación desde el informe | RN-AU-HAL-07 |
| 2 | Sin registro | Asignado | Registro, carga o versión sucesora con responsable | RN-AU-HAL-07 |
| 3 | Pendiente | Asignado | Se guarda el responsable | RN-AU-HAL-09 |
| 4 | Asignado | Cerrado | La eficacia concluye como No eficaz; cierra la versión evaluada | RN-AU-HAL-14 |
| 5 | Asignado | Asignado | La eficacia concluye como Eficaz; se registra la conclusión | Anexo B, B-35 |

Cerrado es terminal para la versión evaluada; el tratamiento continúa en la versión sucesora. La eliminación lógica no es un estado.

```mermaid
stateDiagram-v2
    state "Pendiente" as Pendiente
    state "Asignado" as Asignado
    state "Cerrado" as Cerrado
    [*] --> Pendiente: Sin responsable
    [*] --> Asignado: Con responsable
    Pendiente --> Asignado: Se guarda el responsable
    Asignado --> Asignado: Cambio de responsable
    Asignado --> Asignado: Eficacia Eficaz
    Asignado --> Cerrado: Eficacia No eficaz
    Cerrado --> [*]
```

El estado del hallazgo es distinto del estado del expediente ACR, que se consulta por contrato, y del resultado de eficacia, que registra EFI.

| Escenario | Estado del hallazgo | Expediente ACR | Verificación de eficacia |
|---|---|---|---|
| Eficaz | Asignado, con la conclusión registrada; cierre por validar | Con plan de acción completado | Concluida como Eficaz |
| No eficaz | La versión evaluada queda Cerrado y se abre la sucesora | El expediente de la versión evaluada se conserva | Concluida como No eficaz |
| Requiere análisis y no requiere eficacia | Asignado; cierre por validar | Termina en el módulo ACR | No aplica |
| Oportunidad de mejora sin análisis | Pendiente o Asignado; termina en la asignación | No se crea | No aplica |

Los casos sin cierre definido se validan en el Anexo B, B-35. No se crean estados nuevos.

**Operaciones clave:** registrar, cargar masivamente, modificar, asignar, consultar el tratamiento, eliminar y versionar.

| Situación del hallazgo | Modificar | Eliminar | Cambiar responsable |
|---|---|---|---|
| Registro manual, de auditoría externa o por carga, sin expediente | Sí; el vínculo con la auditoría de origen no cambia | Sí, si no tiene derivación solicitada | Sí |
| Generado desde el informe o por SIGTASA SSOMA, sin expediente | No se cambian los datos recibidos del origen | Por validar; no se ofrece mientras no se defina | Sí |
| Con expediente ACR | No se cambian ni eliminan datos del expediente desde Auditorías; datos del hallazgo por validar | Por validar; no se ofrece mientras no se defina | Sí; no cambia al Responsable del ACR |
| Con verificación de eficacia o versión sucesora | No en la versión evaluada | No | Por definir en una versión Cerrado; no se ofrece (Anexo B, B-71) |

Las modificaciones y eliminaciones las realizan los actores de RN-AU-HAL-13. [BITÁCORA F04-3.3.7] [DEF. ANALISTA 22/12/2026] (Anexo B, B-37)

#### Asignación de hallazgo

**Definición:** periodo durante el cual un usuario es responsable del hallazgo en SIGTASA Auditorías. No designa al Responsable del ACR, que se gestiona en el módulo ACR. [BITÁCORA CU-AU-04-02] [MODELO UNIFICADO] [DEF. ANALISTA 22/12/2026]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Hallazgo | Referencia a Hallazgo | Sí | Sistema | MODELO UNIFICADO |
| Responsable | Referencia a Usuario de NOVA Seguridad | Sí | Usuario | BITÁCORA F08-3.6.14; DEF. ANALISTA 22/12/2026 |
| Fecha de inicio y fecha de fin | Fecha | Inicio sí; fin al reasignar | Sistema | MODELO UNIFICADO |
| Motivo del cambio | Texto | Por definir; no confirmado | Usuario | MODELO UNIFICADO; Anexo B, B-71 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Hallazgo.

**Invariantes:** un hallazgo tiene como máximo un responsable vigente. (RN-AU-HAL-10)

**Ciclo de vida:** Vigente y Cerrada (con fecha de fin). **Operaciones clave:** asignar, reasignar y consultar el historial.

#### Documento del hallazgo

**Definición:** archivo propio del hallazgo y guardado en el Repositorio Digital. No incluye las evidencias de ejecución del plan de acción, que administra el módulo ACR, ni las evidencias de eficacia, que administra EFI. [MODELO UNIFICADO] [DECISIÓN D-03] [DEF. ANALISTA 22/12/2026]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Hallazgo | Referencia a Hallazgo | Sí | Sistema | MODELO UNIFICADO |
| Documento | Referencia a documento del Repositorio Digital | Sí | Usuario | DECISIÓN D-03 |

**Identificadores:** clave primaria interna. **Relaciones:** N:1 con Hallazgo.

**Invariantes:** la referencia apunta a un documento existente del Repositorio Digital; HAL no duplica archivos de ACR ni de EFI ni accede a sus referencias fuera del contrato. **Ciclo de vida:** sin estados. **Operaciones clave:** asociar, consultar y retirar. Los permisos, los formatos, las cantidades y los límites se validan en el Anexo B, B-31.

### 3.4.3 Objetos de valor

| Objeto de valor | Atributos y validaciones | Usado por |
|---|---|---|
| Tipo de hallazgo | No conformidad mayor, No conformidad menor, Observación u Oportunidad de mejora, habilitado por norma, con indicadores de análisis, plan de acción y eficacia. [DECISIÓN D-37] | Hallazgo |
| Fuente de hallazgo | Fuente habilitada por norma que el usuario selecciona o que el sistema asigna. [DECISIÓN D-41] | Hallazgo |
| Procedencia | Resultado del informe de una auditoría interna, auditoría externa aprobada, registro manual de otra fuente habilitada, carga masiva o evento de SIGTASA SSOMA. La determina el sistema según la vía de ingreso, el usuario no la elige y es distinta de la fuente. Se conserva en las versiones sucesoras, que se reconocen como tales por su vínculo con la versión anterior. [DECISIÓN D-85] [DEF. ANALISTA 22/12/2026] | Hallazgo |
| Versión de hallazgo | Código base y sufijo correlativo de la versión (I, II). [BITÁCORA P2-01] [BITÁCORA P3-03] | Hallazgo |

**Tratamiento según norma, tipo y procedencia:** el sistema lo determina; el usuario no lo elige. Los indicadores se configuran por norma y tipo, y la procedencia puede establecer excepciones. La tabla recoge el comportamiento registrado para BASC. [MODELO UNIFICADO] [BITÁCORA F07-3.4.6] [BITÁCORA F07-3.4.7] [BITÁCORA F07-3.4.8]

| Tipo de hallazgo (BASC) | Análisis de causa raíz | Plan de acción | Verificación de eficacia |
|---|---|---|---|
| No conformidad mayor y menor | Sí | Sí | Sí |
| Observación | Sí | Sí | No aplica |
| Oportunidad de mejora | No aplica | No aplica | No aplica |

La Oportunidad de mejora sin análisis está confirmada además para ISO 9001 e ISO 45001. La configuración de las demás combinaciones de norma y tipo se valida en el Anexo B, B-32; el comportamiento de BASC no se extiende a ISO 14001. [DECISIÓN D-44] Excepción por procedencia: en los hallazgos de SIGTASA SSOMA la eficacia aplica en Medio Ambiente y no en Seguridad y Salud en el Trabajo. [DECISIÓN D-85]

**Fuentes seleccionables por norma:**

| Norma | Fuentes habilitadas | Fuente |
|---|---|---|
| ISO 9001 | Auditoría interna, auditoría externa, inspección interna y reclamo del cliente | DECISIÓN D-41 |
| ISO 45001 | Auditoría interna y auditoría externa | DECISIÓN D-41 |
| BASC | Auditoría externa, auditoría interna, fiscalización, inspección interna, procesos, reclamo de clientes, revisión por la directiva y simulacro, del listado del sistema actual | DECISIÓN D-63; AS-IS, Manual de Usuario SIGTASA, Nuevo Hallazgo; Anexo B, B-32 |
| ISO 14001 | Por validar | Anexo B, B-32 |

Los incidentes y accidentes de SIGTASA SSOMA no son una fuente seleccionable: ingresan por integración. [DECISIÓN D-85]

### 3.4.4 Reglas de negocio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-AU-HAL-01 | Registran y cargan hallazgos el Propietario y el Coordinador, solo en las normas donde tienen ese tipo. El servidor valida la norma del registro. | Validación | [BITÁCORA F04-3.3.8] [BITÁCORA F09-3.3.2] [DECISIÓN D-54] | Firme |
| RN-AU-HAL-02 | El tipo y la fuente deben estar habilitados para la norma. El tratamiento de análisis, plan de acción y eficacia se determina por norma, tipo y procedencia; el usuario no lo decide. | Validación | [BITÁCORA F09-3.3.7] [DECISIÓN D-37] [DECISIÓN D-41] [DECISIÓN D-85] | Firme; configuración faltante: Supuesto B-32 |
| RN-AU-HAL-03 | Cada resultado del informe distinto de Conformidad genera una sola vez su hallazgo inicial, con su auditoría, resultado, norma, tipo, ámbito y la descripción registrada en el informe, con fuente Auditoría interna y en estado Pendiente. | Política | [BITÁCORA CU-AU-03-03] [BITÁCORA F08-3.6.5] | Firme |
| RN-AU-HAL-04 | Los hallazgos de una auditoría externa se registran solo cuando está aprobada, con su auditoría de origen. El Reportante externo es texto libre opcional, solo para este caso; ISO 45001 no lo usa. | Validación | [DECISIÓN D-39] [DECISIÓN D-52] [DECISIÓN D-55] [BITÁCORA CU-X05] | Firme; almacenamiento: Supuesto B-30 |
| RN-AU-HAL-05 | La carga masiva admite solo la plantilla de Excel del módulo. Valida obligatorios, norma del usuario y duplicados dentro del archivo y contra los registros existentes, muestra la vista previa y pide confirmación. La vista previa no crea hallazgos, correlativos, asignaciones ni avisos. Si una fila no cumple, no se registra ninguna; reintentar una carga no duplica hallazgos. Los códigos se emiten en el orden del archivo. | Validación | [BITÁCORA F08-3.6.21] [BITÁCORA F08-3.6.22] [BITÁCORA F08-3.6.24] [MEJORA Q4 DE CARGA MASIVA] [DEF. ANALISTA 22/12/2026] | Carga total o nula y criterio de duplicidad: Supuesto B-33 |
| RN-AU-HAL-06 | No todo incidente o accidente genera un hallazgo: SIGTASA SSOMA determina cuáles se derivan según sus reglas. El hallazgo, bajo ISO 45001 o ISO 14001, conserva el código del evento y SIGTASA SSOMA como origen funcional, con Auditorías como intermediario. Recibir de nuevo el mismo evento no crea otro hallazgo inicial. | Política | [DECISIÓN D-85] [BITÁCORA CU-AU-04-01] [DEF. ANALISTA 22/12/2026] | Nuevo NOVA · Supuestos B-02 y B-03 |
| RN-AU-HAL-07 | El código es único, lo genera el sistema y nunca se reutiliza. Un hallazgo sin responsable queda Pendiente y con responsable queda Asignado. | Cálculo | [BITÁCORA F07-3.5.4] [BITÁCORA F08-3.6.2] [BITÁCORA F09-3.3.11] | Firme; formato del código: Supuesto B-34 |
| RN-AU-HAL-08 | La fecha de registro es la de incorporación al sistema: la finalización del informe en los hallazgos generados y la creación en las demás procedencias. La fecha de detección es un dato distinto y no se reemplaza por la de registro. | Cálculo | [BITÁCORA F08-3.6.5] [DEF. ANALISTA 22/12/2026] | Firme; origen de la detección: Supuesto B-29 |
| RN-AU-HAL-09 | El Propietario y el Coordinador de la norma asignan y cambian al responsable. El responsable es un usuario activo identificado en NOVA Seguridad, con acceso a SIGTASA; el correo corporativo sirve para localizarlo y notificarlo, no es su identificador. El aviso se envía al guardar, también en cada cambio. | Validación | [BITÁCORA F04-3.3.7] [BITÁCORA F08-3.6.14] [BITÁCORA F12-3.3.18] [BITÁCORA F12-3.3.21] [DEF. ANALISTA 22/12/2026] | Firme; criterios de habilitación: Supuesto B-41 |
| RN-AU-HAL-10 | Un hallazgo tiene un solo responsable vigente. Reasignar cierra la asignación anterior y conserva el estado del hallazgo, el avance y la autoría registrados. | Política | [BITÁCORA CU-AU-04-02] [BITÁCORA F06-3.6.5] | Firme |
| RN-AU-HAL-11 | Un hallazgo Pendiente debe asignarse en un máximo de dos días desde su registro; vencido el plazo se alerta. Este plazo es distinto del plazo para elaborar el análisis en el módulo ACR. | Política | [BITÁCORA F09-3.3.9] [DEF. ANALISTA 22/12/2026] | Cómputo, destinatario y periodicidad: Supuesto B-36 |
| RN-AU-HAL-12 | La consulta se limita a las normas autorizadas. Por perfil, el Propietario y el Coordinador consultan los hallazgos de sus normas y el Responsable Local, los de su Unidad Operativa en sus normas. Por asignación expresa, cualquier usuario, incluido el Usuario Básico, consulta los hallazgos asignados a él. Abrir el listado no exige que existan hallazgos en el alcance. | Validación | [BITÁCORA F04-3.3.9] [BITÁCORA F04-3.3.10] [DECISIÓN D-44] [DECISIÓN D-54] [DEF. ANALISTA 22/12/2026] | Provisional; matriz de vistas: Supuesto B-41 |
| RN-AU-HAL-13 | El Propietario y el Coordinador modifican y eliminan lógicamente hallazgos de sus normas, según la situación del hallazgo. No se cambian desde Auditorías los datos recibidos del informe o de SIGTASA SSOMA, ni los del expediente ACR. No se elimina un hallazgo con verificación de eficacia o con versión sucesora. | Validación | [BITÁCORA F04-3.3.7] [BITÁCORA F22-3.7.12] [MEJORA Q4 DE CARGA MASIVA] [DEF. ANALISTA 22/12/2026] | Operaciones y actores por validar: Supuesto B-37 |
| RN-AU-HAL-14 | Una conclusión No eficaz cierra la versión evaluada y abre una sola versión sucesora, con identidad propia, los datos de creación del hallazgo, la procedencia original y el enlace a la versión anterior, en las cuatro normas. La versión anterior conserva su resultado, sus evidencias de eficacia y su expediente. HAL no copia el contenido del expediente; su precarga corresponde al módulo ACR según contrato. Repetir la conclusión, o recibir la de una versión anterior, no cierra ni crea versiones sobre la vigente. | Política | [BITÁCORA P2-01] [BITÁCORA P3-02] [BITÁCORA P3-03] [BITÁCORA CU-X08] [DEF. ANALISTA 22/12/2026] | Firme; responsable inicial y contrato con ACR: Supuestos B-35, B-38 y B-39 |
| RN-AU-HAL-15 | El hallazgo cuyo tratamiento requiere análisis es elegible para derivarse al módulo ACR, que administra el expediente. La asignación del responsable no es condición: ACR admite el expediente sin responsable, Pendiente de asignación. Una Oportunidad de mejora sin análisis no se deriva. | Política | [BITÁCORA F07-3.4.3] [DECISIÓN D-02] [ACR RN-ACR-IO-03] | Momento de la derivación: Supuesto B-38 |
| RN-AU-HAL-16 | Cambiar el responsable del hallazgo no cambia por sí mismo al Responsable del ACR, que se gestiona en el módulo ACR según sus estados y permisos. | Política | [ACR RN-ACR-IO-03] [DEF. ANALISTA 22/12/2026] | Actualización por contrato: Supuesto B-40 |
| RN-AU-HAL-17 | Si falta un dato obligatorio para derivar o ACR rechaza la solicitud, el hallazgo se conserva y la derivación queda pendiente de regularización, visible para el Coordinador y el Propietario de la norma. No se crea un expediente con datos ficticios ni se trata como un estado del hallazgo. | Política | [ACR RN-ACR-IO-02] [DEF. ANALISTA 22/12/2026] | Seguimiento y reenvío: Supuesto B-56 |

### 3.4.5 Eventos de dominio

**Publica:**

| Evento | Cuándo ocurre | Consumidores | Efecto | Información |
|---|---|---|---|---|
| Hallazgo registrado | Después de confirmarse la creación, en cualquier procedencia | Servicio de Comunicaciones | Aviso al Coordinador si queda Pendiente | Hallazgo, norma, procedencia |
| Hallazgo asignado | Primera asignación, en el registro o después | Servicio de Comunicaciones | Aviso al responsable | Hallazgo, responsable |
| Hallazgo reasignado | Cambio del responsable vigente | Servicio de Comunicaciones | Aviso al nuevo responsable; no crea expedientes | Hallazgo, responsable anterior y nuevo |
| Nueva versión de hallazgo abierta | Una sola vez por conclusión No eficaz | Servicio de Comunicaciones; HAL para evaluar su derivación | Cierra la versión anterior | Versión anterior, versión nueva, procedencia original |

**Consume:**

| Evento | Origen | Efecto en HAL |
|---|---|---|
| Informe de auditoría finalizado | PLA | Incorpora los hallazgos que todavía no existen |
| Eficacia concluida | EFI | Consume el resultado registrado por EFI. Eficaz: conserva la conclusión. No eficaz: cierra la versión y abre la sucesora |

**Integraciones y consultas por contrato**, que no son eventos de dominio:

| Operación | Sentido | Contenido |
|---|---|---|
| Recepción de evento de incidente o accidente | Desde SIGTASA SSOMA | Evento elegible que origina el hallazgo |
| Derivación solicitada | Hacia el módulo ACR | Datos del hallazgo y contexto de la norma |
| Expediente vinculado confirmado | Respuesta del módulo ACR | Código del expediente, resultado, estado y fecha de gatillado |
| Consulta del expediente vinculado | Desde HAL hacia el módulo ACR | Estado, causas, plan de acción y resumen de evidencias, sin copia ni modificación |
| Consulta intermediada del evento | Desde SIGTASA SSOMA, atendida con el módulo ACR | Alcance básico del expediente vinculado al evento |
| Entrega del resultado del evento | Hacia SIGTASA SSOMA | Resultado vinculado al evento, recibido desde ACR |

El módulo ACR no ofrece hoy a Auditorías una operación para precargar expedientes o actualizar responsables; no se asumen sin contrato. (Anexo B, B-39 y B-40)

**Identidad por versión:** todas las versiones de un hallazgo de SIGTASA SSOMA conservan el código del evento original, y cada versión tiene además su propio código de hallazgo. La identidad con la que cada versión genera su expediente, sin duplicar expedientes, se acuerda con ACR; no se cambia el significado de la referencia de origen ni se añaden sufijos al código del evento. (Anexo B, B-39)

**Correspondencia de datos obligatorios para la derivación:** muestra lo que HAL puede entregar hoy a ACR. Ningún dato faltante se completa con valores ficticios; antes de pedir cambios al modelo se evalúan las referencias existentes. [ACR RN-ACR-IO-02] [DEF. ANALISTA 22/12/2026] (Anexo B, B-39)

| Dato de ACR | Origen en Auditorías | Informe de auditoría interna | Auditoría externa, registro manual o carga masiva | Evento de SIGTASA SSOMA |
|---|---|---|---|---|
| sistema_origen | Procedencia | SIGTASA Auditorías | SIGTASA Auditorías | SIGTASA SSOMA |
| referencia_origen | Código del hallazgo o del evento | Código del hallazgo | Código del hallazgo | Código del evento; versiones por acordar |
| titulo | Sin atributo en HAL | No disponible | No disponible | Por validar en el contrato de SSOMA |
| descripcion | Descripción | Disponible | Por validar su obligatoriedad (B-28) | Por validar (B-02) |
| clasificacion | Tipo de hallazgo | Disponible | Disponible | Homologación por validar (B-02) |
| unidad_operativa_id | Unidad Operativa | Por heredar de la auditoría | Disponible en el registro manual; por validar en auditoría externa y carga | Por validar (B-02) |
| area_responsable | Área | No garantizada; candidata a evaluar: ámbito del resultado o proceso auditable | Disponible en el registro manual; por validar en la carga | Por validar (B-02) |
| reportante | Reportante | No disponible; no se asume el equipo auditor | Por validar (B-30) | Por validar (B-02) |

La versión sucesora copia los datos de creación, por lo que mantiene la disponibilidad de su versión anterior. El responsable vigente se envía cuando existe y no es obligatorio.
