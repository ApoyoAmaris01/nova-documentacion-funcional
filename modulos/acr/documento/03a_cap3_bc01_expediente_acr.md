# 3. Definición de dominios y entidades

## Convenciones del modelo lógico

- Los tipos de las tablas siguientes son lógicos: Texto, Texto largo, Entero, Decimal, Fecha (sin hora), Fecha y hora, Booleano, Referencia (a otra entidad). El capítulo 6 los traduce a tipos de SQL Server según el estándar de datos de NOVA.
- Obligatorio indica si el dato debe existir cuando la entidad se crea. Si solo se exige al enviar, aprobar o cerrar, se indica en Origen del dato o en las invariantes.
- Origen del dato: Origen (lo entrega el sistema de origen), Usuario (lo ingresa un perfil), Sistema (lo calcula el módulo), Catálogo (se elige de una lista controlada), Seguridad (lo provee Seguridad NOVA).
- Las columnas de auditoría (creado por, creado el, actualizado por, actualizado el) existen en toda entidad propia y se describen una sola vez en el capítulo 6.
- Todo identificador de expediente tiene el formato `ACR-AAAA-NNN`, por ejemplo `ACR-2026-014`, y se numera según RN-ACR-IO-18. [HTML V14]

## 3.1 BC01 · Expediente ACR

### 3.1.1 Descripción del dominio

- **Responsabilidad y propósito:** convertir el caso derivado en un expediente con un análisis metodológico y un plan de acción aprobados, y cerrarlo cuando el plan se completa. [EVENTSTORMING #02 a #05, #09]
- **Límites del contexto:** BC01 no ejecuta acciones ni revisa evidencias (BC02) y no conoce los datos propios del origen más allá del contexto común (BC03).
- **Reglas generales:** el expediente avanza por seis estados; solo el Responsable del ACR asignado edita el análisis; solo el Coordinador ACR del origen habilitado según RN-ACR-24 revisa la propuesta; el plan solo se ejecuta después de su aprobación.

### 3.1.2 Entidades principales

#### Expediente ACR

**Definición:** unidad de gestión que representa un caso derivado por un sistema de origen desde su recepción hasta su cierre. [EVENTSTORMING #02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Código ACR | Texto | Sí | Sistema | HTML V14 |
| Título del problema | Texto | Sí | Origen | HTML V14 |
| Descripción del problema informada por el origen | Texto largo | Sí | Origen | HTML V14 |
| Sistema de origen | Referencia a Origen | Sí | Origen | BITÁCORA TR-01 |
| Referencia de origen | Texto | Sí | Origen | HTML V14 |
| Clasificación de origen | Texto | Sí | Origen | HTML V14 |
| Enfoque | Referencia a Enfoque | No (nulo si no se puede determinar) | Origen o Sistema | DECISIÓN D-47 |
| Forma de registro en el origen | Texto | No | Origen | HTML V14 |
| Identificador de unidad operativa | Entero | Sí | Origen; referencia lógica al maestro compartido | D-100 |
| Unidad operativa | Texto | Sí | Nombre del maestro al registrar el expediente; no se actualiza al renombrar el maestro | D-100 |
| Área responsable | Texto | Sí | Origen | HTML V14 |
| Reportante | Texto | Sí | Origen | HTML V14 |
| Fecha de gatillado | Fecha | Sí | Sistema | HTML V14 |
| Estado | Referencia a Estado del expediente | Sí | Sistema | HTML V14 |
| Responsable del ACR | Identificador de usuario de Seguridad NOVA | No (obligatorio desde En elaboración) | Origen o Usuario | BITÁCORA TR-03; DECISIÓN D-45 |
| Fecha de primera asignación | Fecha | No | Fecha de Lima del primer registro válido de asignación en ACR | RN-ACR-03 |
| Fecha de última asignación | Fecha | No | Fecha de Lima del último registro válido que asignó o cambió el responsable en ACR | RN-ACR-03 |
| Plazo de elaboración en días calendario | Entero | Sí | Sistema (parámetro del origen) | DEF. ANALISTA 03/12/2026 |
| Fecha límite del ACR | Fecha | Sí | Sistema | HTML V14 |
| Fecha del primer envío de propuesta | Fecha | No | Sistema | HTML V14 |
| Fecha del último envío de propuesta | Fecha | No | Sistema | HTML V14 |
| Motivo de devolución vigente | Texto largo | No | Usuario | HTML V14 |
| Aprobador del plan | Referencia a Persona | No | Sistema | HTML V14 |
| Fecha de aprobación del plan | Fecha | No | Sistema | HTML V14 |
| Fecha de cierre | Fecha | No | Sistema | HTML V14 |

**Identificadores:** clave primaria interna; clave única de negocio `Código ACR`; clave única compuesta `Sistema de origen` más `Referencia de origen`. [BITÁCORA TR-02]

**Relaciones:**

- Con Origen: N:1, obligatoria.
- Con Enfoque: N:1, opcional hasta que se determine según RN-ACR-IO-22.
- Con Análisis del problema: 1:1, el análisis existe desde En elaboración.
- Con Asignación: 1:N, obligatoria desde En elaboración.
- Con Nodo de causa y Relación de causa: 1:N, el mapa pertenece al expediente.
- Con Causa raíz: 1:N.
- Con Envío de propuesta y Decisión sobre la propuesta: 1:N.
- Con Programación de eficacia: 1:0..1, solo para SIGTASA Calidad.
- Con Acción (BC02): 1:N, las acciones existen desde que el Responsable del ACR las registra.
- Con Evento del historial: 1:N, obligatoria.
- Con Contexto del origen: 1:0..1.

**Invariantes:**

- Un expediente tiene exactamente un sistema de origen y una referencia de origen, y esa pareja no se repite. (RN-ACR-IO-01)
- La fecha límite del ACR es la fecha de gatillado más el plazo de elaboración en días calendario. (RN-ACR-IO-07)
- Un expediente Cerrado no admite cambios en el análisis, el plan ni las evidencias. (RN-ACR-26)
- El responsable del ACR no aprueba su propio análisis. (RN-ACR-21)
- La fecha de aprobación del plan existe solo si el estado es En ejecución o Cerrado. (RN-ACR-22)

**Ciclo de vida:**

Recorrido normal:

1. El origen deriva el caso y el módulo lo registra como Pendiente de asignación, o como En elaboración si el caso llega con un identificador de responsable válido (RN-ACR-IO-03).
2. El Coordinador ACR asigna al Responsable del ACR y el expediente queda En elaboración.
3. El Responsable del ACR elabora el análisis y el plan, y envía la propuesta; el expediente queda Pendiente de aprobación.
4. Quien asignó al responsable aprueba la propuesta; el expediente queda En ejecución.
5. Las acciones se completan en BC02; cuando todas están completas, el expediente queda Cerrado.

Estados:

| Código | Estado | Significado | Efecto sobre acciones, plazos y avisos |
|---|---|---|---|
| assign | Pendiente de asignación | El caso llegó sin responsable válido | Aviso al Coordinador ACR: Nuevo ACR por asignar |
| draft | En elaboración | El Responsable del ACR elabora la propuesta | Aviso al responsable: ACR asignado para elaborar; corre el plazo de elaboración |
| review | Pendiente de aprobación | La propuesta espera revisión | Aviso a los coordinadores habilitados según RN-ACR-24: Propuesta pendiente de aprobación |
| observed | Observado | La propuesta fue devuelta con un motivo | Aviso al responsable: Propuesta devuelta |
| running | En ejecución | El plan está aprobado y las acciones se ejecutan | Habilita carga y revisión de evidencias |
| closed | Cerrado | Todas las acciones están completas | El resultado se retorna al origen |

Transiciones permitidas:

| Paso | Desde | Hacia | Evento o condición | Regla |
|---|---|---|---|---|
| 1 | (ninguno) | assign | Caso derivado sin responsable válido | RN-ACR-IO-03 |
| 1 | (ninguno) | draft | Caso derivado con responsable válido, incluido el predeterminado por área en SHO | RN-ACR-IO-03, RN-ACR-IO-04 |
| 2 | assign | draft | Primera asignación válida en el módulo o comunicada por SIGTASA Calidad; aviso al nuevo responsable | RN-ACR-02, RN-ACR-IO-20, RN-ACR-30 |
| 2 | draft | draft | Responsable reasignado | RN-ACR-02 |
| 3 | draft | review | Propuesta enviada | RN-ACR-19 |
| 3 | observed | review | Propuesta reenviada | RN-ACR-19 |
| 4 | review | running | Propuesta aprobada | RN-ACR-22 |
| 4 | review | observed | Propuesta devuelta | RN-ACR-23 |
| 4 | observed | observed | Responsable reasignado | RN-ACR-02 |
| 5 | running | closed | Todas las acciones completas | RN-ACR-26 |

Estados terminales:

| Estado | Condición |
|---|---|
| closed | No admite transiciones de salida. La verificación de eficacia ocurre en el origen y no reabre el expediente. |

Diagrama de estados:

![Estados del expediente ACR](diagramas/drawio/03a_acr_estados_expediente.png)

**Operaciones clave:** recibir el caso, asignar o reasignar, enviar la propuesta, aprobar, devolver, cerrar, consultar, imprimir el formato, exportar.

#### Asignación

**Definición:** registro de cada vez que un Coordinador ACR asigna o reasigna al Responsable del ACR, o de cada vez que el origen entrega el caso con responsable. [BITÁCORA TR-03]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Responsable asignado | Referencia a Persona | Sí | Usuario u Origen | HTML V14 |
| Responsable anterior | Referencia a Persona | No | Sistema | HTML V14 |
| Quién asigna | Referencia a Persona o al sistema de origen | Sí | Sistema | DEF. ANALISTA 03/12/2026 |
| Fecha de asignación | Fecha | Sí | Sistema | HTML V14 |
| Vía de asignación | Texto (Recibido del origen, Asignado en el módulo, Predeterminado por área) | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Expediente, obligatoria.

**Invariantes:** el responsable asignado es distinto del anterior (RN-ACR-02); el registro no se modifica una vez creado (RN-ACR-27).

**Ciclo de vida:** el registro se crea una vez y no cambia de estado.

**Operaciones clave:** crear, consultar.

#### Análisis del problema

**Definición:** contenido del Formato ACR que describe el problema y su contexto. [BITÁCORA TR-05]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Tema | Texto | Sí | Usuario (por defecto el título) | HTML V14 |
| Zona | Texto | Sí | Usuario (por defecto el área) | HTML V14 |
| Fecha de inicio del análisis | Fecha | Sí al enviar | Usuario | HTML V14 |
| Equipo o máquina | Texto | No | Usuario | HTML V14 |
| Código SAP del equipo | Texto | No | Usuario | HTML V14 |
| Otra pérdida (¿cuál?) | Texto | No | Usuario | HTML V14 |
| Ceros y pérdidas | Lista de Cero defectos, Cero accidentes, Cero averías | No | Usuario | HTML V14 |
| ¿Qué? · WHAT | Texto largo | Sí para guardar | Usuario | HTML V14 |
| ¿Dónde? · WHERE | Texto largo | Sí para guardar | Usuario | HTML V14 |
| ¿Cuándo? · WHEN | Texto largo | Sí para guardar | Usuario | HTML V14 |
| ¿Cómo? · HOW | Texto largo | Sí para guardar | Usuario | HTML V14 |
| ¿Cuál? · WHICH (frecuencia) | Texto largo | Sí para guardar | Usuario | HTML V14 |
| ¿Quién? · WHO | Texto largo | Sí para guardar | Usuario | HTML V14 |
| Descripción del problema (fenómeno) | Texto largo | Sí al enviar | Usuario o Sistema | HTML V14 |
| Acciones inmediatas | Texto largo | No | Usuario | HTML V14 |
| Efecto (solo SHO) | Texto largo | No | Usuario | BITÁCORA SHO-02 |
| Inicio de avería | Fecha y hora | No | Usuario | HTML V14 |
| Fin de avería | Fecha y hora | No | Usuario | HTML V14 |
| Persona que repara | Texto | No | Usuario | HTML V14 |
| Área de reparación | Texto | No | Usuario | HTML V14 |
| Número de aviso | Texto | No | Usuario | HTML V14 |
| Número de orden | Texto | No | Usuario | HTML V14 |
| Validación de causas habilitada | Booleano | No | Usuario | BITÁCORA MC-05 |
| Documentación complementaria habilitada | Booleano | No | Usuario | HTML V14 |
| Referencias de documentos o enlaces | Texto largo | No | Usuario | HTML V14 |


**Identificadores:** clave primaria interna; clave única `Expediente`.

**Relaciones:** 1:1 con Expediente; 1:N con Integrante del análisis; 1:N con Documento complementario.

**Invariantes:** las seis preguntas del 5W + 1H están completas para guardar el análisis (RN-ACR-05); la descripción del problema es el texto del nodo raíz del mapa (RN-ACR-06).

**Ciclo de vida:** se crea al pasar el expediente a En elaboración; es editable en En elaboración y Observado; es de solo lectura en los demás estados.

**Operaciones clave:** guardar análisis, generar descripción desde el 5W + 1H, cargar ejemplo de análisis (solo prototipo), imprimir.

#### Integrante del análisis

**Definición:** persona del directorio que participó en el análisis. [HTML V14]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Análisis | Referencia | Sí | Sistema | HTML V14 |
| Persona | Referencia a Persona del directorio | Sí | Usuario | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Análisis` más `Persona`.

**Relaciones:** N:1 con Análisis del problema, obligatoria.

**Invariantes:** la persona pertenece al directorio (RN-ACR-14); una persona no se repite en el mismo análisis.

**Ciclo de vida:** se agrega o se retira mientras el análisis es editable.

**Operaciones clave:** agregar integrante, retirar integrante.

#### Nodo de causa

**Definición:** caja del mapa de causas que representa un porqué. [BITÁCORA MC-01, MC-02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Nivel | Entero mayor o igual a 1 | Sí | Sistema | BITÁCORA MC-02 |
| Texto del porqué | Texto largo | Sí al guardar el análisis | Usuario | HTML V14 |
| Es raíz del mapa (conectado al problema) | Booleano | Sí | Sistema | HTML V14 |
| Etiqueta de nivel (por ejemplo 2.1) | Texto | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Expediente; N:M consigo mismo mediante Relación de causa.

**Invariantes:** el nivel de un porqué es siempre posterior al nivel de cada efecto que explica (RN-ACR-08); todo porqué está conectado al problema (RN-ACR-07).

**Ciclo de vida:** se crea, se edita y se elimina mientras el análisis es editable; un nodo cuya causa tiene una acción vinculada no se elimina (RN-ACR-10).

**Operaciones clave:** agregar porqué, conectar, desconectar, reubicar nivel, eliminar.

#### Relación de causa

**Definición:** conexión dirigida entre dos porqués: el origen es el efecto y el destino es su explicación. [HTML V14]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Nodo efecto | Referencia a Nodo de causa | Sí | Usuario | HTML V14 |
| Nodo explicación | Referencia a Nodo de causa | Sí | Usuario | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Nodo efecto` más `Nodo explicación`.

**Relaciones:** N:1 con Nodo de causa, dos veces, obligatorias.

**Invariantes:** no se repite una conexión (RN-ACR-07); la conexión no forma un ciclo (RN-ACR-07); no se profundiza una causa con acción vinculada (RN-ACR-10).

**Ciclo de vida:** se crea y se elimina mientras el análisis es editable.

**Operaciones clave:** conectar, desconectar.

#### Causa raíz

**Definición:** porqué terminal conectado al problema que alimenta el plan de acción. [BITÁCORA MC-04]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Nodo de causa | Referencia | No (causas de registro previo) | Sistema | HTML V14 |
| Texto de la causa | Texto largo | Sí | Sistema | HTML V14 |
| Número de causa | Entero | Sí | Sistema | HTML V14 |
| Medida: Establecer condiciones básicas | Booleano | Sí | Usuario | HTML V14 |
| Medida: Restauración de deterioro | Booleano | Sí | Usuario | HTML V14 |
| Medida: Operación correcta | Booleano | Sí | Usuario | HTML V14 |
| Medida: Mejora puntos de diseño | Booleano | Sí | Usuario | HTML V14 |
| Medida: Entrenamiento | Booleano | Sí | Usuario | HTML V14 |
| Validación habilitada | Booleano | Sí | Usuario | BITÁCORA MC-05 |
| Estado de validación | Texto: Por verificar, Verificada, Descartada | Sí | Usuario | HTML V14 |
| Sustento de la validación | Texto largo | No | Usuario | HTML V14 |
| Evidencia de diagnóstico (referencia o enlace) | Texto largo | No | Usuario | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Expediente` más `Número de causa`.

**Relaciones:** N:1 con Expediente; 1:0..1 con Nodo de causa; 1:N con Acción; 1:N con Documento complementario (archivos de validación).

**Invariantes:** una causa Descartada no es causa raíz ni exige acciones (RN-ACR-12); si cambia el texto de una causa ligada al mapa, su validación se reinicia a Por verificar (RN-ACR-09); una causa Verificada o Descartada tiene sustento, referencia de evidencia o documento (RN-ACR-12).

**Ciclo de vida:** el estado de validación pasa de Por verificar a Verificada o Descartada y puede volver a Por verificar; no tiene estados terminales.

**Operaciones clave:** sincronizar causas desde el mapa, marcar medidas, validar, descartar.

#### Documento complementario

**Definición:** referencia a un archivo que respalda la validación de una causa o la documentación complementaria del análisis. En el prototipo solo se registra el nombre del archivo. [HTML V14]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Causa raíz | Referencia | No | Sistema | HTML V14 |
| Tipo (Documentación complementaria o Validación de causa) | Texto | Sí | Sistema | HTML V14 |
| Nombre del archivo | Texto | Sí | Usuario | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Expediente; N:1 con Causa raíz, opcional.

**Invariantes:** el archivo se retira solo mientras el análisis es editable (RN-ACR-13).

**Ciclo de vida:** se agrega y se retira; sin estados.

**Operaciones clave:** adjuntar, retirar.

#### Envío de propuesta

**Definición:** cada vez que el Responsable del ACR envía o reenvía la propuesta. [HTML V14]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Número de envío | Entero | Sí | Sistema | HTML V14 |
| Enviado por | Referencia a Persona | Sí | Sistema | HTML V14 |
| Fecha de envío | Fecha | Sí | Sistema | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Expediente` más `Número de envío`.

**Relaciones:** N:1 con Expediente; 1:0..1 con Decisión sobre la propuesta.

**Invariantes:** el primer envío fija el hito de presentación del plazo (RN-ACR-19, RN-ACR-20).

**Ciclo de vida:** se crea una vez; no cambia.

**Operaciones clave:** crear, consultar.

#### Decisión sobre la propuesta

**Definición:** resultado de la revisión de un envío: aprobada o devuelta. [EVENTSTORMING #05]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Envío de propuesta | Referencia | Sí | Sistema | HTML V14 |
| Decisión | Texto: Aprobada o Devuelta | Sí | Usuario | HTML V14 |
| Decidido por | Referencia a Persona | Sí | Sistema | HTML V14 |
| Fecha de decisión | Fecha | Sí | Sistema | HTML V14 |
| Motivo de devolución | Texto largo | Sí si es Devuelta | Usuario | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Envío de propuesta`.

**Relaciones:** 1:1 con Envío de propuesta.

**Invariantes:** quien decide no es el responsable del análisis (RN-ACR-21); el motivo de devolución es obligatorio (RN-ACR-23).

**Ciclo de vida:** se crea una vez; no cambia.

**Operaciones clave:** aprobar, devolver.

#### Programación de eficacia

**Definición:** designación de un verificador y una fecha de eficacia para todo el plan. Solo existe para SIGTASA Calidad. La designa el Coordinador ACR de Calidad al aprobar el plan y la modifica durante la ejecución. [BITÁCORA CAL-03] [DEF. ANALISTA 04/12/2026]

El estado de la designación es un dato de presentación calculado según RN-ACR-25; no es un atributo de la entidad. [DEF. ANALISTA 14/12/2026]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Verificador | Referencia a Persona del directorio | Sí | Usuario | HTML V14 |
| Fecha de eficacia | Fecha | Sí | Usuario | HTML V14 |
| Designado por | Referencia a Persona | Sí | Sistema | HTML V14 |
| Fecha de designación | Fecha | Sí | Sistema | HTML V14 |
| Verificador y fecha originales | Texto | No | Sistema | HTML V14 |

Cambios posteriores se guardan en el historial de la programación con los valores anteriores y los nuevos, quién cambió, cuándo y el motivo. [HTML V14] [DEF. ANALISTA 04/12/2026]

**Identificadores:** clave primaria interna; clave única `Expediente`.

**Relaciones:** 1:1 con Expediente (solo Calidad).

**Invariantes:** el verificador es un usuario habilitado del directorio, no necesita ser integrante del análisis y es distinto de todos los ejecutores del plan; la fecha es igual o posterior a la última fecha compromiso vigente de las acciones; no existe antes de la aprobación; el motivo es obligatorio en toda modificación posterior (RN-ACR-25).

**Ciclo de vida:** se crea al aprobar el plan (SIGTASA Calidad); se modifica en ejecución con historial y motivo; con el expediente Cerrado queda solo para consulta.

**Operaciones clave:** designar (al aprobar), modificar (en ejecución).

#### Contexto del origen

**Definición:** datos comunes de contexto que acompañan al caso, según el origen. No sustituye los datos propios del origen. [BITÁCORA TR-02, SHO-02]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Norma | Texto (nombre, versión, cláusula, proceso) | No | Origen | HTML V14 |
| Identificador de auditoría | Texto | No | Origen | HTML V14 |
| Unidad de negocio | Texto | No | Origen | DEF. ANALISTA 04/12/2026 |
| Fuente del hallazgo | Texto | No | Origen | DEF. ANALISTA 04/12/2026 |
| Referencia del antecedente | Texto | No | Origen | DEF. ANALISTA 04/12/2026 |
| Tipo de auditoría | Texto | No | Origen | HTML V14 |
| Agente del monitoreo | Texto | No | Origen | HTML V14 |
| Grupo de exposición similar (GES) | Texto | No | Origen | HTML V14 |
| Nivel de riesgo | Texto | No | Origen | HTML V14 |
| Fecha del monitoreo | Fecha | No | Origen | HTML V14 |
| Fecha de recepción del monitoreo | Fecha | No | Origen | HTML V14 |

**Identificadores:** clave primaria interna; clave única `Expediente`.

**Relaciones:** 1:1 con Expediente.

**Invariantes:** los datos de norma aplican a SIGTASA Calidad y SIGTASA Auditorías; el identificador de auditoría (referencia de auditoría) y el tipo de auditoría, a SIGTASA Auditorías y, cuando corresponda, a SIGTASA Calidad; la unidad de negocio y la fuente del hallazgo, a SIGTASA Calidad; la referencia del antecedente, a un hallazgo de SIGTASA Calidad que es un nuevo tratamiento; los de monitoreo a SHO. Los datos especializados adicionales se consultan en el origen. (RN-ACR-IO-05)

**Ciclo de vida:** se crea con el caso; es de solo lectura.

**Operaciones clave:** crear, consultar.

#### Evento del historial

**Definición:** hecho registrado en el expediente, con su responsable y fecha. [BITÁCORA FL-04]

| Atributo | Tipo | Obligatorio | Origen del dato | Fuente |
|---|---|---|---|---|
| Expediente | Referencia | Sí | Sistema | HTML V14 |
| Etiqueta | Texto | Sí | Sistema | HTML V14 |
| Nombre de quien lo ejecuta (persona, origen o Módulo ACR) | Texto | Sí | Sistema | HTML V14 |
| Fecha | Fecha | Sí | Sistema | HTML V14 |
| Comentario | Texto largo | No | Sistema o Usuario | HTML V14 |

**Identificadores:** clave primaria interna.

**Relaciones:** N:1 con Expediente.

**Invariantes:** no se modifica ni se elimina (RN-ACR-27).

**Ciclo de vida:** se crea una vez.

**Operaciones clave:** registrar, consultar.

### 3.1.3 Objetos de valor

| Objeto de valor | Atributos | Regla |
|---|---|---|
| Referencia de origen | Sistema de origen, referencia, clasificación, forma de registro | Se compara por valor; no cambia (RN-ACR-IO-01) |
| Plazo de elaboración | Días calendario, fecha de gatillado, fecha límite | La fecha límite es la fecha de gatillado más los días (RN-ACR-IO-07) |
| Pregunta 5W + 1H | Clave (what, where, when, how, frequency, who), etiqueta, ayuda | Seis preguntas fijas |
| Medida para cero fallas | Una de cinco medidas | Lista fija |
| Nivel de porqué | Entero desde 1, etiqueta `nivel.orden` | Se calcula; el orden es la posición por orden de creación entre los porqués del nivel y se recalcula al reubicar (RN-ACR-08) |

Textos de las seis preguntas del 5W + 1H: [HTML V14]

| Clave | Etiqueta | Ayuda |
|---|---|---|
| what | ¿Qué? · WHAT | ¿Qué hace evidente el problema? ¿En qué se manifiesta el inconveniente? |
| where | ¿Dónde? · WHERE | ¿En qué lugar, sitio o parte ocurre el problema? |
| when | ¿Cuándo? · WHEN | ¿Cuándo ocurrió? ¿Bajo qué circunstancias? |
| how | ¿Cómo? · HOW | ¿Cómo se presenta el problema? ¿Cómo difiere de la situación normal? |
| frequency | ¿Cuál? · WHICH | ¿Cuál es la frecuencia del problema? |
| who | ¿Quién? · WHO | ¿Quién lo está haciendo? ¿Quién debe hacerlo? |

### 3.1.4 Reglas de negocio del dominio

| ID | Regla | Tipo | Fuente | Estado |
|---|---|---|---|---|
| RN-ACR-01 | El expediente tiene seis estados (Pendiente de asignación, En elaboración, Pendiente de aprobación, Observado, En ejecución, Cerrado) y solo cambia por las transiciones de la tabla del ciclo de vida. | Política | HTML V14; EVENTSTORMING #02 a #09 | Firme |
| RN-ACR-02 | Solo el Coordinador ACR del origen asigna o reasigna al Responsable del ACR, y solo cuando el expediente está Pendiente de asignación, En elaboración u Observado. El responsable elegido pertenece al directorio y es distinto del actual; en caso contrario el sistema rechaza con "Selecciona un responsable válido." o "Selecciona un responsable diferente.". | Validación | HTML V14 | Firme |
| RN-ACR-03 | Al registrar la primera asignación válida, el módulo guarda la fecha de Lima del registro como primera y última asignación, también si el responsable llega del origen. Mientras no haya asignación válida, ambas fechas quedan vacías. Si cambia el responsable, se conserva la primera fecha y se actualiza solo la última con la fecha de Lima del cambio. El plazo de elaboración nace con el gatillado y no se reinicia al asignar o reasignar. | Política | HTML V14; BITÁCORA TR-04; DEF. ANALISTA 10/12/2026 | Firme |
| RN-ACR-04 | Solo el Responsable del ACR asignado edita el análisis, y solo cuando el expediente está En elaboración u Observado. En los demás estados el Formato ACR es de solo lectura. | Validación | HTML V14 | Firme |
| RN-ACR-05 | Para guardar el análisis las seis preguntas del 5W + 1H están completas; si falta alguna, el sistema muestra "Completa las preguntas del 5W + 1H." y no guarda. El 5W + 1H completo se guarda y registra en el historial aun cuando todavía no exista un mapa de causas. Si se guarda un mapa editado, aplica RN-ACR-07; para enviar la propuesta se mantienen los requisitos de RN-ACR-17. | Validación | HTML V14; [DEF. ANALISTA 16/12/2026]; D-91 | Firme |
| RN-ACR-06 | La descripción del problema (fenómeno) se escribe a mano o se genera como borrador editable desde el 5W + 1H. El botón concatena, en orden, «¿Qué?», «¿Dónde?», «¿Cuándo?», «¿Cómo?», «¿Cuál?» y «¿Quién?»: cada etiqueta va seguida de un espacio y su respuesta sin espacios iniciales ni finales, y los segmentos se separan con espacio, punto medio y espacio (« · »). Omite respuestas vacías. Si todas están vacías, informa «Completa las preguntas del 5W + 1H.» y no cambia la descripción. Si ya hay descripción, pide confirmación antes de reemplazarla; al cancelar la conserva. Generar no guarda el análisis ni elimina el requisito de completar las seis respuestas al guardar (RN-ACR-05). La descripción es el texto del nodo raíz del mapa. | Política | HTML V14; DEF. ANALISTA 14/12/2026 | Firme |
| RN-ACR-07 | Para guardar el mapa, debe existir al menos un porqué conectado al problema y todos los porqués deben tener texto y ser alcanzables desde el problema. Al confirmar la eliminación se quita solo el porqué seleccionado y sus conexiones; al desconectar se quita solo la conexión elegida. No se borran otros porqués ni sus conexiones entre sí. Si conservan otra ruta al problema, siguen conectados; si pierden todas las rutas, se conservan en el borrador con la marca "Sin conexión al problema". No se guarda hasta reconectarlos o retirarlos expresamente, sujeto a RN-ACR-10. No se acepta una conexión repetida ("La conexión ya existe.") ni una conexión que cierre un ciclo ("Esta conexión formaría un ciclo causal. No es posible reubicar los niveles conservando todas esas relaciones."). Un porqué no se conecta consigo mismo ("Selecciona otro porqué."). | Validación | HTML V14; BITÁCORA MC-01; DEF. ANALISTA 14/12/2026 | Firme |
| RN-ACR-08 | Un porqué debe quedar en un nivel posterior al de todos los efectos que explica. Si al conectar un porqué su nivel es igual o anterior al de un efecto relacionado, se mueve al nivel siguiente al del efecto más profundo que explica. Al reubicar un porqué, la cascada ajusta únicamente los porqués que lo explican y, sucesivamente, los que explican a estos, solo si no cumplen la misma condición. Los efectos del porqué reubicado no cambian de nivel y se conservan todas las conexiones. El actor también puede cambiar el nivel de un porqué desde el campo de nivel de su caja: el nivel mínimo es el siguiente al del efecto más profundo que explica, o 1 si el porqué está conectado al problema y no explica a ningún otro, o 2 en los demás casos. Si el nivel elegido es menor que el mínimo, el porqué conserva su nivel y el sistema informa "El nivel debe ser posterior a sus efectos relacionados.". La etiqueta `nivel.orden` se recalcula tras cada reubicación: el orden es la posición según el orden de creación entre los porqués del mismo nivel. El análisis no se vuelve a registrar. El sistema informa "Nivel actualizado; conexiones conservadas." | Cálculo | HTML V14; BITÁCORA MC-03; DEF. ANALISTA 04/12/2026; D-79 | Firme |
| RN-ACR-09 | Las causas raíz son los porqués terminales alcanzables desde el problema que tienen texto, sin contar las causas Descartadas: un porqué que solo explica causas Descartadas es causa raíz, y uno que además explica un porqué no descartado no lo es. Una causa Descartada se conserva en el mapa y en la tabla de causas para dejar trazabilidad. Una causa conserva su identificador mientras no cambie su texto; si cambia el texto, la validación vuelve a Por verificar. No se pierden causas con acciones vinculadas. Un nodo del mapa se vincula como máximo a una causa raíz; esto no restringe las causas de registro previo sin nodo (D-106). | Cálculo | BITÁCORA MC-04; HTML V14; DEF. ANALISTA 04/12/2026 | Firme |
| RN-ACR-10 | Se bloquea de inmediato profundizar o eliminar directamente una causa con acciones vinculadas, con "Retira o reasigna la acción vinculada antes de profundizar esta causa." o "Retira o reasigna las acciones vinculadas antes de eliminar esta causa.", respectivamente. Al guardar, si una causa con acciones sigue presente pero ya no es terminal según RN-ACR-09 o quedó desconectada, se rechaza el guardado con "Hay causas con acciones que ya no son terminales o están desconectadas. Revisa el mapa o las acciones.". Si una acción sigue vinculada a una causa ausente en la tabla resultante, se rechaza el guardado con "Conserva las causas que tienen acciones vinculadas.". Si devolver una causa Descartada a otro estado haría que un porqué con acciones deje de ser causa raíz, el sistema muestra "Retira o reasigna la acción vinculada antes de profundizar esta causa." y la causa sigue Descartada. | Validación | HTML V14; DEF. ANALISTA 04/12/2026; DEF. ANALISTA 14/12/2026 | Firme |
| RN-ACR-11 | Cada causa lleva cinco marcas independientes: Establecer condiciones básicas, Restauración de deterioro, Operación correcta, Mejora puntos de diseño y Entrenamiento. | Validación | HTML V14 | Firme |
| RN-ACR-12 | La validación de la causa raíz es opcional. Estados: Por verificar, Verificada y Descartada. Una causa Verificada o Descartada exige al menos uno de estos tres datos: sustento escrito, referencia de evidencia o documento adjunto ("Registra el sustento o evidencia de las causas verificadas o descartadas."). La causa Descartada se conserva en el mapa y en la tabla con su sustento para trazabilidad, no es causa raíz, no exige acciones y no se puede descartar si tiene acciones vinculadas ("Reasigna las acciones vinculadas antes de descartar una causa."); el porqué que solo explica causas Descartadas pasa a ser causa raíz (RN-ACR-09). Desactivar la validación, previa confirmación, retira su sustento escrito, su referencia de evidencia y sus documentos adjuntos, y devuelve la causa a Por verificar si RN-ACR-10 lo permite. No afecta las evidencias del plan ni la documentación complementaria. Al cancelar o si RN-ACR-10 impide el cambio, se conserva la validación tal como estaba. La validación no equivale a la evaluación de eficacia. | Validación | BITÁCORA MC-05; HTML V14; DEF. ANALISTA 04/12/2026; DECISIÓN D-60 | Firme |
| RN-ACR-13 | La documentación complementaria (referencias, enlaces y nombres de archivos) es opcional y se habilita con un control. | Política | HTML V14 | Firme |
| RN-ACR-14 | Los integrantes del análisis se eligen del directorio por nombre o cargo; si el texto no coincide, el sistema informa "Selecciona un nombre o cargo del directorio.". | Validación | HTML V14 | Firme |
| RN-ACR-15 | La sección Datos de avería está disponible en todos los orígenes y es opcional. Se muestra contraída mientras no tiene información y expandida cuando ya tiene datos registrados. El Responsable del ACR la despliega y completa en los estados En elaboración y Observado. Sus datos se muestran en la consulta del expediente y en su impresión. No depende del sistema de origen ni de la clasificación de origen, y el módulo no exige que el origen envíe una clasificación Avería. El campo Efecto aparece solo en SHO. El módulo no tiene Anexo de incidentes y accidentes: la información propia del evento la gestiona SIGTASA SSOMA. | Política | HTML V14; BITÁCORA SHO-02; DEF. ANALISTA 04/12/2026 | Nuevo NOVA |
| RN-ACR-16 | Una acción tiene descripción, causa, plazo de acción (Corto, Mediano o Largo), tipo de acción (Correctiva, Preventiva o Mejoramiento), responsable y fecha compromiso. Al crear o editar la acción, si se informa la fecha de inicio, el compromiso debe ser igual o posterior ("La fecha de ejecución debe ser igual o posterior a la de inicio."). El inicio es obligatorio solo en SHO (RN-ACR-SA-26). El compromiso inicial no se limita por la fecha actual, el gatillado, la aprobación ni el vencimiento de presentación del expediente. Si el inicio se registra automáticamente al cargar la primera evidencia, aplica RN-ACR-SA-26. En SHO la acción incluye el tipo de control (EPP, Administrativo, Ingeniería, Sustitución o Eliminación). Para registrar la primera acción debe existir al menos una causa ("Primero registra una causa"). | Validación | HTML V14; BITÁCORA TR-06; DECISIÓN D-61 | Firme |
| RN-ACR-17 | Para enviar la propuesta: el 5W + 1H y la descripción están guardados; la fecha de inicio del análisis está registrada; el mapa tiene al menos un porqué conectado y todos los porqués tienen texto y conexión; existe al menos una causa no descartada; cada causa no descartada tiene al menos una acción; cada acción tiene responsable, fecha y causa existente; en SHO cada acción tiene tipo de control y fecha de inicio; en SIGTASA Calidad no se exige la designación de eficacia para enviar, porque la hace el Coordinador ACR al aprobar (RN-ACR-25). Si algo falta, el sistema muestra "Completar la propuesta" con el detalle. | Validación | HTML V14 | Firme |
| RN-ACR-18 | Los cambios sin guardar del mapa, de las causas, del análisis o de los complementos bloquean el envío con los avisos "Cambios del mapa sin guardar", "Cambios de causas sin guardar", "Análisis sin guardar" o "Complementos sin guardar". | Validación | HTML V14 | Firme |
| RN-ACR-19 | Al enviar o reenviar, el expediente pasa a Pendiente de aprobación, se registra la fecha de envío y el primer envío fija la fecha del primer envío. Se avisa a todos los coordinadores habilitados para revisar esa propuesta según RN-ACR-24. | Política | HTML V14; EVENTSTORMING #04 | Firme |
| RN-ACR-20 | El estado del plazo de presentación es: Dentro del plazo, Vence hoy, Vencido (sin primer envío y fecha límite anterior al corte), Presentado en plazo o Presentado fuera de plazo (según el primer envío frente a la fecha límite). Todo origen tiene plazo de elaboración mayor que 0 (RN-ACR-IO-07), por lo que no existe un estado sin plazo. | Cálculo | HTML V14 | Firme |
| RN-ACR-21 | Revisa la propuesta quien corresponde según RN-ACR-24 (en el prototipo V14, el Coordinador ACR del origen), solo en estado Pendiente de aprobación y nunca su propio análisis ("No puedes aprobar tu propio análisis."). El sistema vuelve a validar RN-ACR-24 y el estado al confirmar la aprobación o devolución. Si el actor ya no está habilitado, impide la operación. Si la propuesta ya fue procesada, el sistema informa "La propuesta ya fue procesada.". | Validación | HTML V14 | Firme |
| RN-ACR-22 | La aprobación pasa el expediente a En ejecución, registra aprobador y fecha, fija la fecha original de cada acción igual a su compromiso y habilita la ejecución. No modifica las fechas de inicio. En SHO genera un control por acción. | Política | HTML V14; EVENTSTORMING #05 | Firme |
| RN-ACR-23 | La devolución exige un motivo ("Escribe el motivo de devolución."), pasa el expediente a Observado y deja el motivo visible al Responsable del ACR hasta el siguiente envío. | Validación | HTML V14 | Firme |
| RN-ACR-24 | Revisa (aprueba o devuelve) el Coordinador ACR del origen que realizó la última asignación o reasignación vigente en el módulo, siempre que tenga autorización efectiva sobre el expediente y no sea el Responsable del ACR (RN-ACR-21 y RN-ACR-31). Si la asignación vigente fue recibida del origen o predeterminada por área en SHO, o si quien realizó la última asignación en el módulo perdió su autorización o es el responsable del análisis, puede revisar cualquier otro Coordinador ACR del origen con autorización efectiva sobre el expediente, excepto el responsable del análisis. Se determina el conjunto habilitado a partir del último registro del historial de asignaciones y de Seguridad NOVA; en caso de varias asignaciones el mismo día, prevalece el último registro de asignación creado. Si ningún coordinador está habilitado, la propuesta permanece Pendiente de aprobación hasta que exista un usuario habilitado. La primera decisión válida se registra y excluye cualquier decisión posterior del mismo envío. Una misma persona puede tener los perfiles de Coordinador ACR y de Coordinador evaluador Local, como ocurre con el Responsable Local de SIGTASA Calidad y de SIGTASA Auditorías, que es una denominación de negocio y no un perfil del módulo (RN-ACR-31). | Política | DEF. ANALISTA 03/12/2026; BITÁCORA FL-01; DECISIÓN D-46 | Nuevo NOVA |
| RN-ACR-25 | La programación de eficacia de SIGTASA Calidad tiene un verificador y una fecha para todo el plan. Solo la designa y la modifica el Coordinador ACR de SIGTASA Calidad; el Responsable del ACR no la designa y envía la propuesta sin ella. La designación es obligatoria para aprobar: al aprobar, el sistema pide el verificador y la fecha y solo confirma la aprobación y habilita la ejecución del plan si la designación es válida; al devolver la propuesta no se exige. No se agrega un estado al expediente. Por estado: Pendiente de aprobación, el Coordinador ACR de Calidad designa como parte de la aprobación y no como operación independiente; En ejecución, el Coordinador ACR de Calidad modifica el verificador o la fecha con motivo; Pendiente de asignación, En elaboración, Observado y Cerrado, nadie designa ni modifica y no se muestran las opciones; el Responsable del ACR, el Coordinador ACR global y los coordinadores de otros orígenes no designan en ningún estado. Es válida si el verificador es un usuario habilitado del directorio, no necesita ser integrante del análisis y es distinto de todos los ejecutores del plan; si la fecha es igual o posterior a la última fecha compromiso vigente; y si el plan tiene al menos una acción. El panel calcula "Estado de la designación": muestra "Designación registrada" si la designación vigente es válida y "Pendiente de designación o ajuste" si falta o no es válida. El valor no se guarda, no representa la eficacia y no confirma que Calidad haya recibido el retorno. Toda modificación exige motivo, se rechaza si no cambia nada, conserva en el historial los valores anteriores y los nuevos, el usuario, la fecha y el motivo, y no reabre ni vuelve a aprobar el ACR, no cambia las fechas compromiso ni la fecha de presentación. Si durante la operación cambia el estado o se pierde una condición de autorización, el sistema rechaza el guardado, conserva la designación vigente y muestra "La designación ya no puede modificarse desde el ACR.". Con el expediente Cerrado la designación queda solo para consulta. El verificador distinto por acción es backlog. | Validación | BITÁCORA CAL-03, CAL-04; HTML V14; DEF. ANALISTA 04/12/2026; DECISIÓN D-62 | Firme |
| RN-ACR-26 | El expediente pasa a Cerrado automáticamente cuando todas las acciones están Completadas y existe al menos una acción. Se registra la fecha de cierre y se comunica el resultado al origen. El cierre no declara eficaz el hallazgo y no espera la verificación de eficacia. | Política | DEF. ANALISTA 03/12/2026 · Cierre del ACR; BITÁCORA FL-06, FL-07; EVENTSTORMING #09 | Nuevo NOVA |
| RN-ACR-27 | El historial del expediente registra cada hecho con etiqueta, nombre, fecha y comentario, se lista del más reciente al más antiguo y no se modifica ni se elimina. Al guardar el análisis correctamente registra «Análisis guardado». Al confirmar y completar el retiro de una acción registra «Acción retirada», con la descripción de la acción como comentario. Los intentos fallidos y los retiros cancelados no generan estos hechos. | Política | HTML V14; DEF. ANALISTA 14/12/2026 | Firme |
| RN-ACR-28 | Visibilidad: el Coordinador ACR global ve todos los expedientes; el Coordinador ACR de un origen ve los de su origen; el Responsable del ACR ve los que tiene asignados; el Responsable de acción ve los expedientes con plan aprobado y acciones asignadas a él; el Coordinador evaluador ve los expedientes con plan aprobado cuyo origen tiene su nivel de revisión. | Política | HTML V14 | Firme |
| RN-ACR-29 | En esta versión los perfiles se simulan con un selector que activa un perfil a la vez; los perfiles de prueba son ilustrativos y no equivalen a un permiso corporativo aprobado. La autenticación, los perfiles y los permisos reales los provee Seguridad NOVA. | Política | ESTÁNDAR FUNCIONAL NOVA §8; ACR-IC Q9 | Firme |
| RN-ACR-30 | Cada perfil recibe avisos de las tareas que le corresponden: nuevo ACR por asignar, propuesta pendiente de aprobación, plazo de ACR vencido, ACR asignado para elaborar, propuesta devuelta, reprogramación pendiente de evaluación, evidencia por revisar, y pendiente de evidencia, pendiente de envío o evidencia observada para el Responsable de acción. El aviso "Propuesta pendiente de aprobación" se dirige a los usuarios habilitados por RN-ACR-24 y se muestra únicamente mientras sigan habilitados y la propuesta siga Pendiente de aprobación. El aviso "Plazo de ACR vencido" se dispara cuando el estado del plazo de presentación del expediente es Vencido (RN-ACR-20): sin primer envío y con la fecha límite anterior al corte. Llega al Responsable del ACR asignado, con el expediente En elaboración u Observado, y al Coordinador ACR del origen del expediente, incluso con el expediente Pendiente de asignación; no llega al Coordinador ACR global, a los coordinadores de otros orígenes, al Responsable de acción ni al Coordinador evaluador. Se muestra en las notificaciones mientras el estado sea Vencido, desaparece cuando el Responsable del ACR envía la propuesta por primera vez y no bloquea ninguna operación. | Política | HTML V14; DEF. ANALISTA 04/12/2026 | Firme |
| RN-ACR-31 | Un usuario puede tener más de un perfil del módulo: Seguridad NOVA admite varias asignaciones de perfil por usuario, cada una con su vigencia. Un administrador de Seguridad con alcance administrativo sobre el módulo ACR define esas asignaciones, por ejemplo los perfiles de Coordinador ACR y Coordinador evaluador Local para un Responsable Local. El acceso efectivo se resuelve en Seguridad con el usuario, el perfil vigente, el rol vigente, el permiso vigente, la interfaz y la acción, considerando las exclusiones y excepciones vigentes; sin ellas, los permisos son la unión de los de sus perfiles. Las reglas de separación de funciones aplican a la persona y no al perfil: nadie aprueba su propio análisis, ni revisa la evidencia de una acción suya, ni evalúa su propia solicitud de reprogramación. El módulo no crea una gestión de perfiles propia. | Política | SEGURIDAD §1 y §2; DEF. ANALISTA 03/12/2026; ESTÁNDAR FUNCIONAL NOVA §8 | Nuevo NOVA |
| RN-ACR-32 | Mis pendientes de la bandeja lista los expedientes que requieren una acción del usuario según su perfil. Coordinador ACR de origen: los Pendientes de asignación, los Pendientes de aprobación que puede revisar según RN-ACR-24, los que tienen el plazo de presentación Vencido (RN-ACR-20) y los que tienen una solicitud de reprogramación pendiente de evaluar. Responsable del ACR: los asignados a él en En elaboración u Observado. Responsable de acción: los En ejecución con al menos una acción asignada a él que no está Completada. Coordinador evaluador: los En ejecución con al menos una evidencia Pendiente de revisión en su nivel, de una acción cuyo responsable no es él. El Coordinador ACR global solo consulta: al abrir la bandeja o limpiar filtros ve los expedientes visibles de los cuatro orígenes sin filtros iniciales y solo obtiene una lista de Mis pendientes vacía si selecciona ese filtro manualmente. Quien tiene varios perfiles ve la unión de los criterios (RN-ACR-31). Las tarjetas de resumen de la bandeja son filtros por estado: el Coordinador ACR, de origen o global, ve Pendientes de asignación, Pendientes de aprobación, En ejecución y Cerrados; los demás perfiles, incluido el Coordinador evaluador, ven Mis pendientes en lugar de Pendientes de asignación; un usuario con el perfil Coordinador ACR ve las tarjetas de coordinador. Cada tarjeta cuenta los expedientes visibles que cumplen su estado o criterio, y el filtro Mis pendientes de la lista Estado está disponible para todos los perfiles. Los contadores de la pantalla Mis pendientes (P02) son solo informativos y no filtran. | Política | HTML V14; DEF. ANALISTA 04/12/2026; [DEF. ANALISTA 16/12/2026]; D-96 | Nuevo NOVA |
| RN-ACR-33 | La bandeja ofrece nueve criterios: Buscar ACR, Sistema de origen, Estado, Responsable del ACR, Enfoque, Unidad operativa, Área responsable, Período de gatillado (Desde y Hasta, inclusivos) y Cumplimiento del plazo de presentación (RN-ACR-20). Los criterios se combinan por intersección dentro del ámbito de visibilidad del usuario (RN-ACR-28). Los extremos vacíos del período no limitan la consulta por ese lado; si ambos están vacíos se incluye todo el histórico accesible que cumpla los demás filtros. Se rechaza un rango invertido sin cambiar los resultados de la última búsqueda válida. Unidad y Área se ofrecen a partir de los expedientes visibles y el Área se acota al seleccionar Unidad. Enfoque admite las tres categorías del catálogo y la opción de consulta Sin enfoque informado para valores nulos (RN-ACR-IO-22). El usuario configura qué filtros muestra y sus columnas visibles, orden y una columna fijada, con restablecimiento de la presentación predeterminada. Ocultar un filtro activo conserva el criterio aplicado y lo muestra en el resumen de filtros activos, desde donde se puede retirar; Limpiar filtros restablece los criterios iniciales del perfil. La personalización no altera permisos, datos ni orden de registros y se conserva durante la sesión, incluida la paginación y los reintentos. | Política | DECISIÓN D-47; ESTÁNDAR UX NOVA §8 y §9 | Nuevo NOVA |

**Autoasignación (RN-ACR-02).** El Coordinador ACR del origen puede asignarse o reasignarse como responsable solo si tiene autorización efectiva para elaborar el expediente y, al confirmar, existe otro Coordinador ACR del mismo origen con autorización efectiva para revisar la propuesta. El responsable nunca revisa su propio análisis; al enviar se vuelve a determinar quién puede revisar según RN-ACR-24. [DEF. ANALISTA 14/12/2026]

**Búsqueda por texto (RN-ACR-33).** Buscar ACR admite coincidencia parcial en el código ACR, el título del expediente o la referencia de origen, sin distinguir mayúsculas ni tildes. El nombre del sistema se consulta con su filtro específico. [DEF. ANALISTA 14/12/2026]

**Orden de la bandeja y de la exportación (RN-ACR-33).** Se ordenan los expedientes visibles que cumplen los filtros por fecha de gatillado descendente y, si coinciden en la fecha, por consecutivo numérico ACR descendente. El orden se aplica antes de paginar y se conserva en la exportación (RN-ACR-SA-24). [DEF. ANALISTA 14/12/2026]

**Navegación de avisos (RN-ACR-30).** «Abrir» lleva al expediente, acción o evidencia del aviso según el destino y el filtro del Anexo D. Antes de navegar o abrir un diálogo, el sistema comprueba el acceso y las condiciones vigentes de la operación. Abrir un aviso no ejecuta la tarea. [DEF. ANALISTA 14/12/2026] [D-64]

### 3.1.5 Eventos del dominio

| Evento | Qué lo dispara | Consumidores | Consecuencia | Payload conceptual |
|---|---|---|---|---|
| Expediente recibido | El origen deriva un caso | BC01, EXT04 | Se crea el expediente y se avisa al Coordinador ACR o al responsable | Código ACR, origen, referencia, responsable opcional |
| Responsable asignado | Asignación o reasignación | BC01, EXT04 | El expediente queda En elaboración y se avisa al responsable | Código ACR, responsable, quién asigna |
| Propuesta enviada | Envío del Responsable del ACR | BC01, EXT04 | El expediente queda Pendiente de aprobación y los coordinadores habilitados reciben un aviso (RN-ACR-24) | Código ACR, número de envío, fecha |
| Propuesta aprobada | Aprobación | BC01, BC02, BC03 | El expediente queda En ejecución; en SHO se generan controles; en Calidad se designa el verificador y se pone a disposición el plan aprobado | Código ACR, aprobador, fecha, acciones y, en Calidad, verificador y fecha de eficacia |
| Propuesta devuelta | Devolución con motivo | BC01, EXT04 | El expediente queda Observado | Código ACR, motivo |
| Verificador designado | Designación al aprobar o modificación en ejecución en Calidad | BC01, BC03 | Se registra la designación y se comunica a Calidad con la aprobación y al cierre | Código ACR, verificador, fecha |
| ACR cerrado | Todas las acciones completas | BC03 | El expediente queda Cerrado y se retorna el resultado | Código ACR, fecha de cierre, resultado |
