# 4. Interacciones entre dominios

## 4.1 Casos de uso cross-domain

### CU-CD-ACR-01 · Derivar un caso desde el origen y crear el expediente

- **Dominios que participan:** Sistema de origen (EXT02), BC03 Integración con orígenes, BC01 Expediente ACR, Notificaciones (EXT04).
- **Disparador:** el sistema de origen determina que una situación requiere análisis de causa raíz y envía el contrato común. [EVENTSTORMING #01]
- **Secuencia de operaciones:**
  1. El origen envía el contrato común con sistema de origen, referencia, título, descripción, clasificación, forma de registro, contexto del origen y, opcionalmente, el responsable.
  2. BC03 valida el contrato (RN-ACR-IO-02) y busca la pareja sistema de origen y referencia (RN-ACR-IO-01).
  3. Si la pareja ya existe, BC03 registra el caso recibido como Ya vinculado, no crea otro expediente y devuelve el expediente existente con su fecha de gatillado.
  4. Si no existe, BC03 entrega el caso a BC01, que crea el expediente con el código `ACR-AAAA-NNN` y calcula la fecha límite (RN-ACR-IO-07).
  4a. BC03 determina el enfoque según RN-ACR-IO-22 y BC01 lo conserva en el expediente.
  5. BC03 valida el identificador del responsable en Seguridad NOVA (en SHO, el responsable que SHO resolvió por área). Si es válido, BC01 deja el expediente En elaboración y registra la asignación; si falta o es inválido, lo deja Pendiente de asignación sin responsable vinculado. En caso de identificador inválido, BC03 devuelve el motivo al origen (RN-ACR-IO-03).
  6. BC01 registra el evento del historial y EXT04 avisa al responsable o al Coordinador ACR.
- **Datos intercambiados:** contrato común de derivación (Anexo A).
- **Reglas que aplica:** RN-ACR-IO-01, RN-ACR-IO-02, RN-ACR-IO-03, RN-ACR-IO-04, RN-ACR-IO-07, RN-ACR-IO-17, RN-ACR-IO-22.

```mermaid
flowchart TB
  subgraph O[Sistema de origen]
    O1([Detecta una situación que requiere ACR]) --> O2[Envía el contrato común]
  end
  subgraph B3[BC03 Integración con orígenes]
    B31{¿Contrato válido?}
    B32{¿Origen y referencia ya existen?}
    B33[Registra caso recibido: Ya vinculado]
    B34[Registra caso recibido: Expediente creado]
  end
  subgraph B1[BC01 Expediente ACR]
    B11[Crea el expediente y calcula la fecha límite]
    B12{¿Responsable válido?}
    B13[Estado En elaboración]
    B14[Estado Pendiente de asignación]
    B15([Registra historial y avisa])
  end
  O2 --> B31
  B31 -- No --> O3([Rechaza: Indica la referencia de origen.])
  B31 -- Sí --> B32
  B32 -- Sí --> B33 --> B16([Devuelve el expediente existente])
  B32 -- No --> B34 --> B11 --> B12
  B12 -- Sí --> B13 --> B15
  B12 -- No --> B14 --> B15
```

### CU-CD-ACR-02 · Aprobar el plan y habilitar la ejecución

- **Dominios que participan:** BC01, BC02, BC03 (solo en SHO para el control), Notificaciones.
- **Disparador:** el Coordinador ACR aprueba la propuesta. [EVENTSTORMING #05]
- **Secuencia de operaciones:**
  1. BC01 valida que el aprobador está habilitado según RN-ACR-24, no es el responsable del análisis y que el expediente está Pendiente de aprobación (RN-ACR-21).
  2. BC01 pasa el expediente a En ejecución, registra aprobador y fecha y fija la fecha original de cada acción (RN-ACR-22).
  3. BC01 entrega las acciones a BC02, que las deja en Pendiente de evidencia.
  4. Si el origen es SHO, BC02 genera un control por acción con el identificador `CTRL-<código ACR>-<n.º de acción>` y BC03 lo vincula al Registro de Controles de SHO (simulado).
  5. EXT04 avisa a cada Responsable de acción.
- **Datos intercambiados:** plan aprobado (acciones, responsables, fechas compromiso).
- **Reglas que aplica:** RN-ACR-21, RN-ACR-22, RN-ACR-24, RN-ACR-SA-21.

```mermaid
flowchart TB
  subgraph B1[BC01 Expediente ACR]
    A1([Coordinador revisa la propuesta]) --> A2{¿Aprueba?}
    A2 -- No --> A3[Devuelve con motivo: estado Observado]
    A2 -- Sí --> A4[Estado En ejecución; registra aprobador y fecha]
  end
  subgraph B2[BC02 Seguimiento de acciones]
    A5[Acciones en Pendiente de evidencia]
  end
  subgraph B3[BC03 Integración con orígenes]
    A6{¿Origen SHO?}
    A7[Genera un control por acción]
  end
  A4 --> A5 --> A6
  A6 -- Sí --> A7 --> A8([Avisa a los responsables de acción])
  A6 -- No --> A8
```

### CU-CD-ACR-03 · Cerrar el expediente y retornar el resultado al origen

- **Dominios que participan:** BC02, BC01, BC03, Sistema de origen.
- **Disparador:** la última evidencia pendiente se aprueba en el último nivel de revisión. [EVENTSTORMING #08 a #10]
- **Secuencia de operaciones:**
  1. BC02 deja la acción Completada y registra el evento "Acción completada" (o "Control completado" en SHO).
  2. BC02 informa a BC01 la acción completada (RN-ACR-SA-25).
  3. BC01 comprueba que todas las acciones están Completadas y que hay al menos una (RN-ACR-26).
  4. BC01 pasa el expediente a Cerrado, registra la fecha de cierre y el historial "ACR cerrado automáticamente".
  5. BC03 genera el retorno según el origen (RN-ACR-IO-09) y lo registra como simulado.
  6. El origen continúa su flujo: verificación de eficacia, informe, reprogramación del monitoreo u otro proceso propio.
- **Datos intercambiados:** resultado de cierre (Anexo A).
- **Reglas que aplica:** RN-ACR-SA-02, RN-ACR-SA-25, RN-ACR-26, RN-ACR-IO-08, RN-ACR-IO-09, RN-ACR-IO-10, RN-ACR-IO-14.

```mermaid
flowchart TB
  subgraph B2[BC02 Seguimiento de acciones]
    C1([Última evidencia aprobada en el último nivel]) --> C2[Acción Completada] --> C3[Informa a BC01]
  end
  subgraph B1[BC01 Expediente ACR]
    C4{¿Todas las acciones completas?}
    C5[Expediente Cerrado]
  end
  subgraph B3[BC03 Integración con orígenes]
    C6[Genera retorno por origen]
  end
  subgraph O[Sistema de origen]
    C7([Continúa su flujo y verifica la eficacia])
  end
  C3 --> C4
  C4 -- No --> C8([Continúa el seguimiento])
  C4 -- Sí --> C5 --> C6 --> C7
```

### CU-CD-ACR-04 · Reprogramar una acción con límite de eficacia

- **Dominios que participan:** BC02, BC01 (programación de eficacia, solo Calidad), Notificaciones.
- **Disparador:** el Responsable de acción solicita cambiar la fecha compromiso. [BITÁCORA FL-04]
- **Secuencia de operaciones:**
  1. BC02 valida que la acción no esté completada, que el expediente esté En ejecución y que no haya otra solicitud pendiente (RN-ACR-SA-13).
  2. BC02 registra la solicitud y avisa al Coordinador ACR.
  3. El Coordinador ACR evalúa; si es el solicitante, el módulo lo impide (RN-ACR-SA-14).
  4. Si aprueba, BC02 comprueba que, en SIGTASA Calidad, la fecha nueva no supera la fecha de eficacia que BC01 conserva.
  5. BC02 actualiza la fecha vigente y conserva la original.
  6. Si el Coordinador ACR necesita una fecha mayor, modifica primero la programación de eficacia en BC01 y luego aprueba.
- **Datos intercambiados:** fecha vigente, fecha propuesta, fecha de eficacia.
- **Reglas que aplica:** RN-ACR-SA-13, RN-ACR-SA-14, RN-ACR-SA-15, RN-ACR-25, RN-ACR-IO-15.

### CU-CD-ACR-05 · Derivar un incidente o accidente de SIGTASA SSOMA por Auditorías

- **Dominios que participan:** SIGTASA SSOMA, SIGTASA Auditorías, BC03, BC01.
- **Disparador:** SIGTASA SSOMA gestiona un incidente o accidente que requiere ACR. [BITÁCORA SSO-02]
- **Secuencia de operaciones:**
  1. El evento que requiere ACR genera en SIGTASA Auditorías un hallazgo bajo ISO 45001 (Seguridad y Salud en el Trabajo) o ISO 14001 (Medio Ambiente). El hallazgo conserva el vínculo con el evento original; su clasificación contractual está pendiente (B-39).
  2. SIGTASA Auditorías, mediante su flujo de tratamiento de hallazgos, gatilla el ACR enviando el contrato común con SIGTASA SSOMA como sistema de origen y el código del evento como referencia de origen.
  3. El módulo crea el expediente con el sistema de origen SIGTASA SSOMA y lo asigna al Coordinador ACR de SIGTASA SSOMA.
  4. SIGTASA SSOMA consulta mediante SIGTASA Auditorías el alcance básico del ACR asociado al evento, por la pareja SIGTASA SSOMA y código del evento (RN-ACR-IO-11 y Anexo A.3). No recibe el detalle adicional que Auditorías consulta para sus propios hallazgos.
  5. Al cerrar el expediente, el módulo comunica a SIGTASA Auditorías un único retorno Resultado vinculado al evento para ambos enfoques; Auditorías lo pone a disposición de SIGTASA SSOMA para el informe y, en Medio Ambiente, para su propia verificación de eficacia.
  6. El Informe de Investigación lo elabora SIGTASA SSOMA para el enfoque de Seguridad y Salud en el Trabajo; en Medio Ambiente se mantiene el flujo de Lecciones Aprendidas del origen. SIGTASA SSOMA cierra el evento cuando están completos las acciones y el informe.
  7. Con enfoque de Seguridad no hay verificación de eficacia. Con enfoque de Medio Ambiente, SIGTASA Auditorías continúa con su funcionalidad de verificación de eficacia, consultando el hallazgo, causas y plan de acción completado (RN-ACR-IO-10).
- **Datos intercambiados:** contrato común, consulta del ACR asociado al evento y resultado de cierre vinculado al evento.
- **Reglas que aplica:** RN-ACR-IO-12, RN-ACR-IO-14, RN-ACR-IO-09, RN-ACR-26.

### CU-CD-ACR-06 · Designar y consultar la eficacia según el origen

- **Dominios que participan:** BC01, BC03, SIGTASA Calidad, SIGTASA Auditorías, SHO, SIGTASA SSOMA.
- **Disparador:** el Coordinador ACR de Calidad aprueba el plan, o el plan llega al 100 %. [BITÁCORA FL-06, §12 Distribución de la eficacia; DEF. ANALISTA 04/12/2026]
- **Secuencia de operaciones:**
  1. Calidad: el Responsable del ACR envía la propuesta sin designar al verificador. Al aprobar, el Coordinador ACR de Calidad designa un verificador y una fecha para todo el plan en el módulo (RN-ACR-25) y el módulo pone a disposición de Calidad el plan aprobado, con lo que Calidad genera una única SAC (RN-ACR-IO-21).
  2. Al cerrar el expediente de Calidad, BC03 retorna plan, verificador y fecha vigentes y resultados; Calidad verifica la eficacia por acción en su sistema y gestiona el tratamiento posterior.
  3. Auditorías: al cerrar el expediente, BC03 retorna el PAC completado; Auditorías habilita en su funcionalidad de verificación de eficacia la designación del verificador y la fecha, y la conclusión de eficacia es única por PAC en Auditorías.
  4. SIGTASA SSOMA: para Medio Ambiente, el resultado recibido por Auditorías habilita su funcionalidad de verificación de eficacia; para Seguridad y Salud no aplica. SHO conserva su proceso propio.
- **Reglas que aplica:** RN-ACR-25, RN-ACR-IO-09, RN-ACR-IO-10, RN-ACR-IO-15.

| Sistema | Designación | Evaluación o conclusión |
|---|---|---|
| SIGTASA Auditorías | En la funcionalidad de verificación de eficacia, al completar el PAC | En Auditorías; conclusión única por PAC |
| SIGTASA Calidad | En el módulo, por el Coordinador ACR al aprobar el plan: un verificador y una fecha por plan | En Calidad; verificación por acción |
| SIGTASA SSOMA · Medio Ambiente | En la funcionalidad de verificación de eficacia de Auditorías | En Auditorías, a partir del hallazgo y del ACR completado |
| SIGTASA SSOMA · Seguridad y Salud | No aplica | No aplica |
| SHO | No se contempla en el alcance vigente | Se conserva el proceso propio del origen |

## 4.2 Coordinación y orquestación

| Flujo | Orquestador | Tipo | Reintentos |
|---|---|---|---|
| Recepción de un caso derivado | BC03 | Síncrono: el origen recibe la confirmación del expediente creado o vinculado | El origen reenvía el mismo contrato; la clave sistema de origen más referencia garantiza que no se duplica |
| Aprobación del plan hacia ejecución | BC01 | Síncrono dentro del módulo | No aplica |
| Generación de controles de SHO | BC02 | Síncrono dentro de la aprobación | Reintento manual de soporte si el vínculo al origen falla; en esta versión es simulado |
| Cierre del expediente | BC01, a partir de BC02 | Síncrono tras la última aprobación de evidencia | No aplica |
| Retorno al origen | BC03 | Asíncrono respecto del cierre; registra el resultado | Política estándar adoptada: reintentos con espera creciente y tope ante fallos transitorios; alerta y reencolado manual por soporte ante fallos permanentes. Valores en el capítulo 8 |
| Comunicación de la aprobación (SIGTASA Calidad) | BC03 | Asíncrono respecto de la aprobación; registra el resultado | La misma política de reintentos; reiterar la misma aprobación no duplica registros |
| Avisos a perfiles | EXT04 | Asíncrono | En esta versión se muestran en el módulo |

El reporte de fallos de comunicación para soporte (P-15) es independiente de los avisos a perfiles. ACR genera un archivo de texto para consulta restringida; no lo publica en las notificaciones del módulo ni lo envía a otro sistema. [DEF. ANALISTA 14/12/2026]

[DEF. ANALISTA 03/12/2026 · Política estándar de reintentos]

## 4.3 Fichas de integración por sistema de origen

Cada ficha resume qué envía el origen (conexión), qué recibe el origen (retorno) y qué controles complementarios son propios del origen y se conservan. Las reglas que cambian por origen son parámetros del módulo; no se homologan. [BITÁCORA FL-01, FL-04, SHO-05, CAL-05, AUD-07]

### 4.3.1 SIGTASA Auditorías

| Aspecto | Definición | Fuente |
|---|---|---|
| Gatillador | Registro formal de un hallazgo de tipo no conformidad Menor, Mayor, Crítica o Seria. El caso se gatilla desde Auditorías. Las observaciones sin necesidad de análisis no entran. | BITÁCORA AUD-01 |
| Referencia de origen | Código de hallazgo, por ejemplo `HAL-2026-049` | HTML V14 |
| Formas de registro en el origen | Ejecución de auditoría, Registro manual, Carga masiva | HTML V14 |
| Contexto que viaja | Identificador de auditoría, tipo de auditoría, norma, versión, cláusula y proceso | HTML V14 |
| Responsable | Si el hallazgo trae un responsable válido, se recibe; si falta o es inválido, se asigna en el módulo (RN-ACR-IO-03). La asignación no duplica el registro del hallazgo. | BITÁCORA AUD-02 |
| Niveles de revisión de evidencias | Local y Corporativa; la evidencia no se completa hasta cumplir ambas aprobaciones | BITÁCORA AUD-04 |
| Retorno al cerrar | PAC completado. Auditorías habilita en su funcionalidad de verificación de eficacia la designación del verificador y la fecha y el envío de la evaluación, cuando aplica. | BITÁCORA AUD-05 |
| Eficacia | Una conclusión por PAC, en Auditorías. Si es no eficaz, Auditorías conserva el antecedente y habilita una versión sucesora vinculada (por ejemplo HA001-I, HA001-II). | BITÁCORA AUD-05, AUD-06 |
| Reprogramación | Regla del origen: coordinador o propietario modifica la fecha con motivo obligatorio y contador de reprogramaciones desde cero. En ACR, el Responsable de acción solicita y el Coordinador ACR decide. La nueva fecha aprobada debe ser posterior al compromiso vigente; ACR no solicita, consulta ni aplica una fecha de eficacia de Auditorías. | BITÁCORA AUD-07; DEF. ANALISTA 14/12/2026; DECISIÓN D-65 |
| Controles complementarios del origen que se conservan | SAC y PAC, versionamiento del hallazgo, doble evaluación local y corporativa, contador de reprogramaciones | BITÁCORA AUD-03, AUD-04, AUD-06, AUD-07 |
| Clasificación de origen | No Conformidad Menor, Mayor, Crítica y Seria, conservadas como las envía el origen (RN-ACR-IO-19) | DEF. ANALISTA 04/12/2026 |
| Plazo de elaboración | 15 días calendario desde el gatillado (RN-ACR-IO-07) | DEF. ANALISTA 04/12/2026 |

### 4.3.2 SIGTASA Calidad

| Aspecto | Definición | Fuente |
|---|---|---|
| Gatillador | Hallazgo registrado en Calidad que requiere ACR, por ejemplo una no conformidad ISO 9001, generado por una auditoría interna o externa, un registro manual, una carga masiva o el tratamiento posterior en Calidad. El hallazgo se conserva en Calidad con responsable y contexto, y el origen funcional siempre es SIGTASA Calidad. | BITÁCORA CAL-01; DEF. ANALISTA 04/12/2026 |
| Referencia de origen | Código de hallazgo, por ejemplo `CAL-2026-040` | HTML V14 |
| Contexto que viaja | Fuente del hallazgo, forma de registro, norma, requisito, proceso, unidad de negocio, unidad operativa, área, referencia de auditoría y del antecedente cuando corresponden, y fecha y hora de registro; denominación y obligatoriedad por homologar (B-41) | DEF. ANALISTA 04/12/2026 |
| Responsable | Llega con el identificador del responsable del hallazgo. Si es válido, el expediente nace En elaboración sin asignación adicional; si falta o es inválido, aplica RN-ACR-IO-03. Un cambio autorizado antes de la aprobación se mantiene sincronizado entre ambos sistemas, sin reiniciar el plazo. Una actualización con identificador inválido se rechaza y conserva la asignación vigente; la aprobación bloquea la reasignación. | DEF. ANALISTA 04/12/2026 |
| Aprobación del ACR | La da el Coordinador ACR de Calidad habilitado según RN-ACR-24, con prioridad a quien realizó la última asignación en el módulo y con las excepciones de esa regla. El Responsable Local de Calidad es una persona que tiene los perfiles de Coordinador ACR y de Coordinador evaluador Local. | DEF. ANALISTA 03/12/2026 |
| Niveles de revisión de evidencias | Local y Corporativa | BITÁCORA CAL-02 |
| Designación de eficacia | La hace en el módulo el Coordinador ACR de Calidad al aprobar el plan, y la modifica con motivo durante la ejecución: un verificador y una fecha para todo el plan. El Responsable del ACR no la designa ni la necesita para enviar. | BITÁCORA CAL-03; DEF. ANALISTA 04/12/2026 |
| Retorno por hitos | Al aprobar, el plan aprobado con verificador y fecha, para que Calidad genere una única SAC; en la ejecución, el seguimiento; al cerrar, plan completado, resultados y verificador y fecha vigentes (RN-ACR-IO-21). | BITÁCORA CAL-04; DEF. ANALISTA 04/12/2026 |
| Eficacia | Calidad verifica la eficacia por acción, registra los resultados y concluye; el tratamiento posterior y un nuevo hallazgo permanecen en Calidad, y si requiere ACR llega como expediente nuevo con la referencia del antecedente. Designar por plan y verificar por acción son decisiones distintas; el verificador por acción es backlog. | BITÁCORA CAL-04; DEF. ANALISTA 04/12/2026 |
| Reprogramación | Regla del origen: motivo, respaldo e historial, con restricciones respecto de la fecha de eficacia. En el módulo la nueva fecha no supera la fecha de eficacia vigente; si la requiere posterior, el Coordinador ACR de Calidad ajusta antes la programación de eficacia. | BITÁCORA CAL-05; DEF. ANALISTA 04/12/2026 |
| Controles complementarios del origen que se conservan | SAC y plan de acciones de Calidad, tres niveles mínimos de porqué por rama según el documento funcional de Calidad (el módulo no impone esa regla al mapa), corte horario de las 17:00, conservado en el origen y aplicado en el módulo al plazo | BITÁCORA CAL-01, CAL-05; HTML V14 |
| Clasificación de origen | No Conformidad Menor, Mayor, Crítica y Seria, conservadas como las envía Calidad; la Oportunidad de Mejora y las observaciones que no requieren ACR no generan expediente (RN-ACR-IO-19, RN-ACR-IO-20) | DEF. ANALISTA 04/12/2026 |
| Plazo de elaboración | 15 días calendario desde la fecha base (RN-CAL-19 de su documento funcional); hasta las 17:00 inclusive es el mismo día y después, el siguiente; vence a las 23:59 (RN-ACR-IO-07) | DEF. ANALISTA 04/12/2026 |

### 4.3.3 SHO

| Aspecto | Definición | Fuente |
|---|---|---|
| Gatillador | Existencia de un Control de Alto Riesgo registrado en SHO. El caso llega desde el monitoreo ocupacional. No se amplía a nuevos gatilladores. | DOC-FE Q13; BITÁCORA SHO-06 |
| Referencia de origen | Código de monitoreo, por ejemplo `MON-2026-109` | HTML V14 |
| Contexto que viaja | Agente del monitoreo, GES, nivel de riesgo, fecha del monitoreo y fecha de recepción | HTML V14 |
| Responsable | El contrato de SHO trae el responsable que SHO resolvió por área; el Coordinador ACR de SHO puede reasignarlo. Si no llega un responsable válido, el Coordinador ACR de SHO asigna (RN-ACR-IO-03). El Líder de planta elabora el análisis. | EVENTSTORMING #02; ACR-FE Q12; DEF. ANALISTA 03/12/2026 |
| Coordinación y evaluación | El Coordinador ACR de SHO coordina. Las evidencias las revisa el perfil Coordinador evaluador · Higiene Ocupacional, que un administrador de Seguridad puede asignar a la misma persona (RN-ACR-31). | ACR-FE Q12; DEF. ANALISTA 03/12/2026 |
| Niveles de revisión de evidencias | Un nivel: Higiene Ocupacional | HTML V14 |
| Controles | Cada acción del plan es un control; al aprobar el plan se genera `CTRL-<código ACR>-<n.º>` vinculado al Registro de Controles de SHO. El tipo de control es EPP, Administrativo, Ingeniería, Sustitución o Eliminación. La evidencia queda asociada al control. | BITÁCORA SHO-03; HTML V14 |
| Retorno al cerrar | Resultado de cierre disponible para SHO. SHO gestiona la reprogramación del monitoreo en su propio sistema; el retorno no crea una segunda gestión del caso. | BITÁCORA SHO-05 |
| Cierre del ACR | El ACR termina cuando todas las acciones o controles están cerrados y aprobados. No sigue reglas propias de SIGTASA. | DOC-FE Q30 |
| Eficacia | No se generaliza una regla; se conserva el proceso propio de SHO. | BITÁCORA §12 |
| Reprogramación | Regla del origen para el monitoreo; en el módulo, solicitud sustentada y decisión del Coordinador ACR de SHO. | BITÁCORA SHO-05 |
| Controles complementarios del origen que se conservan | Diagnóstico ocupacional, gestión de monitoreos y sus decisiones operativas, administración de controles | BITÁCORA SHO-01, SHO-06, BK-04 |
| Clasificación de origen | Información del diagnóstico de higiene ocupacional (RN-ACR-IO-19) | DEF. ANALISTA 04/12/2026 |
| Plazo de elaboración | 7 días calendario desde el gatillado | HTML V14; DEF. ANALISTA 04/12/2026 |

### 4.3.4 SIGTASA SSOMA

| Aspecto | Definición | Fuente |
|---|---|---|
| Gatillador | Evento de Incidentes y Accidentes (INC/ACC) que requiere ACR. Genera en SIGTASA Auditorías un hallazgo bajo ISO 45001 (Seguridad y Salud en el Trabajo) o ISO 14001 (Medio Ambiente), y SIGTASA Auditorías lo gatilla con SIGTASA SSOMA como origen funcional. No se incorporan gatilladores nuevos desde SALVA ni Gestor IPERC. | BITÁCORA SSO-02, SSO-06; DEF. ANALISTA 03/12/2026 y 04/12/2026 |
| Clasificación de origen | Incidente/Accidente, sujeta a la confirmación del contrato vigente (B-39; RN-ACR-IO-19) | DEF. ANALISTA 04/12/2026 |
| Referencia de origen | Código del evento, por ejemplo `SSO-2026-042` | HTML V14 |
| Contexto que viaja | Ningún campo de contexto propio confirmado. El código del evento viaja como referencia de origen y la norma del hallazgo, como contexto del contrato de Auditorías (B-37). El módulo no recibe ni guarda el anexo de incidentes y accidentes. | DEF. ANALISTA 04/12/2026 |
| Consulta desde el origen | SIGTASA SSOMA consulta el ACR asociado al evento mediante SIGTASA Auditorías según RN-ACR-IO-11. La integración directa de SIGTASA SSOMA con el módulo es backlog (BK-03). | DEF. ANALISTA 04/12/2026 |
| Responsable | Asignado por el Coordinador ACR de SIGTASA SSOMA; un Coordinador ACR de SIGTASA Auditorías no gestiona el expediente (RN-ACR-IO-12) | HTML V14; DEF. ANALISTA 04/12/2026 |
| Niveles de revisión de evidencias | Dos niveles: Local y Corporativa | DEF. ANALISTA 04/12/2026 |
| Retorno al cerrar | Resultado del tratamiento vinculado al evento de incidente o accidente, comunicado a Auditorías para su disponibilidad en SSOMA y, en Medio Ambiente, para la verificación de eficacia en Auditorías. No se duplica en el módulo la elaboración de datos generales, investigación, alerta ni lecciones aprendidas del origen. | BITÁCORA SSO-04 |
| Cierre del evento en el origen | Para eventos de Seguridad el cierre del evento requiere las acciones y el informe completos; se diferencia del cierre del expediente ACR. | BITÁCORA SSO-05 |
| Eficacia | Seguridad (ISO 45001): no aplica. Medio Ambiente (ISO 14001): SIGTASA Auditorías designa el verificador y ejecuta la verificación en su funcionalidad correspondiente, consultando el hallazgo, las causas y el plan de acción completado; el plazo de tres meses de la minuta de Medio Ambiente se contrasta con Auditorías (B-40). El módulo no tiene interfaz de eficacia para SIGTASA SSOMA. | BITÁCORA §12; DEF. ANALISTA 04/12/2026 |
| Reapertura | No existe un mecanismo general aprobado de reapertura excepcional. | BITÁCORA SSO-06 |
| Plazo de elaboración | 5 días hábiles desde el gatillado, en eventos de Seguridad y de Medio Ambiente (RN-ACR-IO-07; B-38) | DEF. ANALISTA 04/12/2026 |
