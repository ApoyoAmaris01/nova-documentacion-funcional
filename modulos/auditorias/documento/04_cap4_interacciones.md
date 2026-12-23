# 4. Integraciones

Este capítulo describe cómo colaboran los contextos del módulo entre sí y con los sistemas externos. Las reglas de negocio están en el capítulo 3 y aquí se citan por su identificador. El capítulo no define protocolos, formatos, rutas ni autenticación, que corresponden a Arquitectura. [DECISIÓN D-86]

| Marca | Significado |
|---|---|
| Confirmada | El intercambio funcional tiene fuente o decisión. No indica que la conexión técnica esté construida ni que sus datos estén homologados |
| Propuesta pendiente | El intercambio, o la parte señalada de él, está por homologar y remite al Anexo B |
| No incluida | El intercambio no existe en el contrato vigente y no se asume |

Todas las integraciones de Auditorías están por construir. En la versión vigente del módulo ACR el intercambio con sus orígenes es simulado. [ACR, Anexo A]

Que una integración esté por construir no significa que su intercambio funcional esté por definir: el estado de cada uno se indica por separado y las validaciones abiertas se clasifican en el Anexo B.

## 4.1 Casos de uso entre dominios

### CU-CD-AU-01 · Presentar y evaluar las auditorías del programa

- **Dominios que participan:** PRO, EVA y Servicio de comunicaciones.
- **Disparador:** el Coordinador o el Propietario de la norma finaliza el registro de auditorías.
- **Secuencia:**
  1. PRO presenta a evaluación las auditorías cuyo registro finalizó.
  2. EVA registra la aprobación u observación de cada auditoría y las confirma al finalizar.
  3. PRO actualiza la evaluación de cada auditoría y el estado del programa.
  4. El Coordinador de Norma recibe un aviso consolidado.
  5. Una auditoría observada se corrige en PRO y vuelve a EVA en una ronda nueva. La auditoría externa aprobada no continúa en PLA.
- **Datos intercambiados:** auditoría presentada, decisión, observación, evaluador y fecha.
- **Reglas que aplica:** RN-AU-PRO-09, RN-AU-PRO-11, RN-AU-PRO-12, RN-AU-PRO-13, RN-AU-EVA-02, RN-AU-EVA-05, RN-AU-EVA-06, RN-AU-EVA-10, RN-AU-EVA-11.

```mermaid
flowchart LR
  subgraph PRO["PRO · Programa"]
    A["Finalizar registro"]
    D["Actualizar evaluación y estado del programa"]
    F["Corregir auditoría observada"]
  end
  subgraph EVA["EVA · Evaluación"]
    B["Aprobar u observar cada auditoría"]
    C["Finalizar la evaluación"]
  end
  subgraph COM["Comunicaciones"]
    E["Aviso consolidado al Coordinador"]
  end
  A --> B --> C --> D
  C --> E
  D --> G{"¿Observada?"}
  G -->|Sí| F --> B
  G -->|No| H["Aprobada: interna pasa a PLA; externa a No aplica"]
```

### CU-CD-AU-02 · Conformar el equipo habilitado y planificar

- **Dominios que participan:** EVA, ADT, PLA y PRO.
- **Disparador:** primera aprobación de una auditoría interna.
- **Secuencia:**
  1. EVA habilita la asignación del equipo.
  2. PLA consulta en ADT las habilitaciones vigentes por norma y función.
  3. PLA asigna el equipo y PRO actualiza el estado de la auditoría.
  4. El Auditor Líder elabora y finaliza el plan, y PRO actualiza el estado.
  5. El plan finalizado se envía a las personas que el Auditor Líder selecciona.
- **Datos intercambiados:** auditoría aprobada, auditor y habilitación, participación y función, hitos del plan.
- **Reglas que aplica:** RN-AU-EVA-10, RN-AU-PLA-01, RN-AU-PLA-02, RN-AU-PLA-03, RN-AU-PLA-06, RN-AU-PLA-07, RN-AU-PLA-08, RN-AU-ADT-03, RN-AU-PRO-19.

```mermaid
flowchart LR
  subgraph EVA["EVA · Evaluación"]
    A["Primera aprobación de auditoría interna"]
  end
  subgraph ADT["ADT · Auditores"]
    B["Habilitaciones vigentes por norma y función"]
  end
  subgraph PLA["PLA · Planificación"]
    C["Asignar equipo"]
    E["Guardar y finalizar el plan"]
    G["Enviar el plan"]
  end
  subgraph PRO["PRO · Programa"]
    D["Estado Asignado"]
    F["Estados En Atención y Por Ejecutar"]
  end
  A --> C
  B -.-> C
  C --> D
  C --> E --> F
  E --> G
```

### CU-CD-AU-03 · Modificar, reprogramar o suspender una auditoría

- **Dominios que participan:** PRO, EVA, PLA y Servicio de comunicaciones.
- **Disparador:** un cambio que altera el flujo, o una suspensión.
- **Secuencia:**
  1. PRO registra el cambio con su motivo y la auditoría queda Reprogramada y en evaluación Corregido.
  2. EVA abre una ronda nueva y decide sobre el cambio.
  3. Si se aprueba, PRO comunica la reprogramación a PLA. El estado de salida y el efecto sobre el plan, incluido si un plan Finalizado se reabre, dependen de B-08.
  4. En una suspensión, PRO la comunica a PLA sin pasar por EVA: se bloquean las operaciones de PLA y se pausan los avisos hasta reanudar.
- **Causales de nueva evaluación:** los cambios que alteran el flujo, entre ellos las fechas, el alcance, la norma, la Unidad de Negocio y la Unidad Operativa. [DECISIÓN D-93]
- **Excepción:** la reasignación del equipo auditor no cambia el estado de la auditoría ni del plan y no genera una nueva evaluación. (RN-AU-PLA-04)
- **Datos intercambiados:** valores anteriores y nuevos, motivo, usuario y fecha.
- **Reglas que aplica:** RN-AU-PRO-15, RN-AU-PRO-16, RN-AU-PRO-17, RN-AU-PRO-22, RN-AU-PRO-23, RN-AU-EVA-07, RN-AU-PLA-04, RN-AU-PLA-19.
- **Pendiente:** el estado de salida desde Reprogramada (Anexo B, B-08).

```mermaid
flowchart LR
  subgraph PRO["PRO · Programa"]
    A{"¿Cambio de flujo o suspensión?"}
    B["Registrar cambio y motivo"]
    E["Comunicar la reprogramación aprobada"]
    G["Suspender o reanudar"]
  end
  subgraph EVA["EVA · Evaluación"]
    C["Nueva ronda de evaluación"]
  end
  subgraph PLA["PLA · Planificación"]
    F["Aplicar el efecto sobre plan y avisos, según B-08"]
    R["Reasignar equipo: sin cambio de estado ni nueva evaluación"]
    H["Bloquear o habilitar operaciones"]
  end
  A -->|Cambio| B --> C
  C -->|Aprobada| E --> F
  C -->|Observada| B
  A -->|Suspensión| G --> H
```

### CU-CD-AU-04 · Finalizar el informe, generar hallazgos y solicitar evaluación de auditores

- **Dominios que participan:** PLA, PRO, HAL, ADT y Servicio de comunicaciones.
- **Disparador:** el Auditor Líder pulsa «Finalizar Auditoría»; la solicitud de evaluación se origina en el envío del informe.
- **Secuencia:**
  1. PLA finaliza el informe y PRO deja la auditoría Finalizada.
  2. HAL genera, una sola vez, un hallazgo por cada resultado distinto de Conformidad.
  3. El Auditor Líder envía el informe y, en el primer envío, solicita al menos una evaluación.
  4. ADT crea la solicitud Pendiente y el evaluador la recibe.
- **Datos intercambiados:** auditoría, informe, resultados distintos de Conformidad, participación evaluada y evaluador.
- **Reglas que aplica:** RN-AU-PLA-12, RN-AU-PLA-13, RN-AU-PLA-14, RN-AU-PLA-15, RN-AU-HAL-03, RN-AU-PRO-19, RN-AU-ADT-07, RN-AU-ADT-08.

```mermaid
flowchart LR
  subgraph PLA["PLA · Informe"]
    A["Finalizar Auditoría"]
    D["Enviar informe y solicitar evaluación"]
  end
  subgraph PRO["PRO · Programa"]
    B["Estado Finalizada"]
  end
  subgraph HAL["HAL · Hallazgos"]
    C["Generar hallazgos sin duplicar"]
  end
  subgraph ADT["ADT · Auditores"]
    E["Crear solicitud Pendiente"]
  end
  A --> B
  A --> C
  A --> D --> E
```

### CU-CD-AU-05 · Derivar un hallazgo al módulo ACR y consultar su expediente

- **Dominios que participan:** HAL y módulo ACR.
- **Disparador:** un hallazgo cuyo tratamiento requiere análisis de causa raíz. El momento exacto del envío está pendiente (Anexo B, B-38).
- **Secuencia:**
  1. HAL determina si el tratamiento requiere análisis; si no lo requiere, no deriva.
  2. HAL verifica que dispone de los campos obligatorios. Si falta alguno, conserva el hallazgo y deja la derivación pendiente de regularización, sin enviar datos ficticios.
  3. HAL solicita la derivación con los datos del hallazgo y el contexto de la norma.
  4. ACR valida el contrato y responde Expediente creado, Ya vinculado o un rechazo con su motivo. Un rechazo también deja la derivación pendiente de regularización.
  5. HAL consulta el expediente cuando se necesita, por origen y referencia, sin copiarlo.
- **Información al usuario:** el detalle del hallazgo muestra al Coordinador y al Propietario de la norma la indicación adoptada «Derivación pendiente de regularización», con los datos faltantes o el motivo del rechazo. No es un estado del hallazgo. (Anexo B, B-56)
- **Datos intercambiados:** contrato común de derivación, respuesta y consulta del expediente vinculado (ficha 4.3.1).
- **Reglas que aplica:** RN-AU-HAL-02, RN-AU-HAL-15, RN-AU-HAL-16, RN-AU-HAL-17, ACR RN-ACR-IO-01, ACR RN-ACR-IO-02, ACR RN-ACR-IO-03.

```mermaid
flowchart LR
  subgraph HAL["HAL · Hallazgos"]
    A{"¿Requiere análisis?"}
    B["Solicitar derivación"]
    F["Consultar expediente vinculado"]
    V{"¿Datos obligatorios completos?"}
    G["Conservar hallazgo: derivación pendiente de regularización"]
  end
  subgraph ACR["Módulo ACR"]
    C{"¿Contrato válido?"}
    D{"¿Ya existe origen y referencia?"}
    E["Crear expediente"]
    H["Devolver el vinculado"]
  end
  A -->|No| Z["Sin derivación"]
  A -->|Sí| V
  V -->|No| G
  V -->|Sí| B --> C
  G -->|Regularizado| V
  C -->|No| G
  C -->|Sí| D
  D -->|No| E --> F
  D -->|Sí| H --> F
```

### CU-CD-AU-06 · Tratar un incidente o accidente de SIGTASA SSOMA

- **Dominios que participan:** SIGTASA SSOMA, HAL, módulo ACR y EFI.
- **Disparador:** SIGTASA SSOMA determina que un evento requiere análisis de causa raíz.
- **Secuencia:**
  1. SIGTASA SSOMA entrega el evento y HAL crea un único hallazgo inicial bajo ISO 45001 o ISO 14001.
  2. HAL deriva a ACR con SIGTASA SSOMA como sistema de origen y el código del evento como referencia.
  3. SIGTASA SSOMA consulta el expediente por intermedio de Auditorías, con el alcance básico.
  4. Al cerrar, ACR comunica a Auditorías el «Resultado vinculado al evento» y Auditorías lo pone a disposición de SIGTASA SSOMA.
  5. En Medio Ambiente, EFI continúa con la verificación de eficacia, que corresponde a Auditorías; en Seguridad y Salud en el Trabajo no aplica. La comunicación del resultado de eficacia a SIGTASA SSOMA está pendiente (B-45).
- **Cierre del evento:** recibir el resultado de ACR o conocer el de eficacia no cierra el incidente o accidente. SIGTASA SSOMA lo cierra según sus propias reglas.
- **Varios expedientes por evento:** si el evento tiene versiones sucesoras, la consulta de una versión específica devuelve solo su expediente y la consulta general del tratamiento del evento queda por definir (ficha 4.3.2).
- **Datos intercambiados:** evento, contrato de derivación, consulta intermediada y resultado del evento (ficha 4.3.2).
- **Reglas que aplica:** RN-AU-HAL-06, RN-AU-HAL-17, RN-AU-EFI-01, RN-AU-EFI-14, RN-AU-EFI-15, ACR RN-ACR-IO-12, ACR RN-ACR-IO-14.

```mermaid
flowchart LR
  subgraph SSO["SIGTASA SSOMA"]
    A["Evento que requiere análisis"]
    F["Consultar y recibir resultado; el cierre del evento sigue sus propias reglas"]
  end
  subgraph AUD["SIGTASA Auditorías"]
    B["HAL: un hallazgo por evento"]
    E["HAL: intermediar consulta y resultado"]
    G["EFI: verificar eficacia"]
  end
  subgraph ACR["Módulo ACR"]
    C["Expediente con origen SSOMA"]
    D["Cierre del expediente"]
  end
  A --> B --> C --> D
  C -.-> E
  D --> E --> F
  D -->|Medio Ambiente| G
```

### CU-CD-AU-07 · Recibir el cierre del expediente y verificar la eficacia

- **Dominios que participan:** módulo ACR, EFI, HAL y Servicio de comunicaciones.
- **Disparador:** ACR comunica el cierre del expediente.
- **Secuencia:**
  1. Auditorías identifica inequívocamente el hallazgo y su versión. Si no lo logra, no crea la verificación ni asocia el resultado por aproximación: registra la incidencia para regularizarla y procesarla después.
  2. Según el tipo de retorno:

     | Retorno | Expediente | HAL | EFI |
     |---|---|---|---|
     | PAC completado | Origen funcional SIGTASA Auditorías | Identifica la versión del hallazgo | Crea la verificación si el tratamiento la exige |
     | Resultado vinculado al evento | Origen funcional SIGTASA SSOMA | Identifica la versión y pone el resultado a disposición de SIGTASA SSOMA | Crea la verificación solo si la eficacia aplica (Medio Ambiente) |

  3. El Coordinador o el Propietario asigna al Responsable de Eficacia y la fecha programada.
  4. El evaluador consulta el expediente, adjunta evidencias y finaliza.
  5. HAL registra la conclusión Eficaz, o cierra la versión y abre la sucesora si es No eficaz.
- **Datos intercambiados:** retorno de cierre, consulta del expediente y conclusión.
- **Reglas que aplica:** RN-AU-EFI-01 a RN-AU-EFI-09, RN-AU-EFI-15, RN-AU-HAL-14, ACR RN-ACR-IO-09.

```mermaid
flowchart LR
  subgraph ACR["Módulo ACR"]
    A["Comunicar cierre: PAC completado o Resultado vinculado al evento"]
  end
  subgraph EFI["EFI · Eficacia"]
    I{"¿Hallazgo y versión identificados?"}
    R["Registrar incidencia para regularizar"]
    B{"¿Ya existe la verificación?"}
    C{"¿Exige eficacia?"}
    D["Crear Pendiente, asignar y programar"]
    E["Evaluar y finalizar"]
    K["Conservar la existente"]
  end
  subgraph HAL["HAL · Hallazgos"]
    F["Registrar conclusión o abrir versión"]
  end
  A --> I
  I -->|No| R
  R -->|Regularizado| I
  I -->|Sí| B
  B -->|Sí| K
  B -->|No| C
  C -->|No| Z["Sin verificación"]
  C -->|Sí| D --> E --> F
```

### CU-CD-AU-08 · Tratar la versión sucesora de un hallazgo No eficaz

- **Dominios que participan:** EFI, HAL y módulo ACR.
- **Disparador:** una verificación concluye como No eficaz.
- **Secuencia:**
  1. HAL cierra la versión evaluada y abre una sola sucesora con código propio.
  2. HAL deriva la sucesora como un hallazgo, para que tenga su propio expediente.
  3. Al cerrar ese expediente, se repite CU-CD-AU-07.
- **Datos intercambiados:** conclusión, versión anterior y nueva, contrato de derivación.
- **Reglas que aplica:** RN-AU-HAL-14, RN-AU-EFI-09, RN-AU-EFI-10, ACR RN-ACR-IO-01.
- **Bloqueante contractual para SIGTASA SSOMA, Medio Ambiente (Anexo B, B-39):** todas las versiones conservan el código del evento, que es la referencia de origen. Con el contrato vigente, ACR respondería Ya vinculado a la derivación de la sucesora y no crearía su expediente. La propuesta de identidad por versión de la ficha 4.3.1 lo resuelve, pero no es contrato vigente hasta homologarse.

```mermaid
flowchart LR
  subgraph EFI["EFI · Eficacia"]
    A["Concluir No eficaz"]
  end
  subgraph HAL["HAL · Hallazgos"]
    B["Cerrar versión y abrir sucesora"]
    C["Derivar la sucesora"]
  end
  subgraph ACR["Módulo ACR"]
    D{"¿Origen SIGTASA SSOMA?"}
    E["Crear expediente propio"]
    F["Contrato vigente: Ya vinculado. Bloqueado por B-39"]
  end
  A --> B --> C --> D
  D -->|No| E
  D -->|Sí| F
```

## 4.2 Coordinación y orquestación

| Flujo | Quién coordina | Respuesta esperada | Duplicidad | Fallo | Trazabilidad |
|---|---|---|---|---|---|
| Eventos entre contextos del módulo | El contexto que publica | No define mecanismo | Un hecho repetido no duplica su efecto (RN-AU-PLA-13, RN-AU-EFI-09) | El efecto se completa o regulariza; no se define el mecanismo | Usuario y fecha del hecho |
| Derivación a ACR | HAL | ACR confirma creación o vínculo en la misma operación [ACR 4.2] | Origen y referencia (ACR RN-ACR-IO-01) | Política de reintentos; el hallazgo se conserva | Envío, respuesta y motivo de rechazo |
| Consulta del expediente | Quien consulta | En la misma operación | No modifica datos | Se informa que no está disponible; no se muestra una copia | No genera registro de negocio |
| Cierre del expediente | ACR | Diferida respecto del cierre [ACR 4.2] | Código del expediente (RN-AU-EFI-02) | Política de reintentos de ACR (RNF-ACR-14) | Recepción y código del expediente |
| Evento de SIGTASA SSOMA | HAL | Por homologar (B-02) | Código del evento (RN-AU-HAL-06) | Política de reintentos | Recepción y código del evento |
| Avisos y recordatorios | Servicio de comunicaciones | Diferida; no bloquea la operación | Un aviso inicial por hecho; los reenvíos y recordatorios autorizados no son duplicados (ficha 4.3.6) | Política de reintentos; no revierte la operación | Destinatario, fecha y resultado |
| Guardado de archivos | Contexto dueño del adjunto | Puede quedar pendiente de confirmación [Repositorio Digital §3] | El reintento no duplica registros | No se registra la carga incompleta; la operación que exige el archivo no concluye | Archivo, usuario y fecha |

**Fallos con sistemas externos.** Las comunicaciones y los intercambios con sistemas externos no revierten la operación de negocio ya registrada; el efecto pendiente se reintenta o se regulariza. [LINEAMIENTOS TÉCNICOS §3] [DEF. ANALISTA 22/12/2026] (Anexo B, B-54)

| Tipo de fallo | Tratamiento adoptado |
|---|---|
| Transitorio de comunicación | Reintento con espera creciente y tope, conservando la identificación del envío |
| Rechazo por datos inválidos | Sin reintento automático: se corrigen los datos y se reenvía |
| Error de autorización | Sin reintento automático: se alerta a soporte y se reenvía tras corregir el permiso o la credencial |
| Referencia no identificada | No se crea ni se asocia ningún registro: se registra la incidencia para regularizarla |
| Operación completada en parte | Se completa solo lo que falta, sin repetir los efectos ya registrados |

Un reintento técnico continúa la misma operación: no es una nueva operación de negocio ni genera un hecho, código o registro adicional. Los valores, los responsables de soporte y el mecanismo de seguimiento los definen Arquitectura y la Líder Técnica (capítulo 8; Anexo B, B-54).

**Fallos entre contextos del propio módulo.** La regla anterior no justifica dejar incompleto un efecto de negocio entre contextos, por ejemplo una auditoría Finalizada cuyos hallazgos no se incorporaron o una eficacia No eficaz sin versión sucesora. Estos efectos deben completarse o regularizarse, sin duplicarlos, y la situación pendiente debe poder identificarse. La estrategia técnica de transacciones no se define en este documento. [DEF. ANALISTA 22/12/2026]

## 4.3 Fichas de integración

| Sistema | Propietario de la información | Intercambio | Consumidor | Estado |
|---|---|---|---|---|
| Módulo ACR | Auditorías: hallazgo. ACR: expediente | Derivación, consulta y cierre | ACR, HAL y EFI | Confirmada; datos por homologar |
| SIGTASA SSOMA | SSOMA: evento. ACR: expediente. Auditorías: eficacia | Evento, consulta y resultado | HAL y SIGTASA SSOMA | Ruta confirmada; contrato pendiente |
| NOVA Seguridad | NOVA Seguridad | Identidad, perfiles y roles | Todos los contextos | Confirmada |
| Tablas generales | Arquitectura | Trabajadores y estructura | PRO, PLA, HAL, ADT | Confirmada |
| Repositorio Digital | El módulo dueño del adjunto | Guardar y recuperar archivos | PLA, HAL, EFI, ADT | Confirmada; contrato pendiente |
| Servicio de comunicaciones | Cada contexto emisor | Avisos, recordatorios y documentos | Usuarios destinatarios | Avisos confirmados; contrato pendiente |
| Datalake de TASA | Auditorías | Información del módulo | Tableros del negocio | Destino confirmado; mecanismo fuera de este documento |

SIGTASA Calidad no intercambia información de negocio con el módulo; ambos comparten la relación entre usuarios y Unidades Operativas. [DECISIÓN D-51]

### 4.3.1 Módulo ACR

**Referencia:** `sistema_origen` más `referencia_origen`, por ejemplo SIGTASA Auditorías y `HAL-2026-049`. El contrato de campos y errores está en el Anexo A del módulo ACR, que este documento no repite ni modifica.

| Aspecto | Derivación del hallazgo | Consulta del expediente vinculado | Cierre del expediente |
|---|---|---|---|
| Estado | Confirmada; obligatorios y momento pendientes (B-38, B-39) | Confirmada | Confirmada |
| Propietario de la información | Auditorías | ACR | ACR |
| Consumidor | ACR | HAL y EFI | EFI |
| Propósito | Crear el expediente de análisis | Mostrar el avance sin copiarlo | Habilitar la verificación de eficacia |
| Disparador | Hallazgo que requiere análisis | Un usuario autorizado consulta | ACR cierra el expediente |
| Datos | `sistema_origen`, `referencia_origen`, título, descripción, clasificación, unidad operativa, área responsable y reportante; opcionales: responsable, enfoque, forma de registro y contexto de norma y auditoría | Entrada: origen y referencia. Salida según ACR Anexo A.3: estado, responsable, causas, plan, resumen de evidencias y resultados, sin archivos | Código del expediente, origen y referencia, estado Cerrado, fecha de cierre, tipo de retorno y acciones completadas |
| Comportamiento esperado | Respuesta: código, resultado, estado y fecha de gatillado; un rechazo no crea expediente y muestra su motivo | Solo lectura; si no hay expediente, se indica | Crea la verificación si el tratamiento la exige (RN-AU-EFI-01) |
| Duplicidad | Un reenvío devuelve Ya vinculado | No aplica | Conserva la verificación existente (RN-AU-EFI-02) |
| Reintentos | Transitorios: mismo contrato. Rechazos: corregir y reenviar | A solicitud del usuario | Los ejecuta ACR (RNF-ACR-14) |
| Trazabilidad | Envío, respuesta y motivo | No genera registro | Recepción y código del expediente |

**Plazo y enfoque:** ACR calcula el plazo según el origen (15 días calendario para SIGTASA Auditorías y 5 días hábiles para SIGTASA SSOMA) y resuelve el enfoque; para BASC no hay enfoque con correspondencia confirmada. [ACR RN-ACR-IO-07] [ACR RN-ACR-IO-22]

**Responsable:** el responsable vigente del hallazgo se envía cuando existe. Si falta o no es válido, ACR crea el expediente Pendiente de asignación. [ACR RN-ACR-IO-03]

| Intercambio relacionado | Estado | Definición |
|---|---|---|
| Cambio de responsable del hallazgo con expediente existente | No incluida | Solo SIGTASA Calidad actualiza el responsable por contrato. Reasignar en Auditorías no cambia al Responsable del ACR (RN-AU-HAL-16; Anexo B, B-40) |
| Precarga del expediente de la versión sucesora | Propuesta pendiente | El contrato vigente no la define (Anexo B, B-38 y B-39) |
| Aprobación del plan | No incluida | La comunicación de ese hito es propia de SIGTASA Calidad [ACR Anexo A.4.1] |

**Adaptación requerida:**

- Auditorías debe disponer de título, área responsable y reportante en todas las procedencias, sin valores ficticios (matriz de 3.4.5; B-39).
- Auditorías debe identificar a qué versión corresponde un cierre cuando la referencia se repite (B-39).
- ACR y Auditorías deben acordar la identidad por versión de los hallazgos de SIGTASA SSOMA (B-39).

#### Propuesta de identidad por versión (pendiente de homologación)

**Estado:** aprobada funcionalmente para trasladarla al módulo ACR; no es contrato vigente. Es **bloqueante contractual** del flujo de versionamiento de hallazgos de SIGTASA SSOMA en Medio Ambiente, sin detener la documentación funcional (Anexo B, B-39). [DEF. ANALISTA 22/12/2026]

- `sistema_origen` y `referencia_origen` conservan su significado; en SIGTASA SSOMA la referencia sigue siendo el código del evento.
- Se propone un tercer elemento que identifique inequívocamente la versión del hallazgo. Su nombre, tipo, obligatoriedad y representación física se homologan con Arquitectura y el módulo ACR.
- La adaptación cubre la derivación, la prevención de duplicidades, la consulta del expediente vinculado, el retorno del cierre, la trazabilidad entre versiones y la consulta intermediada de SIGTASA SSOMA.
- El elemento no se extiende automáticamente a SIGTASA Calidad, SHO u otros orígenes. Con ACR se evalúa si es específico de SIGTASA SSOMA o una ampliación compatible del contrato común, sin alterar las integraciones definidas para los demás sistemas.
- El modelo de datos no se modifica hasta homologar la solución.

Escenarios conceptuales de validación del contrato propuesto:

| Escenario | Dado | Cuando | Entonces |
|---|---|---|---|
| CA-CT-AU-01 | Un evento con su hallazgo inicial sin expediente | Se deriva por primera vez | ACR crea un expediente |
| CA-CT-AU-02 | La misma versión ya tiene expediente | Se reenvía | ACR devuelve el expediente existente |
| CA-CT-AU-03 | Una versión sucesora del mismo evento | Se deriva | ACR crea un expediente diferente |
| CA-CT-AU-04 | La versión sucesora ya tiene expediente | Se reenvía | ACR devuelve el expediente de la sucesora |
| CA-CT-AU-05 | Existe una versión vigente posterior | Se cierra el expediente de una versión anterior | La verificación de la versión vigente no cambia |
| CA-CT-AU-06 | El evento tiene varios expedientes | Se consulta una versión específica | ACR devuelve solo el expediente de esa versión |

La prevención de duplicidades opera por versión y conserva la identidad del evento original.

### 4.3.2 SIGTASA SSOMA (Incidentes y Accidentes)

**Referencia:** código del evento, por ejemplo `SSO-2026-042`. La integración directa de SIGTASA SSOMA con ACR es parte del backlog de ACR (BK-03). [ACR 4.3.4]

| Aspecto | Recepción del evento | Consulta intermediada | Resultado del evento | Resultado de eficacia |
|---|---|---|---|---|
| Estado | Ruta confirmada; contrato pendiente (B-02, B-03) | Confirmada; mecanismo pendiente | Confirmada; mecanismo pendiente | Propuesta pendiente (B-45) |
| Propietario de la información | SIGTASA SSOMA | ACR | ACR | Auditorías |
| Consumidor | HAL | SIGTASA SSOMA | SIGTASA SSOMA | SIGTASA SSOMA |
| Propósito | Originar el hallazgo | Seguir el tratamiento | Alimentar el informe de investigación | Informar si las acciones fueron eficaces en Medio Ambiente |
| Disparador | El evento requiere análisis | SIGTASA SSOMA consulta | ACR cierra el expediente | EFI concluye |
| Datos | Código del evento, enfoque y datos para el hallazgo, por homologar | Alcance básico de ACR Anexo A.3, sin el detalle propio de Auditorías | Retorno de tipo «Resultado vinculado al evento» con el código del evento | Por definir |
| Comportamiento esperado | Un hallazgo inicial bajo ISO 45001 o ISO 14001 (RN-AU-HAL-06) | Solo lectura | No cierra el evento (ACR RN-ACR-IO-14) | No cierra el evento (RN-AU-EFI-14) |
| Duplicidad | El mismo evento no crea otro hallazgo | No aplica | Mismo expediente y mismo retorno, un solo efecto | Por definir |
| Reintentos | Política de 4.2 | A solicitud | Política de 4.2 | Por definir |
| Trazabilidad | Recepción y código del evento | No genera registro | Entrega y resultado | Por definir |

**Responsable y niveles:** si el evento no trae un responsable válido, lo asigna el Coordinador ACR de SIGTASA SSOMA; las evidencias tienen revisión Local y Corporativa en ACR. [ACR 4.3.4]

**Consulta con varias versiones:** un evento con versiones sucesoras tiene varios expedientes.

| Consulta | Resultado |
|---|---|
| De una versión específica | Solo el expediente de esa versión (depende de la propuesta de 4.3.1, B-39) |
| General del tratamiento del evento | Por definir: solo la versión vigente, o también el historial de versiones y expedientes (Anexo B, B-57) |

En ambos casos el alcance de la información es el del contrato ACR Anexo A.3 y no se amplía automáticamente.

**Adaptación requerida:** SIGTASA SSOMA debe entregar el evento y consumir la consulta y el retorno por Auditorías; Auditorías debe registrar el código del evento en el hallazgo (B-03) y completar los obligatorios que pide ACR (B-02 y B-39). La clasificación del hallazgo generado sigue sin homologar (ACR B-39).

### 4.3.3 NOVA Seguridad

| Aspecto | Definición |
|---|---|
| Estado | Confirmada; mecanismo por definir (B-55) |
| Propietario y consumidor | NOVA Seguridad es dueño de usuarios, perfiles y roles; los consumen todos los contextos |
| Propósito | Identificar al usuario y validar sus permisos |
| Disparador | Acceso al módulo y cada operación, validada en el servidor |
| Datos | Identificador de usuario, nombre visible, correo corporativo, código estable del perfil, perfiles y roles vigentes |
| Capacidades confirmadas | Perfiles efectivos de un usuario, con exclusiones y excepciones aplicadas; usuarios activos de un perfil con su correo corporativo, sin depender de una sesión; código estable del perfil como referencia, nunca su nombre [Correo de Apoyo de Seguridad, octubre de 2026] |
| Validación en Auditorías | Permisos efectivos y asignaciones por registro (Responsable ACR, Auditor Líder, Auditor y evaluador) antes de cada operación |
| Comportamiento esperado | Los perfiles por norma se traducen en Auditorías mediante la equivalencia de perfiles y normas; la relación entre usuario y Unidad Operativa es compartida con SIGTASA Calidad; las asignaciones por registro pertenecen a Auditorías. Auditorías no crea ni administra usuarios ni perfiles [DECISIÓN D-16] [DECISIÓN D-51] |
| Duplicidad y reintentos | Es una consulta. Si no se puede validar el permiso, la operación no se ejecuta |
| Trazabilidad | Cada registro conserva el identificador del usuario que actuó |
| Adaptación requerida | Alta de los perfiles de SIGTASA; Auditorías no crea usuarios ni perfiles |
| Pendientes | Mecanismo técnico (B-55); matriz de permisos (B-41 y B-47) |

### 4.3.4 Tablas generales de Arquitectura

| Aspecto | Definición |
|---|---|
| Estado | Confirmada; mecanismo por definir (B-55) |
| Propietario y consumidor | Arquitectura; consumen PRO, PLA, HAL y ADT |
| Propósito | Referenciar trabajadores y estructura sin replicarlos |
| Disparador | Selección o consulta de un dato |
| Datos | Trabajadores, unidades de negocio, Unidades Operativas, áreas y ubicaciones físicas |
| Comportamiento esperado | Auditorías guarda el identificador y no replica los maestros. Los datos del trabajador son de solo consulta [DECISIÓN D-64] [DECISIÓN D-20]. La relación entre usuarios y Unidades Operativas es la configuración compartida acordada con SIGTASA Calidad, no una integración de negocio entre ambos sistemas [DECISIÓN D-51] [DECISIÓN D-80] |
| Duplicidad y reintentos | Es una consulta. Sin respuesta, no se completa la selección y no se ingresan valores libres en su reemplazo |
| Trazabilidad | La del registro que usa la referencia |
| Adaptación requerida | Ninguna de negocio; el contrato de consulta lo define Arquitectura |
| Pendientes | B-55 |

### 4.3.5 Repositorio Digital

| Aspecto | Definición |
|---|---|
| Estado | Confirmada; contrato pendiente de homologación (ACR B-71) |
| Propietario y consumidor | Cada contexto es dueño de la relación de negocio; el Repositorio almacena. Consumen PLA, HAL, EFI y ADT |
| Propósito | Guardar y recuperar los archivos adjuntos (RT-05) |
| Disparador | Carga, generación, consulta o descarga de un documento |
| Datos | Archivo, metadatos acordados e identificador recuperable |
| Comportamiento esperado | El archivo se asocia solo cuando se confirma el guardado; el permiso se valida antes de recuperarlo [Repositorio Digital §2 a §4]. Una operación que exige evidencias o documentos obligatorios no concluye mientras no estén confirmados |
| Distinción de fallos | El fallo al cargar un documento obligatorio impide concluir la operación; el fallo al enviar una notificación posterior no la afecta (ficha 4.3.6) |
| Duplicidad y reintentos | Reintentar no duplica registros; un fallo definitivo conserva los adjuntos previos |
| Trazabilidad | Archivo, registro asociado, usuario y fecha |
| Adaptación requerida | Contrato común del Repositorio para los módulos de NOVA |
| Pendientes | ACR B-71; límites de los documentos del hallazgo (B-31) |

### 4.3.6 Servicio de comunicaciones

| Aspecto | Definición |
|---|---|
| Estado | Avisos por etapa confirmados (capítulo 2); contrato y mecanismo pendientes (B-55) |
| Propietario y consumidor | Cada contexto decide el hecho y el destinatario; el servicio entrega |
| Propósito | Avisar, recordar y entregar documentos emitidos |
| Disparador | Los eventos de dominio y recordatorios del capítulo 3 |
| Datos | Destinatarios, asunto del aviso, referencia del registro y, en plan e informe, el documento |
| Comportamiento esperado | El aviso no condiciona la operación que lo origina. Las notificaciones del análisis y del plan de acción corresponden a ACR |
| Duplicidad y reintentos | Se distinguen cuatro comportamientos (tabla siguiente); la prevención de duplicidades no impide los reenvíos ni recordatorios autorizados |
| Trazabilidad | Destinatario, fecha y resultado del envío. El modelo en revisión no incluye las comunicaciones y no se le agregan tablas sin revisión [DECISIÓN D-48] |
| Adaptación requerida | Contrato del servicio |
| Pendientes | B-05, B-36, B-43 y B-55 |

| Comportamiento | Origen | Efecto |
|---|---|---|
| Notificación inicial | Hecho de negocio | Un envío por hecho y destinatario |
| Reintento técnico | Fallo del envío | Completa la misma notificación; no es un nuevo hecho |
| Reenvío manual | Un usuario autorizado lo solicita | Nuevo envío, registrado con su usuario y fecha |
| Recordatorio automático | Periodicidad de la regla mientras el registro siga pendiente | Nuevo envío en cada periodo; cesa cuando deja de estar pendiente |

La notificación de la solicitud de evaluación de auditores es de ADT; PLA no la duplica (RN-AU-ADT-07, RN-AU-PLA-14).

### 4.3.7 Datalake de TASA

| Aspecto | Definición |
|---|---|
| Estado | Destino confirmado; mecanismo y responsable fuera de este documento [DECISIÓN D-53] |
| Propietario y consumidor | Auditorías es dueño de la información; la consumen los tableros del negocio |
| Propósito | Construir los indicadores, que no forman parte de esta versión [DECISIÓN D-18] |
| Disponibilidad funcional | La información del módulo está disponible para los tableros; no se definen indicadores, estructuras de publicación ni frecuencias sin un requerimiento aprobado |
| Entrega técnica | Disparador, mecanismo y frecuencia los define el equipo técnico |
| Comportamiento esperado | La publicación no modifica ni bloquea las operaciones del módulo |
| Retorno | Ninguno |
| Adaptación requerida | A definir con el equipo técnico |
