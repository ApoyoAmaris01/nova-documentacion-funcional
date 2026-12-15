# 2. Visión del dominio

## 2.1 Mapa de contextos

### 2.1.1 Bounded contexts del módulo

El módulo se divide en tres contextos delimitados propios y cuatro contextos externos. Los dos primeros contextos propios provienen del modelo de dominio del EventStorming; el tercero separa la responsabilidad de integrar con los sistemas de origen para que ni el análisis ni el seguimiento dependan de los datos propios de cada origen. [EVENTSTORMING Modelo de dominio] [DEF. ANALISTA 03/12/2026 · Contexto de integración]

| Código | Contexto | Tipo | Responsabilidad |
|---|---|---|---|
| BC01 | Expediente ACR (Análisis y aprobación) | Núcleo | Agrupa la referencia del origen, el problema, las causas raíz y el plan; gestiona la propuesta, su aprobación o devolución y el cierre del expediente. |
| BC02 | Seguimiento de acciones (Acción correctiva) | Núcleo | Reúne la fecha vigente de cada acción, sus reprogramaciones, las evidencias con sus versiones y las revisiones por niveles; calcula avance y adherencia. |
| BC03 | Integración con orígenes | Soporte | Recibe los casos derivados con un contrato común, evita duplicados, registra el origen y retorna el resultado al sistema de origen. |
| EXT01 | Seguridad NOVA | Externo, genérico | Provee usuarios y perfiles. En esta versión se simula. |
| EXT02 | Sistemas de origen | Externo | SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO. Conservan sus datos y procesos propios. |
| EXT03 | Directorio de personas | Externo, genérico | Provee nombres y cargos para responsables, integrantes del análisis y verificadores. Es ficticio en esta versión. |
| EXT04 | Notificaciones | Externo, genérico | Avisos a los perfiles. En esta versión los avisos se muestran en el módulo y no se envían correos. |

#### BC01 · Expediente ACR

- **Responsabilidad:** convertir un caso derivado en un expediente con análisis aprobado y plan de acción, y cerrarlo cuando el plan se completa.
- **Entidades principales:** Expediente ACR, Asignación, Análisis del problema, Nodo de causa, Relación de causa, Causa raíz, Validación de causa, Documento complementario, Envío de propuesta, Decisión sobre la propuesta, Programación de eficacia, Evento del historial.
- **Objetos de valor:** Referencia de origen, Plazo de elaboración, Pregunta 5W + 1H, Medida para cero fallas, Nivel de porqué.
- **Eventos que publica:** Expediente recibido, Responsable asignado, Propuesta enviada, Propuesta aprobada, Propuesta devuelta, ACR cerrado.
- **Eventos que consume:** Caso derivado (BC03), Acción completada (BC02).
- **Dentro del alcance:** análisis, plan de acción, aprobación, programación de eficacia de Calidad, cierre.
- **Fuera del alcance:** ejecución de acciones y revisión de evidencias (BC02), datos propios del origen (EXT02).

#### BC02 · Seguimiento de acciones

- **Responsabilidad:** controlar la ejecución de cada acción del plan aprobado hasta que sus evidencias estén aprobadas en todos los niveles del origen.
- **Entidades principales:** Acción, Control SHO, Evidencia, Versión de evidencia, Decisión sobre la evidencia, Reprogramación.
- **Objetos de valor:** Fecha compromiso vigente, Fecha original, Nivel de revisión, Estado de plazo.
- **Eventos que publica:** Plan habilitado para ejecución, Evidencia presentada, Evidencia observada, Evidencia aprobada, Acción completada, Reprogramación solicitada, Reprogramación decidida.
- **Eventos que consume:** Propuesta aprobada (BC01).
- **Dentro del alcance:** evidencias, niveles de revisión, reprogramaciones, indicadores de seguimiento.
- **Fuera del alcance:** evaluación de eficacia, que permanece en el origen.

#### BC03 · Integración con orígenes

- **Responsabilidad:** aislar al módulo de los datos y los procesos propios de cada sistema de origen.
- **Entidades principales:** Origen, Nivel de revisión del origen, Caso recibido, Retorno al origen.
- **Objetos de valor:** Contrato común de derivación, Resultado de cierre.
- **Eventos que publica:** Caso derivado recibido, Resultado comunicado al origen.
- **Eventos que consume:** ACR cerrado (BC01).
- **Dentro del alcance:** recepción idempotente, configuración por origen, retorno simulado, vista en espejo conceptual.
- **Fuera del alcance:** cambios de pantallas o reglas de los sistemas de origen (BK-07).

### 2.1.2 Relaciones entre contextos

| De | Hacia | Relación | Traducción |
|---|---|---|---|
| EXT02 Sistemas de origen | BC03 | Cliente-proveedor: el origen deriva el caso con el contrato común | BC03 traduce los datos propios del origen al contrato común y descarta lo que el módulo no usa |
| BC03 | BC01 | Conformista: BC01 acepta el caso recibido tal como BC03 lo entrega | Ninguna |
| BC01 | BC02 | Cliente-proveedor: BC01 entrega el plan aprobado | BC02 recibe las acciones con su responsable y su fecha compromiso |
| BC02 | BC01 | Retorno: BC02 informa las acciones completadas | BC01 determina el cierre cuando todas las acciones están completas |
| BC01 | BC03 | Cliente-proveedor: BC01 informa el cierre | BC03 traduce el resultado al formato que el origen espera |
| BC03 | EXT02 | Retorno del resultado | El origen continúa su flujo: verificación de eficacia, informe o seguimiento propio |
| EXT01 Seguridad NOVA | BC01, BC02 | Proveedor de usuario y perfil efectivo | Se simula con un selector de perfil |
| EXT03 Directorio | BC01, BC02 | Proveedor de nombres y cargos | Lista ficticia en esta versión |

[EVENTSTORMING Modelo de dominio] [DEF. ANALISTA 03/12/2026 · Contexto de integración]

```mermaid
flowchart LR
  EXT02[Sistemas de origen] -->|Caso derivado| BC03[BC03 Integración con orígenes]
  BC03 -->|Caso recibido| BC01[BC01 Expediente ACR]
  BC01 -->|Plan aprobado| BC02[BC02 Seguimiento de acciones]
  BC02 -->|Acciones completadas| BC01
  BC01 -->|ACR cerrado| BC03
  BC03 -->|Resultado comunicado| EXT02
  EXT01[Seguridad NOVA simulada] -.-> BC01
  EXT01 -.-> BC02
  EXT03[Directorio de personas] -.-> BC01
  EXT03 -.-> BC02
```

Texto de apoyo del diagrama: el caso viaja del sistema de origen a BC03, de BC03 a BC01 y, con el plan aprobado, a BC02. Cuando BC02 informa que todas las acciones están completas, BC01 cierra el expediente, BC03 retorna el resultado al origen y el origen continúa con su verificación de eficacia.

### 2.1.3 Clasificación núcleo, soporte y genérico

| Área | Clasificación | Justificación |
|---|---|---|
| BC01 Expediente ACR | Núcleo | Contiene el método de análisis y la aprobación, que es el valor diferencial del módulo. |
| BC02 Seguimiento de acciones | Núcleo | Contiene el control de ejecución y evidencias que producen los indicadores del negocio. |
| BC03 Integración con orígenes | Soporte | Habilita la transversalidad sin ser el valor central. |
| Seguridad NOVA, Directorio, Notificaciones | Genérico | Servicios comunes de la plataforma. |

### 2.1.4 Reglas transversales del módulo

| ID | Regla | Aplica a |
|---|---|---|
| RT-01 | Todo expediente pertenece a exactamente un sistema de origen y conserva la referencia de origen. | BC01, BC02, BC03 |
| RT-02 | El módulo no es una réplica del origen: conserva los datos comunes de contexto y consulta los datos propios en el origen. | BC01, BC03 |
| RT-03 | Las fechas se guardan en UTC y los plazos se calculan y muestran en la hora de Lima (UTC-5), con corte diario. | BC01, BC02 |
| RT-04 | Las reglas propias de cada origen (reprogramación, aprobación, niveles de revisión, eficacia) no se homologan: el módulo las parametriza por origen. | BC01, BC02, BC03 |
| RT-05 | Ninguna operación depende solo de ocultar un botón: el servidor valida perfil, origen y estado en cada operación. | BC01, BC02 |
| RT-06 | El historial del expediente es de solo consulta e inmutable. | BC01 |

[BITÁCORA TR-01, FL-04, SHO-05, CAL-05, AUD-07] [ESTÁNDAR FUNCIONAL NOVA §8] [DEF. ANALISTA 03/12/2026]

## 2.2 Lenguaje ubicuo

| Término | Definición compartida | Fuente |
|---|---|---|
| ACR | Análisis de Causa Raíz: método que identifica las causas de un problema y define un plan de acción para tratarlas. Es también el nombre del módulo y del expediente. | HTML V14 |
| Expediente ACR | Registro del módulo que agrupa el caso derivado, el análisis, el plan, las evidencias y el historial. Se identifica con el código `ACR-AAAA-NNN`. | HTML V14 |
| Sistema de origen | Sistema que detecta una situación que requiere análisis y la deriva al módulo: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías o SHO. | BITÁCORA TR-01 |
| Caso derivado | Situación enviada por un sistema de origen con su referencia, que da lugar a un expediente. También se llama gatillado. | EVENTSTORMING #01 |
| Gatillado | Hecho de recibir el caso derivado. Su fecha inicia el plazo de elaboración del ACR. | HTML V14 |
| Referencia de origen | Identificador del caso en el sistema de origen. Por ejemplo, el código del hallazgo en SIGTASA Auditorías. | HTML V14 |
| Perfil, rol, interfaz, permiso | Términos de Seguridad NOVA: el perfil agrupa roles; el rol agrupa permisos sobre interfaces; el permiso habilita una acción sobre una interfaz. Los perfiles de este documento son perfiles de Seguridad NOVA. Un usuario puede tener varios. | SEGURIDAD |
| Coordinador ACR | Perfil de un sistema de origen que asigna al Responsable del ACR, aprueba o devuelve la propuesta y evalúa reprogramaciones. | HTML V14 |
| Coordinador ACR global | Perfil de consulta y exportación de los casos de todos los orígenes. | HTML V14 |
| Responsable del ACR | Persona que elabora el análisis y el plan. En SHO es el Líder de planta. | HTML V14 |
| Responsable de acción | Persona asignada a ejecutar una acción y presentar su evidencia. | EVENTSTORMING #06 |
| Coordinador evaluador | Persona que revisa las evidencias en un nivel: Local, Corporativa o Higiene Ocupacional. | HTML V14 |
| Formato ACR | Formato TASA FTO-117 que contiene la información del problema, el 5W + 1H, el mapa de causas, las causas, las medidas y el plan. | HTML V14 |
| 5W + 1H | Seis preguntas que describen el problema: ¿Qué?, ¿Dónde?, ¿Cuándo?, ¿Cómo?, ¿Cuál? y ¿Quién?. | HTML V14 |
| Fenómeno | Descripción del problema, generada desde el 5W + 1H o escrita por el Responsable del ACR. Es el nodo raíz del mapa de causas. | HTML V14 |
| Mapa de causas | Editor de nodos y relaciones que representa los porqués del problema, con ramas y niveles. Reemplaza la tabla lineal de cinco porqués. | BITÁCORA MC-01 |
| Porqué | Nodo del mapa de causas que explica un efecto. Tiene un nivel (1, 2, 3 y siguientes). | BITÁCORA MC-02 |
| Causa raíz | Porqué terminal conectado al problema: no explica a otro porqué. Es candidata a causa raíz según el criterio trabajado. | BITÁCORA MC-04 |
| Medidas para cero fallas | Cinco medidas que se marcan por causa: Establecer condiciones básicas, Restauración de deterioro, Operación correcta, Mejora puntos de diseño y Entrenamiento. | HTML V14 |
| Validación de causa raíz | Control complementario opcional que registra el estado, el sustento y la evidencia de diagnóstico de una causa. | BITÁCORA MC-05 |
| Plan de acción | Conjunto de acciones que tratan las causas, cada una con responsable, plazo y fechas. | EVENTSTORMING #04 |
| Acción | Tarea del plan vinculada a una causa. En SHO se llama también control. | HTML V14 |
| Plazo de acción | Clasificación manual de la acción: Corto, Mediano o Largo. No se calcula. | BITÁCORA TR-06 |
| Fecha compromiso | Fecha límite vigente de una acción. Vence al terminar el día. | HTML V14 |
| Reprogramación | Cambio sustentado y autorizado de la fecha compromiso de una acción. La fecha original se conserva. | BITÁCORA FL-04 |
| Evidencia | Sustento documental que presenta el Responsable de acción para demostrar que ejecutó la acción. Tiene versiones. | EVENTSTORMING #06 |
| Nivel de revisión | Etapa de evaluación de una evidencia. Depende del origen. | HTML V14 |
| Observar | Devolver una evidencia o una propuesta con un motivo para que se subsane. | BITÁCORA FL-03 |
| Subsanar | Presentar una nueva versión de una evidencia observada. | EVENTSTORMING #07 |
| Avance | Porcentaje de acciones completadas sobre el total del plan. | HTML V14 |
| Adherencia | Porcentaje de acciones cumplidas en plazo: sobre las exigibles al corte en expedientes abiertos y sobre todas las del plan aprobado en expedientes Cerrados. | RN-ACR-SA-19 |
| Cierre del ACR | Estado Cerrado del expediente cuando todas las acciones están completas. No declara eficaz el hallazgo. | DEF. ANALISTA 03/12/2026 |
| Verificación de eficacia | Evaluación posterior al cierre que comprueba si el plan resolvió el problema. Se realiza en el sistema de origen. | BITÁCORA FL-06 |
| Verificador | Persona designada para evaluar la eficacia. En SIGTASA Calidad se designa desde el módulo. | BITÁCORA CAL-03 |
| SAC | Solicitud de Acción Correctiva de SIGTASA Auditorías y SIGTASA Calidad. | BITÁCORA AUD-03 |
| PAC | Plan de Acción Correctiva asociado a la SAC. | BITÁCORA AUD-03 |
| Control SHO | Control del Registro de Controles de SHO vinculado a una acción. Se identifica con `CTRL-<código ACR>-<n.º de acción>`. | HTML V14 |
| Retorno al origen | Comunicación del resultado y del estado del ACR al sistema de origen. | EVENTSTORMING #10 |
| Vista en espejo | Consulta que cada origen hace del responsable, estado, plan, evidencias y resultados del ACR vinculado, sin duplicar la gestión. | HTML V14 |

Correspondencias entre denominación de interfaz y concepto funcional:

| Denominación de interfaz | Concepto funcional |
|---|---|
| Bandeja de ACR | Lista de expedientes visibles para el perfil |
| Mis ACR | Bandeja del Responsable del ACR |
| Mis pendientes (pantalla) | Cola de acciones del Responsable de acción, o de evidencias por revisar para el Coordinador evaluador; sus tres contadores son informativos |
| Mis pendientes (bandeja) | Tarjeta y filtro de la bandeja con los expedientes que requieren una acción del usuario (RN-ACR-32) |
| Evidencias por revisar | Nombre de Mis pendientes para el Coordinador evaluador |
| Formato ACR | Pestaña con el análisis completo |
| Control (SHO) | Acción del plan de un expediente de SHO |
