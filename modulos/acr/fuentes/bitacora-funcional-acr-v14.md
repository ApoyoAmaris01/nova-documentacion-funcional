# Bitácora funcional del módulo ACR transversal

Registro de decisiones · Proyecto NOVA · Línea base funcional V14 · Corte: 03 de diciembre de 2026
Responsable del registro: Alberth Fabian Caycho Infantes

Fuente: documento "Bitacora-Funcional-ACR-V14-Ampliada" subido directamente al chat y transcrito aquí tal como fue entregado.

## 1. Propósito y alcance del registro

Consolidar las decisiones funcionales, precisiones de negocio, cambios de criterio y límites de alcance discutidos con los sistemas de origen y con Ernesto. Este documento complementa el prototipo HTML: registra el porqué, la responsabilidad funcional, la evolución y las exclusiones que no se deducen únicamente de una pantalla.

La V14 es la línea base de trabajo acordada internamente; la socialización de una propuesta no equivale a una conformidad formal del owner. La bitácora distingue las decisiones de alcance registradas de los asuntos aún pendientes de corroboración.

## 2. Secuencia de reuniones y revisiones

| Periodo / instancia | Objeto y resultado registrado |
|---|---|
| 09/11 · Gerencia SSOMA | Necesidad de mapear los procesos que generan ACR y revisar con especialistas; aprobación formal de SSOMA pendiente en el acta. |
| 10–26/11 · Diseño y especialistas | Definición de roles, mapa de causas, controles, plazos, evidencias e indicadores. Revisión con Eduardo Tengan; SHO con César Jiménez y referencia a Edwards. |
| 25–26/11 y 01/12 · Auditorías | Contraste de gatilladores, SAC/PAC y eficacia. La reunión de socialización fue informativa. |
| 01/12 · Calidad | Socialización del escenario V13 y precisión de designación de verificador de eficacia. |
| 01/12 · Ernesto; 02/12 · V14 | Revisión de alcance y backlog; consolidación de la línea base sin intervenir sistemas de origen. |

## 3. Estados de trazabilidad

Línea base: decisión funcional recogida en el cierre de trabajo V14. Socializado: propuesta informada, no aprobación formal. Pendiente: regla que requiere confirmación o evidencia adicional. Backlog: excluido de la entrega inicial. Sustituido: criterio anterior que ya no gobierna la release.

Las referencias S01–S08 se detallan al final. Los periodos no exactos corresponden a la reconstrucción de conversaciones de trabajo, no a fechas de actas verificadas.

## Decisiones transversales

### 4. Recepción y elaboración

Diseño interno y revisión metodológica · noviembre de 2026 · S01, S02, S03, S07, S08

**TR-01 | Un módulo común, sin sustituir al origen**
Línea base · revisión transversal / Ernesto 01/12 · S01, S03
El ACR recibe casos derivados y centraliza la elaboración del análisis, el plan y el seguimiento de acciones. El registro de negocio y los procesos específicos permanecen en el sistema que los origina.

**TR-02 | Alta derivada y trazabilidad del caso**
Línea base · revisión 10–26/11 · S01, S07
La derivación desde el origen conserva su identificación y contexto. El detalle consultable debe respetar los datos propios de cada sistema, sin convertir al ACR en una réplica del origen. El alta manual de observaciones se excluye de la V14.

**TR-03 | Asignación del responsable**
Línea base · revisión 26/11 / Auditorías · S07, S08
El caso puede llegar con responsable o sin él. Si no existe, el coordinador lo asigna en ACR. El responsable ACR elabora y subsana la propuesta hasta su aprobación; no es responsable de ejecutar ni revisar las evidencias de todas las acciones.

**TR-04 | Plazo de elaboración**
Pendiente de precisión por origen · 24–26/11 · S03, S07
Se trabajó con una referencia de 7 días desde el gatillado, no desde la asignación. Debe distinguirse del plazo de cada acción. En Auditorías se mencionaron plazos de 15/7 días cuya aplicación exacta no quedó confirmada; no se debe homologar automáticamente.

**TR-05 | Definición del problema y equipo**
Línea base funcional · noviembre · S01, S03, S06
La elaboración incluye contexto del problema, participantes del análisis y metodología de diagnóstico. El formato ACR existente aporta la referencia 5W+1H y 5 porqués. No se deduce de dicho formato que todos sus campos deban ser obligatorios para todo origen.

**TR-06 | Plan de acción y controles**
Línea base · revisión metodológica · S01, S03, S07
Las acciones se relacionan con las causas que pretenden tratar y cuentan con responsable y fecha de compromiso. La clasificación corto/mediano/largo se selecciona manualmente donde aplique; no se calcula sin una regla de negocio confirmada. Los controles complementarios dependen del origen.

### 5. Mapa de causas y sustento

Revisión con Eduardo Tengan y SHO · noviembre de 2026 · S03, S06, S07

**MC-01 | Sustitución del formato lineal por mapa dinámico**
Línea base · revisión metodológica 24–26/11 · S03, S07
Se adopta un editor de nodos y relaciones con referencia a SHO y una interacción tipo draw.io. Permite representar ramas y distintos niveles de profundidad en lugar de obligar a llenar una tabla rígida de cinco porqués.

**MC-02 | Lectura jerárquica y niveles**
Línea base · ajuste V9 · S07
Los nodos se identifican visualmente por nivel y se centran para facilitar su lectura. El análisis debe conservar la estructura de relaciones entre causas, aun si se modifica la distribución gráfica.

**MC-03 | Reubicación automática**
Línea base · ajuste V9 · S07
Si un porqué pasa a responder a otro porqué, se reubica en el nivel correspondiente y conserva sus relaciones. La reorganización del mapa no debe exigir volver a registrar el análisis.

**MC-04 | Identificación de causas raíz**
Línea base · revisión 24/11 · S03, S07
Las causas terminales (últimos nodos de las ramas) son candidatas a causa raíz dentro del criterio trabajado. Su identificación alimenta el plan de acción. La profundidad no es por sí sola un criterio de validación metodológica.

**MC-05 | Validación de causa raíz y documentos**
Línea base · revisión V9 · S03, S07
El control "Validar causa raíz" despliega información y permite incorporar sustento documental cuando corresponde. Se trata de un control complementario de diagnóstico; no equivale a la evaluación de eficacia posterior del plan.

**MC-06 | Relaciones lógicas avanzadas Y/O**
Backlog · cierre de V14 · S01, S03, S07
La representación explícita de relaciones Y, O o Y/O entre causas fue discutida durante el refinamiento. Se excluye de la entrega inicial; queda pendiente definir la semántica y restricciones antes de su desarrollo.
Razón del cambio: facilitar investigaciones simples y complejas con un componente común sin trasladar al módulo todas las particularidades de SHO.

### 6. Aprobación, seguimiento y cierre

Refinamiento de flujo y cierre de alcance · noviembre–02/12 · S01, S03, S07, S08

**FL-01 | Aprobación de propuesta y retorno**
Línea base · diseño 10/11 y revisión transversal · S07
El análisis y plan se remiten a revisión. Una propuesta observada retorna al responsable ACR para subsanar; la aprobación habilita las acciones. Los niveles de aprobación particulares no se homologan sin considerar el origen.

**FL-02 | Separación de responsabilidades**
Línea base · diseño 10/11 · S07
Tras la aprobación, cada responsable de acción registra y subsana su evidencia; los coordinadores/evaluadores autorizados revisan. El responsable de elaborar el ACR no asume automáticamente estas funciones. Los roles concretos deben respetar la configuración del origen.

**FL-03 | Observación de evidencias**
Línea base · revisión de alcance 01/12 · S01, S07
La evidencia observada retorna al responsable de esa acción para subsanación y nueva evaluación. No implica reiniciar el análisis completo. Esta observación sí permanece en V14; no confundir con hallazgos de tipo observación sin ACR.

**FL-04 | Reprogramación con sustento**
Línea base; reglas particulares pendientes · S01, S07, S08
La reprogramación requiere un flujo controlado y motivo/sustento. Se conserva la trazabilidad de los cambios. Quién puede aprobar y los límites de fecha se mantienen según reglas del sistema de origen o se validan en el detalle funcional.

**FL-05 | Avance y adherencia**
Línea base · revisión 24–26/11 · S03, S07
El avance refleja las acciones completadas; la adherencia evalúa el cumplimiento temporal. El vencimiento afecta la adherencia y reprogramar no debe borrar el incumplimiento histórico. La fórmula exacta y el tratamiento de casos límite quedan por formalizar.

**FL-06 | Cierre del expediente y eficacia externa**
Línea base · EventStorming / cierre 01–02/12 · S01, S07
Al aprobarse todas las evidencias aplicables, finaliza el seguimiento ACR y se comunica el resultado al origen. La eficacia no condiciona el cierre del ACR transversal; el origen gestiona su evaluación y eventual reproceso según sus reglas.

**FL-07 | Separación de hitos**
Línea base · cierre de flujo · S07
Se distingue la aprobación del análisis y plan del cierre integral del seguimiento. La expresión inicial "cerrar ACR al aprobar" se entiende como cierre de elaboración, no como finalización de todas las acciones.

## Sistema de origen 01

### 7. Higiene Ocupacional (SHO)

Revisión con César Jiménez; aporte metodológico de Eduardo Tengan y referencia a Edwards · S03, S07

**SHO-01 | La gestión de monitoreo permanece en SHO**
Línea base · cierre V14 · S01, S03
SHO conserva el diagnóstico ocupacional, la gestión de monitoreos y sus decisiones operativas. ACR atiende el análisis y el plan asociado a los casos derivados, sin sustituir el proceso de Higiene Ocupacional.

**SHO-02 | Contexto y sustento del diagnóstico**
Línea base · revisión SHO · S01, S03
Se mantiene el vínculo con el registro de origen y sus antecedentes para justificar el análisis. Los datos particulares de SHO sirven de contexto; no se vuelven campos transversales obligatorios para los demás sistemas.

**SHO-03 | Vinculación de causas, acciones y controles**
Línea base · revisión SHO / cierre · S01, S03
Los controles pertinentes al caso pueden asociarse a las causas y acciones del ACR. La revisión contempló atributos específicos como efecto, tipo de control y responsable. Su obligatoriedad y homologación requieren detalle de integración; la gestión independiente de controles SHO queda fuera de la V14.

**SHO-04 | Asignación y revisión de responsabilidades**
Socializado / por corroborar · revisión SHO · S03
La propuesta muestra coordinador, responsable ACR, responsable de acción y evaluador de evidencias. También se discutió la participación del líder de proceso y Excelencia Operacional SSOMA. El nivel exacto de autorización propio de SHO no quedó formalizado en la evidencia recuperada.

**SHO-05 | Reprogramaciones y retorno de resultados**
Línea base para acciones; pendiente interfaz específica · S01, S03
El ACR controla las fechas de sus acciones. SHO conserva el control del monitoreo y sus reprogramaciones. El retorno del resultado no debe crear una segunda gestión del caso; el contrato de datos o cambios de pantalla se dejan para definición posterior.

**SHO-06 | Gatillador y controles fuera de ACR**
Pendiente / backlog · cierre V14 · S01, S03
La revisión mostró casos derivados desde monitoreo, pero no permite afirmar una condición universal de activación automática. Los nuevos gatilladores y la administración independiente de controles se mantienen fuera del alcance inicial.

## Sistema de origen 02

### 8. SIGTASA Auditorías

Contraste 25–26/11; socialización informativa 01/12 · S01, S04, S07, S08

**AUD-01 | No conformidades que requieren ACR**
Línea base de trabajo · revisión Auditorías · S07
Las no conformidades Menor, Mayor, Crítica y Seria requieren ACR según el criterio trabajado. El caso se gatilla desde Auditorías. Las observaciones sin necesidad de análisis no se atienden como alta manual en la V14.

**AUD-02 | Hallazgo con o sin responsable**
Línea base · revisión Auditorías · S07, S08
Si el hallazgo ya cuenta con responsable, se recibe esa asignación; de lo contrario se completa en ACR. La asignación no exige duplicar el registro de hallazgo.

**AUD-03 | Generación de SAC y plan de acciones**
Regla del origen preservada · 25/11 · S04, S08
La aprobación del ACR habilita la SAC (Solicitud de Acción Correctiva) y su PAC (Plan de Acción Correctiva). Se conserva la referencia con hallazgo, análisis y acciones para que Auditorías mantenga su gestión.

**AUD-04 | Doble evaluación de evidencias**
Línea base de trabajo · revisión Auditorías · S07
Las evidencias pasan por niveles local y corporativo. Si una evidencia es observada, retorna a subsanación según el flujo correspondiente; no se considera completa hasta cumplir la aprobación exigida.

**AUD-05 | Designación y evaluación de eficacia desde SAC**
Línea base V14 · cierre 02/12 · S01, S04
Al completarse el PAC, Auditorías habilita en la SAC la designación del verificador y fecha y el envío de la evaluación cuando aplica. La conclusión de eficacia es única por PAC, no por cada acción. No se añade dicha evaluación a la ejecución transversal del ACR.

**AUD-06 | Resultado no eficaz y versionamiento**
Regla del origen preservada · S04, S07
Cuando el resultado es no eficaz, Auditorías conserva el antecedente y habilita una versión sucesora vinculada (p. ej., HA001-I, HA001-II). El reproceso se gestiona desde el origen; no se borra la historia.

**AUD-07 | Reprogramación y alcance de socialización**
Regla del origen / socializado · S04, S08
En Auditorías, coordinador/propietario modifica fecha con motivo obligatorio y contador de reprogramaciones desde cero. La sesión informativa no generó nuevos acuerdos funcionales ni aprobación definitiva; los plazos 15/7 siguen por precisar.

## Sistema de origen 03

### 9. SIGTASA Calidad

Socialización 01/12; precisión de verificación consolidada 02/12 · S01, S05, S07, S08

**CAL-01 | Derivación del hallazgo y aprobación del ACR**
Línea base de trabajo · escenario V13 · S05, S07
Se conserva el hallazgo en Calidad, con responsable y contexto para el análisis. La aprobación del ACR habilita el tratamiento mediante SAC/plan de acciones, sin alterar el flujo funcional ya definido en Calidad.

**CAL-02 | Revisión de evidencias**
Línea base · revisión Calidad · S05, S07
Se preserva la evaluación de evidencias según los niveles local/corporativo aplicables. Una observación de evidencia genera subsanación de la acción correspondiente; no implica convertir el hallazgo a un nuevo ACR.

**CAL-03 | Designación de verificador y fecha en ACR**
Línea base V14 · precisión 01–02/12 · S01, S08
A diferencia de Auditorías, Calidad permite que desde ACR se designe un verificador y una fecha de eficacia para todo el plan. La V13 socializada no refleja necesariamente esta precisión; para la designación debe usarse V14.

**CAL-04 | Evaluación de eficacia por acción en el origen**
Línea base V14 · precisión 01–02/12 · S01, S08
Al completarse el plan, el verificador designado evalúa la eficacia de cada acción en SIGTASA Calidad. La conclusión y el eventual reproceso permanecen en Calidad. Designar por plan y evaluar por acción son dos decisiones diferentes.

**CAL-05 | Reglas particulares de reprogramación**
Regla del origen; no homologar · S05, S08
La documentación de Calidad establece reprogramación con motivo, respaldo e historial, y restricciones respecto de la fecha de eficacia. Los ajustes que exijan cambios adicionales de reglas o pantallas del origen quedan en backlog; no se impone una nueva regla transversal.

**CAL-06 | Verificador diferente por acción**
Backlog · pendiente presentar a Ernesto · S01, S08
La reunión con Calidad recogió la posibilidad de asignar un verificador para cada acción. No fue comentada con Ernesto en la revisión de alcance. Se registra como mejora pendiente de priorización, no como acuerdo incluido en V14 ni como sustituto de la evaluación por acción ya prevista.

## Sistema de origen 04

### 10. SIGTASA SSOMA

Incidentes y Accidentes · reunión de Gerencia 09/11; revisión especialistas y cierre 01/12 · S01, S02, S07

**SSO-01 | Mapeo de los procesos que requieren ACR**
Compromiso registrado · Gerencia 09/11 · S02
Se planteó consolidar el mapeo de procesos que generan ACR y contrastarlo con Juan Diego Sánchez y Eduardo Tengan. El acta de Gerencia documenta el compromiso, no una aprobación final del módulo ACR.

**SSO-02 | Ruta vigente: Incidente/Accidente por Auditorías**
Línea base V14 · alcance presentado a Ernesto · S01
Para la entrega inicial se conserva la ruta de Incidente/Accidente a través de Auditorías, con vínculo al evento original para el informe. El ACR no incorpora una ruta directa que obligue a modificar sistemas de origen.

**SSO-03 | Evolución del criterio de integración**
Sustituido / backlog · 01–02/12 · S01, S07
Durante el análisis se propuso eliminar el paso por Auditorías y derivar el hallazgo directamente a ACR. En el cierre de alcance se dejó dicha integración directa en backlog, dado que implica intervenir el origen. Prevalece la ruta indicada en SSO-02.

**SSO-04 | Vínculo con informe de investigación**
Línea base · cierre V14 · S01
El resultado del tratamiento mantiene su relación con el evento de Incidente/Accidente para el informe. No se duplica en ACR la elaboración de datos generales, investigación, alerta ni lecciones aprendidas del origen.

**SSO-05 | Cierre de eventos de Seguridad**
Regla del origen preservada · cierre V14 · S01
Para eventos de Seguridad, el cierre requiere las acciones y el informe completos. Se diferencia el cierre del expediente ACR del cierre del evento de Incidente/Accidente. No se generaliza esta condición a otros enfoques sin validación.

**SSO-06 | Reapertura excepcional y otros módulos SSOMA**
Pendiente / fuera de alcance · 09/11 · S02
El acta recoge la revisión de trazabilidad y reapertura excepcional. No establece un mecanismo general aprobado para ACR. Tampoco se incorporan gatilladores nuevos desde SALVA o Gestor IPERC sin un acuerdo explícito y evaluación de alcance.

## Cierre de alcance

### 11. Backlog y cambios de criterio

Revisión con Ernesto 01/12; V14 consolidada 02/12 · S01, S07, S08

La decisión de alcance es mantener la entrega inicial del módulo ACR sin rediseñar los sistemas de origen. Todo cambio de pantallas, nuevas reglas o integración que obligue a modificarlos se registra para evaluación posterior.

| ID / mejora | Motivo y situación |
|---|---|
| BK-01 · Observaciones sin ACR | Retirar la creación y atención directa de observaciones que no requieren análisis. Se conserva la observación de evidencias en FL-03. |
| BK-02 · Verificador por acción | Propuesto en Calidad, no presentado a Ernesto. Pendiente priorización. V14 conserva designación de un verificador por plan. |
| BK-03 · SSOMA directo a ACR | Evitar el paso por Auditorías en una futura integración. Ruta vigente permanece vía Auditorías. |
| BK-04 · Controles SHO independientes | Mantener controles vinculados al ACR; no implementar gestión autónoma de controles SHO. |
| BK-05 · Lógica Y/O del mapa | Definir reglas, semántica y validaciones antes de incorporar relaciones avanzadas. |
| BK-06 · Excelencia Operacional | Participación y reglas particulares en revisión; no se agrega un flujo adicional sin validación. |
| BK-07 · Cambios en sistemas origen | Nuevos gatilladores, retornos, pantallas, reportes y reglas particulares de Calidad u otros orígenes. Requieren evaluación. |

### 12. Distribución de la eficacia en la V14

| Sistema | Designación | Evaluación / conclusión |
|---|---|---|
| Auditorías | En SAC, al completar el PAC | En Auditorías; conclusión única por PAC. |
| Calidad | En ACR, un verificador y una fecha por plan | En Calidad; evaluación por acción. |
| SHO / SSOMA | No se generaliza una regla | Se preserva el proceso propio del origen. |

La eficacia no se transforma en una etapa de cierre del ACR transversal.

## Trazabilidad documental

### 13. Fuentes y puntos por confirmar

Referencias de trabajo · estado al 03/12/2026

| Código | Documento / conversación y uso |
|---|---|
| S01 | Bitacora_Funcional_ACR_V14.docx, corte 02/12. Registro previo de alcance, reglas de eficacia y backlog. |
| S02 | Acta_Reunion_Gerencia_SIGTASA_SSOMA_2026-11-09.docx. Agenda, compromisos y estado de conformidad. |
| S03 | NOVA_Modulo_ACR_Propuesta_SHO_Corregido(1).pptx. Propuesta de revisión SHO, mapa, roles y retorno; no equivale a acta aprobada. |
| S04 | SIGTASA_Auditorias_Bitacora_Funcional.docx, 25/11. Reglas de SAC, PAC, eficacia, versionamiento y reprogramación recuperadas del contexto. |
| S05 | SIGTASA_Calidad_Documento_Funcional_V1.docx. Reglas del origen, incluidas reprogramaciones. |
| S06 | Formato ACR.xlsx. Referencia de metodología y campos de diagnóstico; no demuestra acuerdos de reuniones. |
| S07 | Historial de trabajo del proyecto MODULO ACR (10/11–02/12): refinamientos, EventStorming, socializaciones y cierre de alcance. |
| S08 | Reconstrucción del contexto de reuniones de Auditorías y Calidad (01/12), revisión Ernesto y cierre V14 (02/12). Contrastar con transcripciones originales. |

**Puntos que requieren corroboración**

1. Fecha y participantes exactos de las revisiones con Eduardo Tengan, Juan Diego Sánchez, César Jiménez y Edwards; precisar qué decisiones fueron formalmente aceptadas por cada owner.
2. Confirmar los plazos de elaboración por origen (7 días y referencia 15/7), niveles de aprobación SHO y reglas específicas de reprogramación, indicadores y gatilladores.
3. Contrastar las transcripciones originales «compromiso de desarrollo - SIGTASA Auditorias(1).vtt» y «Presentacion de Propuesta Modulo de ACR.vtt», el HTML V14 y el PPT de Ernesto. No se dispuso de sus archivos íntegros en esta revisión; los detalles reconstruidos no sustituyen una minuta firmada.

Entrega asociada: HTML Modulo_ACR_V14_Release_Final.html, PPT de alcance, tablero EventStorming objetivo y esta bitácora. El documento registra acuerdos y sus límites, no constituye autorización formal de desarrollo.
