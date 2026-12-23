## 5.3 Criterios de aceptación por caso de uso

### Definición de hecho

Un caso de uso se considera cumplido cuando: sus escenarios pasan; cada operación valida permisos y estado en el servidor; los mensajes coinciden con los literales del documento; las operaciones repetidas no duplican registros ni avisos; y los cambios quedan con usuario y fecha.

### Errores transversales

| Situación | Comportamiento |
|---|---|
| Fallo al registrar la operación | "Error al procesar su solicitud. Intente nuevamente."; no se da por registrada y se conservan los datos ingresados |
| Fallo posterior de una notificación | La operación no se revierte; la notificación se reintenta sin duplicar |
| Fallo de integración externa | La operación no se revierte; el efecto pendiente se reintenta o regulariza |
| Efecto pendiente entre dominios | Se completa o regulariza sin duplicar y se puede identificar |
| Sin permiso | "No tiene permiso para realizar esta operación." |
| Modificación simultánea | "La información fue modificada por otro usuario. Actualice la vista e intente nuevamente." |

Los escenarios usan datos ficticios. El identificador es CA-AU, dominio, número de caso y correlativo.

### Criterios provisionales y cobertura

Los escenarios cuya columna Entonces termina con [PROVISIONAL B-nn] dependen de una validación abierta del Anexo B: no son pruebas definitivas de aceptación hasta validarla. Que una regla figure en un escenario demuestra su referencia, pero no que todas sus condiciones estén verificadas; las condiciones sin definición quedan en el Anexo B.

### Dominio PRO

#### CU-AU-PRO-01

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-01-01 | RN-AU-PRO-01 | No existe el programa 2027 de SEFIS | Llega el primer día de 2027 | Se crea un solo programa con estado Creado |
| CA-AU-PRO-01-02 | RN-AU-PRO-01 | El programa 2027 de SEFIS ya existe | Se ejecuta la generación otra vez | Se conserva el existente y no se crea otro |
| CA-AU-PRO-01-03 | RN-AU-PRO-03 | Programa 2027 recién creado | Se registra una auditoría en él | La auditoría tiene año 2027 |
| CA-AU-PRO-01-04 | RN-AU-PRO-11 | Programa sin auditorías | Se consulta | Su estado es Creado |
| CA-AU-PRO-01-05 | RN-AU-PRO-01 | Están activas las especialidades SSOMA, Calidad y SEFIS | Transcurre el 01/01/2027 en la zona horaria de Lima | Cada especialidad tiene un único programa 2027, generado ese día |
| CA-AU-PRO-01-06 | RN-AU-PRO-01 | La generación de una especialidad falló | Se reintenta | Se crea su programa y no se duplican los ya creados [PROVISIONAL B-06] |
| CA-AU-PRO-01-07 | RN-AU-PRO-01 | El proceso se lanza dos veces a la vez | Se procesa | Existe un solo programa por especialidad y año |

#### CU-AU-PRO-02

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-02-01 | RN-AU-PRO-08 | Coordinador de BASC | Abre Programas de auditorías | Ve los programas de sus especialidades del año actual y anterior |
| CA-AU-PRO-02-02 | RN-AU-PRO-11 | Programa con una auditoría observada y otra aprobada | Se consulta el listado | El estado del programa es Observado [PROVISIONAL B-07] |
| CA-AU-PRO-02-03 | RN-AU-EVA-12 | Programa con dos rondas finalizadas | Se consulta el listado | Muestra evaluador y fecha de la última ronda |
| CA-AU-PRO-02-04 | RN-AU-EVA-13 | Dos auditorías con 1 y 2 correcciones | Se consulta el programa | N.º correcciones muestra 3 [PROVISIONAL B-17] |
| CA-AU-PRO-02-05 | RN-AU-PRO-10 | Programa 2026, fecha 01/03/2027 | Se abre el programa | No se puede crear una auditoría nueva y las registradas se siguen operando [PROVISIONAL B-09] |
| CA-AU-PRO-02-06 | — | Fecha hasta anterior a fecha desde | Se filtra | Muestra Rango inválido |
| CA-AU-PRO-02-07 | RN-AU-PRO-10 | Programa 2025 histórico con una auditoría Por Ejecutar | El usuario autorizado la opera según su estado | La operación procede; no se pueden crear auditorías [PROVISIONAL B-61] |
| CA-AU-PRO-02-08 | RN-AU-PRO-08 | Coordinador solo de ISO 14001 en el programa SSOMA con una auditoría ISO 14001 y otra ISO 45001 | Abre el programa | Ve y opera solo la de ISO 14001 |
| CA-AU-PRO-02-09 | RN-AU-PRO-11 | La auditoría ISO 45001 está observada y la de ISO 14001 aprobada | El mismo Coordinador abre el programa | El estado del programa es Observado y el total visible cuenta solo ISO 14001 [PROVISIONAL B-07] |

#### CU-AU-PRO-03

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-03-01 | RN-AU-PRO-04 | Última auditoría BASC 2026 con correlativo 0001 | Se confirma un registro nuevo | Recibe el correlativo 0002 |
| CA-AU-PRO-03-02 | RN-AU-PRO-04 | La auditoría 0002 fue eliminada | Se registra otra | No reutiliza 0002 |
| CA-AU-PRO-03-03 | RN-AU-PRO-05 | Norma BASC, Unidad Operativa ficticia TCNO, interna, 2026, número 1 | Se confirma | El código es BASC-TCNO-I-0001-26 |
| CA-AU-PRO-03-04 | RN-AU-PRO-02 | Programa de SEFIS | Se elige una norma de otra especialidad | No se registra y se indica la incompatibilidad |
| CA-AU-PRO-03-05 | RN-AU-PRO-06 | Fecha actual 10/03/2026 | La fecha de inicio es 09/03/2026 | No se guarda |
| CA-AU-PRO-03-06 | RN-AU-PRO-06 | Fecha de inicio 20/03/2026 | La fecha de fin es 19/03/2026 | No se guarda; inicio y fin iguales sí se admiten |
| CA-AU-PRO-03-07 | RN-AU-PRO-07 | Hay una auditoría de otra norma en el rango | Se pulsa Cancelar en el aviso | Se limpia el rango de fechas [PROVISIONAL B-60] |
| CA-AU-PRO-03-08 | RN-AU-PRO-07 | Hay una auditoría de otra norma en el rango | Se pulsa Continuar | El registro sigue su curso [PROVISIONAL B-60] |
| CA-AU-PRO-03-09 | RN-AU-PRO-08 | Usuario sin perfil Coordinador ni Propietario de la norma | Intenta registrar | Se rechaza la operación |
| CA-AU-PRO-03-10 | RN-AU-PRO-10 | Programa 2026, 28/02/2027 a las 23:59 de Lima | Se registra con fechas del 01/03/2027 al 03/03/2027 | Se admite, el programa y el año siguen en 2026; a las 00:00 del 01/03/2027 ya no se crean auditorías [PROVISIONAL B-09, B-62] |
| CA-AU-PRO-03-11 | RN-AU-PRO-03 | Programa 2026, fechas en 2027 | Se confirma la auditoría | El año registrado y el del código son 2026 [PROVISIONAL B-62] |
| CA-AU-PRO-03-12 | RN-AU-PRO-04 | Se pulsa Confirmar dos veces | Se procesa | Existe una sola auditoría |
| CA-AU-PRO-03-13 | RN-AU-PRO-02 | Unidad de Negocio ficticia A | Se elige una Unidad Operativa de la Unidad de Negocio B | No se registra |
| CA-AU-PRO-03-14 | RN-AU-PRO-08 | Coordinador solo de ISO 14001 | Intenta registrar una auditoría ISO 45001 | Se rechaza |
| CA-AU-PRO-03-15 | RN-AU-PRO-02 | Formulario de registro | Se selecciona la Unidad Operativa | Se admite exactamente una |
| CA-AU-PRO-03-16 | RN-AU-PRO-02 | La Unidad Operativa es una embarcación del maestro | Se registra | La embarcación se identifica como Unidad Operativa, sin campo aparte |
| CA-AU-PRO-03-17 | RN-AU-PRO-04 | Última BASC 2026 con correlativo 0005 | Se registra la primera BASC 2027 y la primera ISO 14001 de 2026 | Cada combinación de norma y año empieza en 0001 |
| CA-AU-PRO-03-18 | RN-AU-PRO-07 | Auditoría de otra norma en la misma Unidad Operativa y fechas | Se crea | Muestra la advertencia [PROVISIONAL B-60] |
| CA-AU-PRO-03-19 | RN-AU-PRO-07 | Auditoría de otra norma en otra Unidad Operativa y fechas | Se crea | Muestra la advertencia [PROVISIONAL B-60] |
| CA-AU-PRO-03-20 | RN-AU-PRO-07 | Solo hay una auditoría de la misma norma en las fechas | Se crea | No muestra la advertencia [PROVISIONAL B-60] |
| CA-AU-PRO-03-21 | RN-AU-PRO-07 | La auditoría coincidente está eliminada lógicamente | Se crea | No muestra la advertencia [PROVISIONAL B-60] |

#### CU-AU-PRO-04

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-04-01 | RN-AU-PRO-09 | Dos auditorías registradas sin presentar | El registro no se ha finalizado | No están disponibles para evaluación |
| CA-AU-PRO-04-02 | RN-AU-PRO-09 | Dos auditorías pendientes, una fuera del filtro | Se confirma Finalizar | Se presentan las dos y se notifica al Propietario |
| CA-AU-PRO-04-03 | RN-AU-PRO-08 | Usuario sin permiso sobre una de las normas | Finaliza | Solo se presentan las de su ámbito |
| CA-AU-PRO-04-04 | RN-AU-PRO-09 | Falla el envío de la notificación | Se finaliza | La presentación se mantiene y la notificación se reintenta sin duplicar |
| CA-AU-PRO-04-05 | RN-AU-PRO-11 | Todas aprobadas y registro sin finalizar | Se consulta el programa | No se muestra Aprobado |
| CA-AU-PRO-04-06 | RN-AU-PRO-09 | La presentación ya se confirmó | Se confirma de nuevo | No se presenta ni se notifica otra vez |
| CA-AU-PRO-04-07 | RN-AU-PRO-09 | No hay auditorías pendientes | Se abre el programa | Finalizar presentación está deshabilitado |
| CA-AU-PRO-04-08 | RN-AU-PRO-09 | Se presentó el programa y luego se registra una auditoría | Se finaliza de nuevo | Se presenta solo la nueva |
| CA-AU-PRO-04-09 | RN-AU-PRO-09 | Programa SSOMA con ISO 14001 e ISO 45001 pendientes | Un Coordinador de ISO 14001 finaliza | Se presenta solo ISO 14001 y se notifica a su Propietario; ISO 45001 sigue pendiente |

#### CU-AU-PRO-05

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-05-01 | RN-AU-PRO-12 | Auditoría observada | Se guarda la corrección de un dato | Queda en evaluación Corregido y disponible para una ronda nueva |
| CA-AU-PRO-05-02 | RN-AU-PRO-12 | Auditoría observada | Se abre el formulario | Muestra la observación y los datos editables, sin los que asigna el sistema |
| CA-AU-PRO-05-03 | RN-AU-PRO-12 | Auditoría observada | Se guarda sin cambios | Exige modificar al menos un dato |
| CA-AU-PRO-05-04 | RN-AU-PRO-11 | La única auditoría observada se corrige | Se guarda | El programa pasa a Corregido [PROVISIONAL B-07] |
| CA-AU-PRO-05-05 | RN-AU-PRO-08 | Usuario sin perfil autorizado | Intenta corregir | Se rechaza |
| CA-AU-PRO-05-06 | RN-AU-PRO-12 | Auditoría observada | Se corrige con una fecha de fin anterior a la de inicio | No se guarda |
| CA-AU-PRO-05-07 | RN-AU-EVA-13 | Auditoría con 1 corrección | Se guarda otra corrección | El contador pasa a 2 [PROVISIONAL B-17] |
| CA-AU-PRO-05-08 | RN-AU-PRO-16 | Auditoría Reprogramada y observada | Se guarda la corrección | Conserva Reprogramada, plan y avisos hasta que EVA apruebe |

#### CU-AU-PRO-06

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-06-01 | RN-AU-PRO-14 | Informe finalizado | Se intenta modificar | Se bloquea la edición |
| CA-AU-PRO-06-02 | RN-AU-PRO-14 | Informe finalizado y enviado | Se intenta modificar | El envío no cambia el bloqueo |
| CA-AU-PRO-06-03 | RN-AU-PRO-15 | Auditoría aprobada | Se corrige solo la descripción | No exige motivo ni nueva evaluación y conserva usuario y fecha |
| CA-AU-PRO-06-04 | RN-AU-PRO-15 | Auditoría aprobada | Se cambian las fechas sin motivo | No se guarda y muestra el literal del motivo |
| CA-AU-PRO-06-05 | RN-AU-PRO-15 | Auditoría aprobada | Se reasigna el equipo sin motivo (CU-AU-PLA-01) | Se guarda; no cambian estados ni se genera evaluación |
| CA-AU-PRO-06-06 | RN-AU-PRO-16 | Auditoría aprobada con plan | Se cambian las fechas con motivo | Queda Corregido y Reprogramada; plan y avisos sin cambios |
| CA-AU-PRO-06-07 | RN-AU-PRO-16 | Auditoría Reprogramada | EVA aprueba el cambio | Se actualizan plan y avisos [PROVISIONAL B-08] |
| CA-AU-PRO-06-08 | RN-AU-PRO-17 | Fechas 10/04 a 12/04 | Se cambian a 17/04 a 19/04 | Se conservan ambos rangos, motivo y usuario |
| CA-AU-PRO-06-09 | RN-AU-PRO-18 | Auditoría ISO 14001 del programa SSOMA | Se cambia a ISO 45001 | Nuevo correlativo y código; el anterior no se reutiliza [PROVISIONAL B-10] |
| CA-AU-PRO-06-10 | RN-AU-PRO-18 | Auditoría BASC | Se intenta una norma de otra especialidad | Se rechaza |
| CA-AU-PRO-06-11 | RN-AU-PRO-08 | Otro usuario guardó antes | Se intenta guardar | Se muestra el mensaje de modificación simultánea |
| CA-AU-PRO-06-12 | RN-AU-PRO-15 | Auditoría aprobada | Se cambia la Unidad Operativa sin motivo | No se guarda |
| CA-AU-PRO-06-13 | RN-AU-PRO-15 | Auditoría sin aprobar | Se cambia la Unidad Operativa con motivo | Se guarda sin pasar a Reprogramada |
| CA-AU-PRO-06-14 | RN-AU-PRO-16 | Auditoría aprobada | Se cambia la Unidad Operativa o la Unidad de Negocio con motivo | Queda Corregido y Reprogramada [PROVISIONAL B-08] |
| CA-AU-PRO-06-15 | RN-AU-PRO-16 | Auditoría aprobada con plan y cambio de Unidad Operativa pendiente | EVA aún no decide | El plan se conserva |
| CA-AU-PRO-06-16 | RN-AU-PRO-02 | Unidad de Negocio ficticia A | Se cambia a una Unidad Operativa de la Unidad de Negocio B | Se rechaza |
| CA-AU-PRO-06-17 | RN-AU-PRO-16 | Cambio de Unidad Operativa aprobado por EVA | Se aplica | Se revisan objetivo, alcance, certificación y programación; el código no se altera sin definición [PROVISIONAL B-08] |
| CA-AU-PRO-06-18 | RN-AU-PRO-18 | Auditoría aprobada | Se busca cambiar Interna a Externa | La acción no está disponible [PROVISIONAL B-59] |

#### CU-AU-PRO-07

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-07-01 | RN-AU-PRO-22 | Auditoría Por Ejecutar | El Coordinador de la norma suspende | Queda Suspendida sin avisos [PROVISIONAL B-11] |
| CA-AU-PRO-07-02 | RN-AU-PRO-22 | Auditoría Creada | Se intenta suspender | Se rechaza [PROVISIONAL B-11] |
| CA-AU-PRO-07-03 | RN-AU-PRO-22 | Auditoría Suspendida | Se intenta suspender otra vez | Se rechaza |
| CA-AU-PRO-07-04 | RN-AU-PRO-23 | Se suspendió en En Atención | Se reanuda | Vuelve a En Atención con fechas originales [PROVISIONAL B-11] |
| CA-AU-PRO-07-05 | RN-AU-PRO-23 | Vencieron tres avisos durante la pausa | Se reanuda | Se emite un solo aviso |
| CA-AU-PRO-07-06 | RN-AU-PRO-22 | Auditoría Suspendida | Se intenta asignar el equipo, guardar el plan, registrar asistencia o guardar el informe | Se rechaza cada operación |
| CA-AU-PRO-07-07 | RN-AU-PRO-23 | Se reanuda a En Atención | El usuario autorizado opera | Solo se habilitan las operaciones de ese estado [PROVISIONAL B-11] |
| CA-AU-PRO-07-08 | RN-AU-PRO-22 | Usuario sin ser Coordinador ni Propietario de la norma | Intenta suspender o reanudar | Se rechaza |

#### CU-AU-PRO-08

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-08-01 | RN-AU-PRO-20 | Informe finalizado y sin hallazgos | Se intenta eliminar | Operación bloqueada |
| CA-AU-PRO-08-02 | RN-AU-PRO-20 | Informe reabierto | Se intenta eliminar | Operación bloqueada |
| CA-AU-PRO-08-03 | RN-AU-PRO-20 | Externa con un hallazgo | Se intenta eliminar | Operación bloqueada |
| CA-AU-PRO-08-04 | RN-AU-PRO-21 | Externa sin hallazgos | Se confirma | Baja lógica, sin avisos y con referencias conservadas |
| CA-AU-PRO-08-05 | RN-AU-PRO-11 | Se elimina la única auditoría observada | Se recalcula | El estado del programa refleja las restantes [PROVISIONAL B-07] |
| CA-AU-PRO-08-06 | RN-AU-PRO-21 | Interna Asignada con equipo | Se confirma la eliminación | Baja lógica; el equipo se conserva como referencia y no se envían avisos |
| CA-AU-PRO-08-07 | RN-AU-PRO-21 | Interna Por Ejecutar con plan finalizado e informe sin finalizar | Se confirma | Baja lógica; plan e historial se conservan y no admiten operaciones |
| CA-AU-PRO-08-08 | RN-AU-PRO-21 | Auditoría con evaluación pendiente eliminada | Se revisa la bandeja de evaluación | Ya no se ofrece para evaluar |
| CA-AU-PRO-08-09 | RN-AU-PRO-20 | Se abrió la confirmación y otro usuario finalizó el informe | Se pulsa Eliminar | No se elimina y muestra el bloqueo |

#### CU-AU-PRO-09

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-09-01 | RN-AU-PRO-24 | Auditoría Finalizada | El Auditor Líder reabre con motivo | Vuelve a Ejecutada [PROVISIONAL B-12] |
| CA-AU-PRO-09-02 | RN-AU-PRO-24 | Auditoría Finalizada | El Coordinador intenta reabrir | Se rechaza [PROVISIONAL B-12] |
| CA-AU-PRO-09-03 | RN-AU-PRO-24 | Auditoría Finalizada | Se reabre sin motivo | No se reabre [PROVISIONAL B-12] |
| CA-AU-PRO-09-04 | RN-AU-PLA-20 | Hay hallazgos, expedientes y evaluaciones | Se reabre | No se modifican ni duplican [PROVISIONAL B-12] |
| CA-AU-PRO-09-05 | RN-AU-PLA-20 | Informe emitido | Se reabre | El informe anterior se conserva [PROVISIONAL B-12] |
| CA-AU-PRO-09-06 | RN-AU-PRO-24 | Auditoría Finalizada | Se reabre con motivo | Queda Ejecutada con el informe habilitado y no se finaliza ni reenvía sola [PROVISIONAL B-12] |

#### CU-AU-PRO-10

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PRO-10-01 | RN-AU-PRO-19 | Auditoría interna aprobada | Se asigna al Auditor Líder | Pasa a Asignado |
| CA-AU-PRO-10-02 | RN-AU-PRO-19 | Auditoría Asignada | Se guarda el plan | Pasa a En Atención |
| CA-AU-PRO-10-03 | RN-AU-PRO-19 | Auditoría En Atención | Se finaliza el plan | Pasa a Por Ejecutar |
| CA-AU-PRO-10-04 | RN-AU-PRO-19 | Auditoría Por Ejecutar | El Auditor Líder guarda el informe por primera vez | Pasa a Ejecutada |
| CA-AU-PRO-10-05 | RN-AU-PRO-19 | Auditoría Ejecutada | Finaliza la auditoría | Pasa a Finalizada |
| CA-AU-PRO-10-06 | RN-AU-PRO-19 | Auditoría Por Ejecutar | Pasan las fechas de ejecución | No cambia de estado |
| CA-AU-PRO-10-07 | RN-AU-PRO-13 | Auditoría externa | EVA la aprueba | Pasa a No aplica, sin equipo, plan ni informe |
| CA-AU-PRO-10-08 | RN-AU-PRO-11 | Todas aprobadas y registro finalizado | EVA publica la última decisión | El programa pasa a Aprobado |
| CA-AU-PRO-10-09 | RN-AU-PRO-19 | Auditoría En Atención | Llega otra vez el primer guardado del plan | No cambia nada ni se registra incidencia |
| CA-AU-PRO-10-10 | RN-AU-PRO-19 | Auditoría Finalizada | Llega otra vez la finalización del informe | No duplica efectos |
| CA-AU-PRO-10-11 | RN-AU-PRO-19 | Auditoría Ejecutada | Se guarda de nuevo el informe | Sigue Ejecutada |
| CA-AU-PRO-10-12 | RN-AU-PRO-19 | Auditoría Por Ejecutar | Se reasigna el equipo | No cambia de estado |
| CA-AU-PRO-10-13 | RN-AU-PRO-19 | Auditoría Creada sin aprobar | Llega la finalización del informe | No cambia de estado, se registra la incidencia y queda para regularizar |

### Dominio EVA

#### CU-AU-EVA-01

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EVA-01-01 | RN-AU-EVA-01 | Propietario de ISO 14001 | Abre Evaluación de Auditorías Programadas | Ve los programas de SSOMA del año actual y anterior y no los de SEFIS |
| CA-AU-EVA-01-02 | RN-AU-EVA-02 | Programa con una auditoría presentada y otra sin presentar | Se abre el programa | Solo la presentada cuenta como pendiente de decisión |
| CA-AU-EVA-01-03 | RN-AU-EVA-12 | Programa con una ronda finalizada y otra con decisiones preliminares | Se consulta el listado | Muestra quién finalizó y la fecha de finalización |
| CA-AU-EVA-01-04 | RN-AU-EVA-12 | Programa sin rondas finalizadas | Se consulta el listado | Evaluador y fecha de evaluación aparecen vacíos |
| CA-AU-EVA-01-05 | RN-AU-EVA-13 | Auditorías vigentes con 1 y 2 correcciones y una eliminada con 1 | Se consulta el listado | N.º correcciones muestra 3 [PROVISIONAL B-17] |
| CA-AU-EVA-01-06 | RN-AU-PRO-11 | Programa con una auditoría corregida y ninguna observada | Se filtra por Estado Corregido | El programa aparece en el resultado [PROVISIONAL B-07] |
| CA-AU-EVA-01-07 | RN-AU-EVA-12 | Un Propietario registró decisiones preliminares y otro finalizó | Se consulta el listado | Evaluador es quien finalizó y la fecha es la de finalización [PROVISIONAL B-63] |
| CA-AU-EVA-01-08 | RN-AU-EVA-02 | Programa histórico con una auditoría presentada pendiente | El Propietario autorizado lo abre | Puede concluir su evaluación; la antigüedad no la bloquea [PROVISIONAL B-61] |
| CA-AU-EVA-01-09 | RN-AU-EVA-01 | Propietario solo de ISO 14001 y programa SSOMA evaluado en ISO 45001 | Consulta el programa | Ve los datos del programa y no las auditorías ISO 45001 [PROVISIONAL B-67] |

#### CU-AU-EVA-02

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EVA-02-01 | RN-AU-EVA-01 | Programa SSOMA con auditorías ISO 14001 e ISO 45001; el Propietario solo tiene ISO 14001 | Abre el programa | Solo puede decidir las de ISO 14001 |
| CA-AU-EVA-02-02 | RN-AU-EVA-01 | El mismo caso | Intenta decidir una ISO 45001 en el servidor | Se rechaza con "No tiene permiso para realizar esta operación." |
| CA-AU-EVA-02-03 | RN-AU-EVA-02 | Una auditoría corregida y otra con modificación solicitada | Se abre el programa | Ambas quedan pendientes de decisión |
| CA-AU-EVA-02-04 | RN-AU-EVA-03 | Tres pendientes visibles, una con observación preliminar | Marca Todos | Marca las otras dos y conserva la observación [PROVISIONAL B-65] |
| CA-AU-EVA-02-05 | RN-AU-EVA-03 | Pendientes que cumplen el filtro en dos páginas | Marca Todos en la primera | Marca las de ambas páginas y ninguna fuera del filtro ni ya concluida [PROVISIONAL B-65] |
| CA-AU-EVA-02-06 | RN-AU-EVA-04 | Modal Observar auditoría vacío | Pulsa Guardar | Muestra "Ingrese el motivo de observación." y no guarda |
| CA-AU-EVA-02-07 | RN-AU-EVA-04 | Observación de 700 palabras | Pulsa Guardar | La guarda [PROVISIONAL B-15] |
| CA-AU-EVA-02-08 | RN-AU-EVA-04 | Observación de 701 palabras | Pulsa Guardar | Muestra "La observación no puede superar 700 palabras." [PROVISIONAL B-15] |
| CA-AU-EVA-02-09 | RN-AU-EVA-05 | Decisión preliminar Aprobar | La quita y observa la auditoría | La decisión vigente es Observar y la evaluación de la auditoría no cambia |
| CA-AU-EVA-02-10 | RN-AU-EVA-05 | Decisiones preliminares sin finalizar | Sale y vuelve a entrar | Las decisiones se conservan y no surten efecto [PROVISIONAL B-63] |
| CA-AU-EVA-02-11 | RN-AU-EVA-05 | Todas las pendientes decididas | Confirma Finalizar | Cada auditoría queda Aprobado u Observado y se recalcula el programa |
| CA-AU-EVA-02-12 | RN-AU-EVA-06 | Dos pendientes de sus normas sin decisión | Pulsa Finalizar evaluación | Indica que quedan 2 auditorías con sus códigos y no finaliza |
| CA-AU-EVA-02-13 | RN-AU-EVA-06 | Todas sus pendientes decididas; quedan sin decidir de otra norma y una observada | Pulsa Finalizar evaluación | Permite finalizar |
| CA-AU-EVA-02-14 | RN-AU-EVA-07 | Auditoría aprobada sin cambios de flujo | Se abre el programa | Aprobar y Observar no están habilitados |
| CA-AU-EVA-02-15 | RN-AU-EVA-07 | Auditoría aprobada | Se reasigna su equipo auditor | No se abre una ronda nueva |
| CA-AU-EVA-02-16 | RN-AU-EVA-08 | Auditoría observada sin corregir | Se intenta decidir | No se permite |
| CA-AU-EVA-02-17 | RN-AU-EVA-09 | Auditoría con una ronda finalizada | Se intenta modificar o eliminar esa ronda | Se rechaza |
| CA-AU-EVA-02-18 | RN-AU-EVA-09 | Auditoría con una ronda sin finalizar | Se registra otra decisión | Se actualiza la misma ronda |
| CA-AU-EVA-02-19 | RN-AU-EVA-10 | Auditoría interna pendiente de su primera aprobación | Se finaliza Aprobar | Registra quién y cuándo y habilita la asignación del equipo |
| CA-AU-EVA-02-20 | RN-AU-EVA-10 | Auditoría externa | Se finaliza Aprobar | Pasa a No aplica |
| CA-AU-EVA-02-21 | RN-AU-PRO-16 | Reprogramada solo por fechas, con igual norma, Unidad Operativa y equipo | Se finaliza Aprobar | Retorna según RN-AU-PRO-16 y conserva el equipo [PROVISIONAL B-08] |
| CA-AU-EVA-02-22 | RN-AU-EVA-11 | Dos aprobadas y una observada de BASC | Se finaliza | El Coordinador de BASC recibe un solo aviso con las tres |
| CA-AU-EVA-02-23 | RN-AU-EVA-11 | El aviso falla | Se reintenta | La evaluación se mantiene y el aviso no se duplica [PROVISIONAL B-54] |
| CA-AU-EVA-02-24 | RN-AU-EVA-13 | Auditoría observada con 0 correcciones | Se guarda su corrección | Suma 1 corrección [PROVISIONAL B-17] |
| CA-AU-EVA-02-25 | RN-AU-EVA-14 | El usuario registró la auditoría y es Propietario de la norma | La evalúa | Se permite |
| CA-AU-EVA-02-26 | RN-AU-EVA-05 | Una auditoría cambió después de abrir la pantalla | Confirma Finalizar | No se finaliza ninguna; las decisiones válidas se conservan y la modificada vuelve a pendiente [PROVISIONAL B-63] |
| CA-AU-EVA-02-27 | RN-AU-EVA-05 | Confirmación abierta | Pulsa Finalizar dos veces | La evaluación se aplica y se avisa una sola vez |
| CA-AU-EVA-02-28 | RN-AU-PRO-11 | Última pendiente aprobada con el registro finalizado y las demás aprobadas | Se finaliza | El programa pasa a Aprobado |
| CA-AU-EVA-02-29 | RN-AU-PRO-16 | Reprogramada por cambio de Unidad Operativa | Se finaliza Aprobar | Se revisan plan, objetivo, alcance y certificación según el impacto [PROVISIONAL B-08] |
| CA-AU-EVA-02-30 | RN-AU-PRO-16 | Reprogramada por cambio de norma con equipo asignado | Se finaliza Aprobar | No se da por conservada la composición: se revisan habilitaciones y equipo [PROVISIONAL B-08, B-10] |
| CA-AU-EVA-02-31 | RN-AU-EVA-05 | Un Propietario registra una decisión, otro la modifica y finaliza | Se consulta la ronda | Se identifica quién registró, quién modificó y quién finalizó [PROVISIONAL B-63, B-66] |
| CA-AU-EVA-02-32 | RN-AU-EVA-05 | Dos Propietarios de la norma con la misma auditoría abierta; uno modificó la decisión | El otro guarda la suya | No sobrescribe y muestra el mensaje de concurrencia [PROVISIONAL B-63] |
| CA-AU-EVA-02-33 | RN-AU-EVA-09 | Un Propietario finalizó la evaluación | Otro intenta cambiar una decisión concluida | Se rechaza |
| CA-AU-EVA-02-34 | RN-AU-EVA-09 | Un Propietario finalizó la evaluación | Otro confirma Finalizar desde su pantalla anterior | No hay segunda finalización ni otro aviso |
| CA-AU-EVA-02-35 | RN-AU-EVA-06 | Una pendiente sin decisión queda fuera del filtro aplicado | Pulsa Finalizar evaluación | No finaliza e indica su código |
| CA-AU-EVA-02-36 | RN-AU-EVA-06 | Una pendiente sin decisión está en otra página | Pulsa Finalizar evaluación | No finaliza e indica su código |
| CA-AU-EVA-02-37 | RN-AU-EVA-06 | Todas sus presentadas decididas y queda una sin presentar de su norma | Pulsa Finalizar evaluación | Permite finalizar |
| CA-AU-EVA-02-38 | RN-AU-EVA-07 | Programa sin decisiones pendientes | El Propietario lo abre | Consulta las evaluaciones y no puede Aprobar, Observar ni Finalizar |
| CA-AU-EVA-02-39 | RN-AU-EVA-01 | Confirmación abierta y se le retira el permiso sobre la norma | Confirma Finalizar | Se rechaza y no se finaliza ninguna |
| CA-AU-EVA-02-40 | RN-AU-EVA-02 | Confirmación abierta y una auditoría decidida fue eliminada | Confirma Finalizar | No se finaliza ninguna y se conservan las decisiones válidas [PROVISIONAL B-63] |
| CA-AU-EVA-02-41 | RN-AU-EVA-11 | Propietario de ISO 14001 e ISO 45001 decide auditorías de ambas | Finaliza | El Coordinador de cada norma recibe un aviso solo con las de su norma |
| CA-AU-EVA-02-42 | RN-AU-EVA-11 | La finalización ya se registró | Se reintenta la misma finalización | No se duplican evaluaciones ni avisos |
| CA-AU-EVA-02-43 | RN-AU-EVA-05 | Auditoría pendiente | Marca Aprobar | Guarda la decisión preliminar sin pedir observación ni confirmar con «Si» o «No» [PROVISIONAL B-64] |
| CA-AU-EVA-02-44 | RN-AU-EVA-05 | Aprobación preliminar | Pulsa Quitar antes de finalizar | La auditoría vuelve a pendiente sin cambio de estado [PROVISIONAL B-64] |
| CA-AU-EVA-02-45 | RN-AU-EVA-05 | Dos aprobaciones y una observación preliminares | Pulsa Finalizar evaluación | Una sola confirmación indica 2 aprobaciones y 1 observación [PROVISIONAL B-64] |
| CA-AU-EVA-02-46 | RN-AU-EVA-05 | Confirmación de finalización abierta | La cierra sin confirmar | No cambian estados y las decisiones siguen preliminares |

### Dominio PLA

#### CU-AU-PLA-01 · Asignar y reasignar el equipo auditor

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PLA-01-01 | RN-AU-PLA-01 | Auditoría interna aprobada y Coordinador de su norma | Asigna un Auditor Líder | La auditoría pasa a Asignado y se avisa a cada integrante |
| CA-AU-PLA-01-02 | RN-AU-PLA-01 | Auditoría aprobada con ejecución dentro de varios meses | Pulsa Designar | Permite asignar sin límite de anticipación |
| CA-AU-PLA-01-03 | RN-AU-PLA-01 | Auditoría externa o sin aprobar | Se consulta | La asignación no está disponible |
| CA-AU-PLA-01-04 | RN-AU-PLA-01 | Auditor activo sin habilitación en la norma | Se abre la selección | No aparece como candidato |
| CA-AU-PLA-01-05 | RN-AU-PLA-02 | Selección sin Auditor Líder | Pulsa Asignar equipo | Muestra «Seleccione exactamente un Auditor Líder.» |
| CA-AU-PLA-01-06 | RN-AU-PLA-02 | Solo se marca un Auditor Líder | Confirma | Guarda el equipo sin Auditores ni Observadores |
| CA-AU-PLA-01-07 | RN-AU-PLA-03 | Persona marcada como Auditor | Se marca como Observador | Queda con una sola función |
| CA-AU-PLA-01-08 | RN-AU-PLA-04 | Plan Finalizado y auditoría Por Ejecutar | Se reemplaza al Auditor Líder sin motivo | Conserva estados, no genera evaluación y guarda la trazabilidad |
| CA-AU-PLA-01-09 | RN-AU-PLA-04 | Líder saliente con actividades ejecutadas y no ejecutadas | Se reemplaza | Las no ejecutadas pasan al entrante y las ejecutadas conservan a quien participó |
| CA-AU-PLA-01-10 | RN-AU-PLA-04 | Se retira un Auditor con actividades | Se guarda | El tratamiento de sus actividades queda por definir [PROVISIONAL B-24] |
| CA-AU-PLA-01-11 | RN-AU-PLA-04 | Informe finalizado o auditoría Suspendida | Se intenta reasignar | La operación no está disponible |
| CA-AU-PLA-01-12 | RN-AU-PLA-01 | Auditor habilitado en la norma como Auditor pero no como Auditor Líder | Se abre la selección de líder | No aparece como candidato a Auditor Líder |
| CA-AU-PLA-01-13 | RN-AU-PLA-01 | Auditor inactivo con habilitación | Se abre la selección | No aparece como candidato |
| CA-AU-PLA-01-14 | RN-AU-PLA-02 | Dos personas marcadas como Auditor Líder | Pulsa Asignar equipo | Muestra «Seleccione exactamente un Auditor Líder.» |
| CA-AU-PLA-01-15 | RN-AU-PLA-01 | Usuario que no es Coordinador ni Propietario de la norma | Intenta asignar el equipo | La operación no se permite |
| CA-AU-PLA-01-16 | RN-AU-PLA-04 | Informe abierto y sin finalizar | Se reasigna el equipo | Se permite, conserva estados y no genera evaluación |
| CA-AU-PLA-01-17 | RN-AU-PLA-04 | Se reasignó el equipo | Se consulta el historial | Se conserva quién participó y en qué función antes y después |
| CA-AU-PLA-01-18 | RN-AU-PLA-01 | Trabajador sin ficha de auditor | Se busca como Observador | Se puede seleccionar [PROVISIONAL B-53] |
| CA-AU-PLA-01-19 | RN-AU-PLA-04 | Auditor Líder reemplazado | El saliente intenta finalizar el plan y el entrante lo finaliza | Solo el entrante puede hacerlo |
| CA-AU-PLA-01-20 | RN-AU-PLA-04 | Plan enviado antes del reemplazo | Se reemplaza al Auditor Líder | El documento enviado y la autoría de lo realizado no cambian |

#### CU-AU-PLA-02 · Elaborar y finalizar el plan de auditoría

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PLA-02-01 | RN-AU-PLA-06 | Auditoría Asignada | El Auditor Líder guarda el plan preliminar | Plan En elaboración y auditoría En Atención |
| CA-AU-PLA-02-02 | RN-AU-PLA-06 | Un Auditor del equipo que no es Líder | Intenta guardar el plan | Se rechaza |
| CA-AU-PLA-02-03 | RN-AU-PLA-06 | Plan preliminar ya guardado | Vuelve a guardar | La auditoría sigue En Atención |
| CA-AU-PLA-02-04 | RN-AU-PLA-05 | Procesos de la norma cargados | Selecciona Todos y Cargar procesos | Carga las actividades ordenadas por norma y horario [PROVISIONAL B-21] |
| CA-AU-PLA-02-05 | RN-AU-PLA-05 | Equipo con Observador | Abre los auditores de una actividad | El Observador no aparece y el Líder figura por defecto |
| CA-AU-PLA-02-06 | RN-AU-PLA-05 | Actividad con fecha fuera del periodo | Guarda | Muestra «Revise fechas, horas y auditores de la programación.» |
| CA-AU-PLA-02-07 | RN-AU-PLA-07 | Objetivo y alcance completos, sin actividades | Finaliza el plan | Muestra «Complete objetivo, alcance y al menos un requisito.» [PROVISIONAL B-22] |
| CA-AU-PLA-02-08 | RN-AU-PLA-07 | Actividad sin auditor | Finaliza el plan | No finaliza y pide revisar la programación [PROVISIONAL B-22] |
| CA-AU-PLA-02-09 | RN-AU-PLA-07 | Actividad incompleta sin valores inválidos | Guarda preliminar | Guarda el plan |
| CA-AU-PLA-02-10 | RN-AU-PLA-07 | Hora de fin anterior a la de inicio | Guarda preliminar | No guarda y muestra el error |
| CA-AU-PLA-02-11 | RN-AU-PLA-07 | Plan completo | Finaliza y confirma | Plan Finalizado, auditoría Por Ejecutar y vista previa |
| CA-AU-PLA-02-12 | RN-AU-PLA-09 | Primera actividad el día de inicio a las 09:00 | Se proponen las reuniones | Apertura de 08:45 a 09:00 |
| CA-AU-PLA-02-13 | RN-AU-PLA-09 | Mayor hora de fin 17:00 | Se proponen las reuniones | Cierre de 17:00 a 17:15 el día de fin |
| CA-AU-PLA-02-14 | RN-AU-PLA-16 | Plan En elaboración | Se adjunta un archivo de 11 MB | No se adjunta [PROVISIONAL B-25] |
| CA-AU-PLA-02-15 | RN-AU-PLA-19 | Cambio aprobado que invalida un plan Finalizado | Se aplica el cambio | El plan vuelve a En elaboración [PROVISIONAL B-08] |
| CA-AU-PLA-02-16 | RN-AU-PLA-22 | Plan En elaboración y Coordinador de la norma | Cambia las fechas con motivo | La auditoría queda Corregido y Reprogramada y el plan conserva su programación |
| CA-AU-PLA-02-17 | RN-AU-PLA-22 | Plan En elaboración y Auditor Líder | Busca cambiar el periodo | La acción no está disponible y solo ajusta actividades |
| CA-AU-PLA-02-18 | RN-AU-PLA-22 | Coordinador de la norma | Cambia las fechas sin motivo | Muestra «Error! Debe Ingresar el motivo del cambio» y no guarda |
| CA-AU-PLA-02-19 | RN-AU-PLA-22 | Plan Finalizado | Se abre el plan | «Cambiar fecha de Ejecución» no se muestra; el cambio sigue en PRO |
| CA-AU-PLA-02-20 | RN-AU-PLA-22 | Auditoría Reprogramada pendiente de EVA | El Líder intenta finalizar el plan | No finaliza y el estado sigue Reprogramada [PROVISIONAL B-68] |
| CA-AU-PLA-02-21 | RN-AU-PLA-22 | Actividades dentro del periodo | El Líder cambia la hora de una | Se guarda sin motivo ni nueva evaluación |
| CA-AU-PLA-02-22 | RN-AU-PLA-07 | Auditoría BASC | Se abre el plan | Objetivo y alcance vienen precargados y son de solo lectura |
| CA-AU-PLA-02-23 | RN-AU-PLA-07 | Auditoría ISO 9001, ISO 14001 o ISO 45001 | Se abre el plan | Objetivo y alcance son obligatorios; su contenido, precarga y edición quedan por definir [PROVISIONAL B-23] |
| CA-AU-PLA-02-24 | RN-AU-PLA-22 | Auditoría Asignada sin ningún guardado del plan | El Coordinador abre el plan | «Cambiar fecha de Ejecución» está disponible |
| CA-AU-PLA-02-25 | RN-AU-PLA-06 | Auditoría Reprogramada sin plan guardado | El Líder guarda preliminar | La auditoría sigue Reprogramada y no pasa a En Atención [PROVISIONAL B-68] |
| CA-AU-PLA-02-26 | RN-AU-PLA-22 | Cambio de fechas pendiente de EVA | El Líder programa una actividad en las fechas solicitadas | No se acepta como definitiva [PROVISIONAL B-68] |
| CA-AU-PLA-02-27 | RN-AU-PLA-05 | Auditoría ISO 14001 | Carga procesos | Solo ofrece los procesos de ISO 14001 [PROVISIONAL B-21] |
| CA-AU-PLA-02-28 | RN-AU-PLA-05 | Proceso ya cargado | Vuelve a cargarlo | No se duplica la actividad |
| CA-AU-PLA-02-29 | RN-AU-PLA-05 | Procesos de la norma disponibles | Selecciona uno solo y carga | Se carga únicamente ese proceso [PROVISIONAL B-21] |
| CA-AU-PLA-02-30 | RN-AU-PLA-09 | Actividades en el día de inicio y en el día de fin, y otras intermedias | Se proponen las reuniones | La apertura usa la primera actividad del día de inicio y el cierre la última del día de fin |
| CA-AU-PLA-02-31 | RN-AU-PLA-09 | Día de inicio sin actividades | Se proponen las reuniones | La programación de la apertura queda por definir [PROVISIONAL B-70] |
| CA-AU-PLA-02-32 | RN-AU-PLA-06 | Auditoría Suspendida | El Líder abre el plan | Solo permite consultar |

#### CU-AU-PLA-03 · Enviar el plan de auditoría

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PLA-03-01 | RN-AU-PLA-08 | Plan Finalizado | El Líder agrega destinatarios y envía | Se envía el documento del sistema sin cambiar estados |
| CA-AU-PLA-03-02 | RN-AU-PLA-08 | Plan En elaboración | Se busca Enviar Plan | No está disponible |
| CA-AU-PLA-03-03 | RN-AU-PLA-08 | Plan ya enviado | Se envía otra vez | Se permite |
| CA-AU-PLA-03-04 | RN-AU-PLA-08 | Pantalla de envío | Se abre | No ofrece adjuntar archivos del usuario |
| CA-AU-PLA-03-05 | RN-AU-PLA-08 | Sin destinatarios | Pulsa Enviar | Muestra «Agregue al menos un destinatario.» |
| CA-AU-PLA-03-06 | RN-AU-PLA-17 | Primer envío el 10/03/2027 y reenvío del mismo documento el 20/03/2027 | Se descarga el documento | Fecha de elaboración 10/03/2027 [PROVISIONAL B-26] |
| CA-AU-PLA-03-07 | RN-AU-PLA-18 | Plan enviado, modificado y finalizado de nuevo | Se envía la nueva versión | Se conservan ambos documentos; la fecha de la nueva queda por definir [PROVISIONAL B-26] |
| CA-AU-PLA-03-08 | RN-AU-PLA-08 | Auditoría Reprogramada o Suspendida | Se busca enviar o reenviar el plan | No está disponible [PROVISIONAL B-68] |
| CA-AU-PLA-03-09 | RN-AU-PLA-08 | Envío que falló | Se reintenta | No crea otro documento ni duplica avisos |
| CA-AU-PLA-03-10 | RN-AU-PLA-08 | Plan Finalizado ya enviado | El Líder lo abre | Puede consultarlo y no editarlo |
| CA-AU-PLA-03-11 | RN-AU-PLA-08 | Plan con archivo complementario del usuario | Se envía | El archivo no se envía [PROVISIONAL B-25] |

#### CU-AU-PLA-04 · Registrar y descargar la asistencia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PLA-04-01 | RN-AU-PLA-09 | Reunión de apertura programada | El Líder registra trabajadores y un externo | Quedan vinculados a la apertura |
| CA-AU-PLA-04-02 | RN-AU-PLA-09 | Lista vacía | Guarda | No guarda |
| CA-AU-PLA-04-03 | RN-AU-PLA-09 | Persona ya registrada en la apertura | Se agrega de nuevo | No se repite |
| CA-AU-PLA-04-04 | RN-AU-PLA-09 | Persona registrada en la apertura | Se agrega al cierre | Se permite |
| CA-AU-PLA-04-05 | RN-AU-PLA-09 | Reunión programada sin asistencia | Se consulta | No acredita asistencia |
| CA-AU-PLA-04-06 | RN-AU-PLA-21 | Auditor Líder | Abre el listado | Solo ve sus auditorías |
| CA-AU-PLA-04-07 | RN-AU-PLA-21 | Coordinador de la norma | Abre la asistencia | Consulta y descarga sin modificar |
| CA-AU-PLA-04-08 | RN-AU-PLA-21 | Informe finalizado | El Líder intenta corregir | Queda en solo lectura [PROVISIONAL B-27] |
| CA-AU-PLA-04-09 | RN-AU-PLA-21 | Propietario de la norma | Abre la asistencia de una auditoría de su norma | Consulta y descarga sin modificar |
| CA-AU-PLA-04-10 | RN-AU-PLA-21 | Usuario que no es Propietario, Coordinador ni Auditor Líder asignado | Intenta consultar o descargar | No tiene acceso |
| CA-AU-PLA-04-11 | RN-AU-PLA-21 | Auditoría Suspendida con asistencia registrada | El Líder la abre | Consulta y descarga sin modificar [PROVISIONAL B-27] |

#### CU-AU-PLA-05 · Elaborar y finalizar el informe

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PLA-05-01 | RN-AU-PLA-10 | Plan Finalizado sin enviar | El Líder abre el informe | Puede elaborarlo [PROVISIONAL B-20] |
| CA-AU-PLA-05-02 | RN-AU-PLA-10 | Informe en elaboración | Ajusta la hora de una actividad dentro del periodo | El plan sigue Finalizado, no se reenvía y el documento enviado no cambia [PROVISIONAL B-19] |
| CA-AU-PLA-05-03 | RN-AU-PLA-10 | Informe en elaboración | Busca cargar nuevos procesos | No está disponible |
| CA-AU-PLA-05-04 | RN-AU-PLA-11 | Informe nuevo | Se muestran los resultados | Todos nacen como Conformidad |
| CA-AU-PLA-05-05 | RN-AU-PLA-11 | Resultado No conformidad menor sin descripción | Finaliza | Indica que complete la descripción |
| CA-AU-PLA-05-06 | RN-AU-PLA-11 | Fila agregada sin tipo | Guarda | No guarda hasta elegir tipo o eliminarla |
| CA-AU-PLA-05-07 | RN-AU-PLA-12 | Resultados completos | Guarda preliminar por primera vez | La auditoría pasa a Ejecutada |
| CA-AU-PLA-05-08 | RN-AU-PLA-12 | Resultados completos | Finaliza y confirma | Informe Finalizado y auditoría Finalizada |
| CA-AU-PLA-05-09 | RN-AU-PLA-13 | Informe con dos conformidades y una observación | Finaliza | Se genera un solo hallazgo inicial |
| CA-AU-PLA-05-10 | RN-AU-PLA-13 | Informe reabierto con hallazgo generado | Finaliza de nuevo | No se duplica el hallazgo [PROVISIONAL B-12] |
| CA-AU-PLA-05-11 | RN-AU-PLA-13 | HAL falla al incorporar | Finaliza | La finalización se mantiene, la incorporación queda pendiente y no se informa ninguna cantidad de hallazgos vinculados |
| CA-AU-PLA-05-12 | RN-AU-PLA-16 | Informe En elaboración | Adjunta un archivo de 11 MB | No se adjunta |
| CA-AU-PLA-05-13 | RN-AU-PLA-20 | Informe reabierto con expedientes ACR y evaluaciones | Se corrige y finaliza | No se modifican y se conserva el informe anterior [PROVISIONAL B-12] |
| CA-AU-PLA-05-14 | RN-AU-PLA-12 | Informe finalizado | Intenta modificarlo sin reapertura | Se rechaza |
| CA-AU-PLA-05-15 | RN-AU-PLA-12 | Informe ya guardado y auditoría Ejecutada | Guarda preliminar otra vez | La auditoría sigue Ejecutada |
| CA-AU-PLA-05-16 | RN-AU-PLA-22 | Auditoría Reprogramada | Se intenta elaborar o finalizar el informe | No está disponible [PROVISIONAL B-68] |
| CA-AU-PLA-05-17 | RN-AU-PLA-12 | Auditoría Suspendida | Se abre el informe | Solo permite consultar |
| CA-AU-PLA-05-18 | RN-AU-PLA-11 | Norma con sus tipos de resultado configurados | Se abre el selector de tipo | Ofrece los tipos configurados para esa norma [PROVISIONAL B-32] |
| CA-AU-PLA-05-19 | RN-AU-PLA-13 | Incorporación pendiente por un fallo | Se completa o regulariza | Hay un solo hallazgo por resultado y recién entonces se informan los vinculados |
| CA-AU-PLA-05-20 | RN-AU-PLA-13 | Informe reabierto con un resultado modificado | Finaliza de nuevo | No se duplica; conservar o reemplazar el hallazgo queda por definir [PROVISIONAL B-12] |
| CA-AU-PLA-05-21 | RN-AU-PLA-10 | Informe en elaboración | Ajusta una actividad fuera del periodo autorizado | Se rechaza [PROVISIONAL B-19] |

#### CU-AU-PLA-06 · Enviar o reenviar el informe

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-PLA-06-01 | RN-AU-PLA-14 | Informe En elaboración | Se busca Enviar | No está disponible |
| CA-AU-PLA-06-02 | RN-AU-PLA-14 | Primer envío sin evaluación | Pulsa Enviar | Muestra «Seleccione al menos una evaluación para el primer envío.» |
| CA-AU-PLA-06-03 | RN-AU-PLA-14 | Informe ya enviado | Reenvía solo el informe | Se envía sin exigir evaluación |
| CA-AU-PLA-06-04 | RN-AU-PLA-15 | Equipo con Observador | Se elige la participación a evaluar | El Observador no aparece [PROVISIONAL B-69] |
| CA-AU-PLA-06-05 | RN-AU-PLA-15 | Solicitud existente del mismo evaluador y participación | Reenvía con evaluación | Avisa de nuevo sin crear otro registro |
| CA-AU-PLA-06-06 | RN-AU-PLA-15 | Participación con solicitud Pendiente de otro evaluador | Elige un evaluador distinto | Adicionar o sustituir queda por definir [PROVISIONAL B-52] |
| CA-AU-PLA-06-07 | RN-AU-PLA-17 | Auditoría de 2026 cuyo informe se descarga en 2027 | Se descarga | Muestra el año y el código originales |
| CA-AU-PLA-06-08 | RN-AU-PLA-18 | Informe reabierto, finalizado y enviado | Se consulta el historial | Se conservan los documentos anterior y nuevo |
| CA-AU-PLA-06-09 | RN-AU-PLA-14 | Primer envío con un evaluador y una participación válida | Pulsa Enviar | Envía el informe y comunica la solicitud a ADT |
| CA-AU-PLA-06-10 | RN-AU-PLA-14 | Primer envío con destinatarios y sin evaluadores | Pulsa Enviar | No envía y pide al menos una evaluación |
| CA-AU-PLA-06-11 | RN-AU-PLA-15 | Evaluador marcado sin participación | Pulsa Enviar | Marca el campo y no envía |
| CA-AU-PLA-06-12 | RN-AU-PLA-15 | Un evaluador con dos participaciones | Pulsa Enviar | Comunica una solicitud por participación [PROVISIONAL B-69] |
| CA-AU-PLA-06-13 | RN-AU-PLA-15 | Destinatario que solo recibe el informe | Pulsa Enviar | Recibe el informe y no se le solicita evaluación |
| CA-AU-PLA-06-14 | RN-AU-PLA-15 | Observador del equipo | Se ofrecen las participaciones | No figura ninguna participación de Observador |
| CA-AU-PLA-06-15 | RN-AU-PLA-15 | Auditor reasignado que participó efectivamente | Se ofrecen las participaciones | Figura su participación [PROVISIONAL B-24] |
| CA-AU-PLA-06-16 | RN-AU-PLA-15 | Evaluador que es la persona evaluada | Intenta asociarse su propia participación | No se permite [PROVISIONAL B-51] |
| CA-AU-PLA-06-17 | RN-AU-PLA-15 | La misma operación de envío se repite | Se procesa otra vez | No se generan solicitudes duplicadas |
| CA-AU-PLA-06-18 | RN-AU-PLA-15 | Evaluación ya Finalizada | Se reenvía el informe al mismo evaluador | No se reactiva ni genera recordatorios |
| CA-AU-PLA-06-19 | RN-AU-PLA-14 | Envío con solicitud de evaluación | Se registra la solicitud | El aviso al evaluador lo envía ADT una sola vez |
| CA-AU-PLA-06-20 | RN-AU-PLA-15 | Participación con evaluación Finalizada | Se elige otro evaluador | La finalizada no se reemplaza ni reactiva; admitir otra queda por definir [PROVISIONAL B-52] |

### Dominio HAL

Los escenarios sin marca verifican requisitos confirmados. La marca «PROVISIONAL» señala un comportamiento adoptado o propuesto pendiente de validación en el Anexo B. Las limitaciones del modelo de datos en revisión (B-28, B-30, B-42 y B-56) se registran en el Anexo B y no cambian el comportamiento que aquí se verifica.

#### CU-AU-HAL-01 · Consultar hallazgos

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-01-01 | RN-AU-HAL-12 | Coordinador de ISO 9001 | Abre Hallazgos | Ve solo los de ISO 9001 [PROVISIONAL B-41] |
| CA-AU-HAL-01-02 | RN-AU-HAL-12 | Responsable Local de una Unidad Operativa | Abre Hallazgos | Ve los de su Unidad Operativa en sus normas [PROVISIONAL B-41] |
| CA-AU-HAL-01-03 | RN-AU-HAL-12 | Usuario Básico con un hallazgo asignado | Abre Hallazgos | Ve solo el asignado [PROVISIONAL B-41] |
| CA-AU-HAL-01-04 | RN-AU-HAL-12 | Hallazgo de una norma no autorizada | Intenta abrirlo por su enlace | El servidor lo rechaza con «No tiene permiso para realizar esta operación.» |
| CA-AU-HAL-01-05 | RN-AU-HAL-17 | Derivación pendiente de regularización | El Coordinador abre el detalle | Muestra «Derivación pendiente de regularización» y el motivo [PROVISIONAL B-56] |
| CA-AU-HAL-01-06 | RN-AU-HAL-08 | Hallazgo registrado después de detectarse | Se consulta | Muestra la fecha de detección y la de registro por separado |
| CA-AU-HAL-01-07 | RN-AU-HAL-12 | Usuario con acceso y sin hallazgos en su alcance | Abre Hallazgos | Se abre el listado vacío con «No se encontraron registros.» |
| CA-AU-HAL-01-08 | RN-AU-HAL-12 | Usuario sin perfil de la norma con un hallazgo asignado en ella | Abre ese hallazgo | Lo consulta por su asignación [PROVISIONAL B-41] |
| CA-AU-HAL-01-09 | RN-AU-HAL-16 | Hallazgo con expediente ACR | Se abre el detalle | Muestra estado, responsable del ACR, causas, plan de acción, resumen de evidencias y resultados, sin archivos ni acciones de gestión |
| CA-AU-HAL-01-10 | RN-AU-HAL-17 | ACR no disponible | Se abre el detalle | Informa que el expediente no está disponible y muestra los datos del hallazgo [PROVISIONAL B-54] |
| CA-AU-HAL-01-11 | RN-AU-HAL-15 | Hallazgo sin expediente y sin derivación pendiente | Se abre el detalle | No muestra datos de expediente ni indicación de pendiente |
| CA-AU-HAL-01-12 | RN-AU-HAL-14 | Versión vigente sin expediente cuya versión anterior lo tiene | Se consulta la vigente | No le atribuye el expediente ni el resultado de eficacia de la anterior |
| CA-AU-HAL-01-13 | RN-AU-HAL-14 | Hallazgo con dos versiones | Se consulta la historia | Distingue original y vigente, cada una con su código, responsable, expediente y resultado cuando apliquen |
| CA-AU-HAL-01-14 | RN-AU-HAL-12 | Hallazgo con documentos propios | Un usuario de su alcance los consulta | Los descarga del Repositorio Digital, sin evidencias de ACR ni de EFI [PROVISIONAL B-31] |

#### CU-AU-HAL-02 · Registrar un hallazgo

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-02-01 | RN-AU-HAL-01 | Usuario sin ser Propietario ni Coordinador de la norma | Intenta registrar | El servidor rechaza la operación |
| CA-AU-HAL-02-02 | RN-AU-HAL-02 | Fuente no habilitada para la norma | Se envía el registro | No se registra |
| CA-AU-HAL-02-03 | RN-AU-HAL-02 | Tipo habilitado | Se registra | El tratamiento de análisis, plan y eficacia se determina sin que el usuario lo elija |
| CA-AU-HAL-02-04 | RN-AU-HAL-07 | Registro sin responsable | Se guarda | Queda Pendiente, con código único, y se avisa al Coordinador |
| CA-AU-HAL-02-05 | RN-AU-HAL-07 | Registro con responsable habilitado | Se guarda | Queda Asignado y se avisa al responsable |
| CA-AU-HAL-02-06 | RN-AU-HAL-09 | Correo que no corresponde a un usuario reconocido, propuesta no confirmada | Se guarda | Queda Pendiente sin responsable [PROVISIONAL B-41] |
| CA-AU-HAL-02-07 | RN-AU-HAL-04 | Auditoría externa no aprobada | Se intenta asociar | No está disponible |
| CA-AU-HAL-02-08 | RN-AU-HAL-04 | Auditoría externa aprobada de ISO 9001 | Se registra con Reportante externo | Conserva el Reportante externo [PROVISIONAL B-30] |
| CA-AU-HAL-02-09 | RN-AU-HAL-04 | Registro de ISO 45001 | Se abre el formulario | No ofrece Reportante externo |
| CA-AU-HAL-02-10 | RN-AU-HAL-08 | Fecha de detección anterior | Se guarda | La fecha de registro es la de creación y no reemplaza la detección [PROVISIONAL B-29] |
| CA-AU-HAL-02-11 | RN-AU-HAL-02 | Formulario de registro | Se completa | La procedencia la determina el sistema y no se puede elegir como informe ni integración [PROVISIONAL B-42] |
| CA-AU-HAL-02-12 | RN-AU-HAL-17 | Hallazgo que cumple los datos de HAL pero no los de ACR | Se guarda | Se registra y queda pendiente de regularización cuando corresponda derivarlo, sin datos ficticios [PROVISIONAL B-39] |
| CA-AU-HAL-02-13 | RN-AU-HAL-02 | Registro manual sin descripción | Se guarda | El comportamiento depende de la obligatoriedad por definir; no se exige solo por el modelo [PROVISIONAL B-28] |
| CA-AU-HAL-02-14 | RN-AU-HAL-04 | Auditoría externa de otra norma, otra Unidad Operativa o eliminada | Se intenta asociar | No se registra |
| CA-AU-HAL-02-15 | RN-AU-HAL-04 | Auditoría externa aprobada asociada | Se registra el hallazgo | Recupera norma, Unidad Operativa y origen; no crea equipo, plan, informe ni cambia el estado de la auditoría |
| CA-AU-HAL-02-16 | RN-AU-HAL-09 | Responsable distinto del usuario que registra y del reportante | Se guarda | Se conservan las tres identidades por separado y el responsable se identifica como usuario de NOVA Seguridad |
| CA-AU-HAL-02-17 | RN-AU-HAL-02 | Registro con documentos propios | Se guarda | Quedan en el Repositorio Digital y asociados al hallazgo [PROVISIONAL B-31] |
| CA-AU-HAL-02-18 | RN-AU-HAL-02 | Norma con fuentes sin configurar | Se intenta registrar | Solo se ofrecen las fuentes habilitadas [PROVISIONAL B-32] |

#### CU-AU-HAL-03 · Cargar hallazgos masivamente

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-03-01 | RN-AU-HAL-05 | Archivo distinto de la plantilla Excel | Se selecciona | Se rechaza |
| CA-AU-HAL-03-02 | RN-AU-HAL-01 | Fila de una norma que no corresponde al usuario | Se valida | Muestra «La norma a la que estas asociada no corresponde y el archivo que está cargando del hallazgo corresponde a otra norma, corregir o no se le permitirá el registro» |
| CA-AU-HAL-03-03 | RN-AU-HAL-02 | Fila con fuente no habilitada | Se valida | Se identifica la fila |
| CA-AU-HAL-03-04 | RN-AU-HAL-05 | Una fila incompleta entre varias válidas | Se intenta confirmar | No se registra ningún hallazgo [PROVISIONAL B-33] |
| CA-AU-HAL-03-05 | RN-AU-HAL-05 | Fila duplicada | Se valida | Se identifica y no se registra el lote [PROVISIONAL B-33] |
| CA-AU-HAL-03-06 | RN-AU-HAL-05 | Vista previa abierta | No se confirma | No se crean hallazgos, correlativos, asignaciones ni avisos |
| CA-AU-HAL-03-07 | RN-AU-HAL-05 | Vista previa abierta | Pulsa «Cancelar» y confirma «Sí» | Vuelve a la pantalla principal sin registrar |
| CA-AU-HAL-03-08 | RN-AU-HAL-07 | Lote válido de dos filas | Pulsa «Confirma y Cargar» | Se crean dos hallazgos con códigos en el orden del archivo |
| CA-AU-HAL-03-09 | RN-AU-HAL-09 | Lote con responsables habilitados | Se confirma | Los responsables reciben aviso |
| CA-AU-HAL-03-10 | RN-AU-HAL-05 | Carga ya confirmada | Se reintenta | No se duplican hallazgos [PROVISIONAL B-33] |
| CA-AU-HAL-03-11 | RN-AU-HAL-05 | Plantilla sin filas de datos | Se selecciona | Se rechaza |
| CA-AU-HAL-03-12 | RN-AU-HAL-02 | Filas con tipo o Unidad Operativa incompatibles | Se valida | Se identifican y no se registra el lote |
| CA-AU-HAL-03-13 | RN-AU-HAL-05 | Permisos o datos cambiados tras la vista previa | Pulsa «Confirma y Cargar» | Se revalida y no se registra el lote |
| CA-AU-HAL-03-14 | RN-AU-HAL-05 | Falla el registro del lote | Se confirma | No queda ningún hallazgo parcial |
| CA-AU-HAL-03-15 | RN-AU-HAL-05 | Vista previa abierta | Pulsa «Cancelar» y confirma «No» | Regresa a la vista previa sin registrar |
| CA-AU-HAL-03-16 | RN-AU-HAL-07 | Lote con filas con y sin responsable | Se confirma | Unas quedan Asignadas y otras Pendientes |
| CA-AU-HAL-03-17 | RN-AU-HAL-09 | Falla un aviso tras registrar el lote | Termina la carga | Los hallazgos se conservan |

#### CU-AU-HAL-04 · Modificar o eliminar un hallazgo

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-04-01 | RN-AU-HAL-13 | Hallazgo manual sin expediente | El Coordinador de la norma lo modifica | Se guarda [PROVISIONAL B-37] |
| CA-AU-HAL-04-02 | RN-AU-HAL-13 | Hallazgo generado desde un informe | Se abre la edición | Los datos recibidos son de solo lectura |
| CA-AU-HAL-04-03 | RN-AU-HAL-13 | Hallazgo con expediente ACR | Se abre la edición | Los datos del expediente no se cambian |
| CA-AU-HAL-04-04 | RN-AU-HAL-13 | Hallazgo con versión sucesora | Se intenta eliminar | No se permite |
| CA-AU-HAL-04-05 | RN-AU-HAL-13 | Hallazgo manual sin expediente | Se confirma la eliminación | Se elimina lógicamente y el código no se reutiliza |
| CA-AU-HAL-04-06 | RN-AU-HAL-02 | Modificación a un tipo no habilitado | Se guarda | Se rechaza |
| CA-AU-HAL-04-07 | RN-AU-HAL-13 | Usuario Básico | Intenta eliminar | El servidor rechaza la operación |
| CA-AU-HAL-04-08 | RN-AU-HAL-13 | Hallazgo generado, integrado o con expediente | Se abre el detalle | No se ofrece eliminar [PROVISIONAL B-37] |
| CA-AU-HAL-04-09 | RN-AU-HAL-13 | Eliminación abierta y aparece eficacia, sucesora o expediente | Se confirma | No se elimina y se informa |
| CA-AU-HAL-04-10 | RN-AU-HAL-13 | Derivación solicitada sin confirmar | Se intenta eliminar | No se ofrece [PROVISIONAL B-37] |
| CA-AU-HAL-04-11 | RN-AU-HAL-07 | Hallazgo eliminado lógicamente | Se registra otro | No reutiliza el código y se conserva la trazabilidad |
| CA-AU-HAL-04-12 | RN-AU-HAL-11 | Hallazgo Pendiente eliminado | Vence el plazo de asignación | No se alerta, asigna ni deriva y no se toca ningún expediente |
| CA-AU-HAL-04-13 | RN-AU-HAL-13 | Hallazgo en edición | Se retira un documento propio | Se retira sin afectar evidencias de ACR ni de EFI [PROVISIONAL B-31] |

#### CU-AU-HAL-05 · Asignar o reasignar el responsable

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-05-01 | RN-AU-HAL-09 | Hallazgo Pendiente | El Coordinador guarda un responsable habilitado | Queda Asignado y se le avisa |
| CA-AU-HAL-05-02 | RN-AU-HAL-09 | Usuario inactivo o sin acceso | Se intenta asignar | No se asigna |
| CA-AU-HAL-05-03 | RN-AU-HAL-10 | Hallazgo Asignado | Se reasigna | Queda un solo responsable vigente, el anterior en el historial y el estado sin cambio |
| CA-AU-HAL-05-04 | RN-AU-HAL-09 | Reasignación guardada | Termina la operación | El nuevo responsable recibe aviso |
| CA-AU-HAL-05-05 | RN-AU-HAL-11 | Hallazgo Pendiente con más de dos días | Vence el plazo | Se genera la alerta [PROVISIONAL B-36] |
| CA-AU-HAL-05-06 | RN-AU-HAL-16 | Hallazgo con expediente ACR | Se reasigna el hallazgo | El Responsable del ACR no cambia [PROVISIONAL B-40] |
| CA-AU-HAL-05-07 | RN-AU-HAL-16 | Hallazgo con acciones en curso en ACR | Se reasigna | No se reinician plazos, ni cambian estados ni acciones del expediente [PROVISIONAL B-40] |
| CA-AU-HAL-05-08 | RN-AU-HAL-10 | Versión Cerrado | Se intenta reasignar | No se ofrece [PROVISIONAL B-71] |
| CA-AU-HAL-05-09 | RN-AU-HAL-11 | Hallazgo asignado antes de vencer el plazo | Vence el plazo | No se alerta [PROVISIONAL B-36] |
| CA-AU-HAL-05-10 | RN-AU-HAL-11 | Alerta ya generada y el hallazgo sigue Pendiente | Se procesa otra vez el control | No se repite fuera de la periodicidad por definir [PROVISIONAL B-36] |
| CA-AU-HAL-05-11 | RN-AU-HAL-11 | Nadie abre el hallazgo | Vence el plazo | El sistema genera la alerta igualmente [PROVISIONAL B-36] |

#### CU-AU-HAL-06 · Incorporar hallazgos del informe

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-06-01 | RN-AU-HAL-03 | Informe con dos no conformidades y una Conformidad | Se finaliza | Se crean dos hallazgos Pendientes con fuente Auditoría interna |
| CA-AU-HAL-06-02 | RN-AU-HAL-03 | Resultados ya incorporados | El evento se procesa otra vez | No se duplican |
| CA-AU-HAL-06-03 | RN-AU-HAL-07 | Hallazgo incorporado | Se registra | Tiene código único que no se reutiliza [PROVISIONAL B-34] |
| CA-AU-HAL-06-04 | RN-AU-HAL-02 | Resultado con tipo Observación en BASC | Se incorpora | Requiere análisis y plan, sin verificación de eficacia |
| CA-AU-HAL-06-05 | RN-AU-HAL-03 | Falla la incorporación | Termina la finalización del informe | Muestra «Auditoría finalizada. La incorporación de hallazgos está pendiente.» y se completa sin duplicar [PROVISIONAL B-54] |
| CA-AU-HAL-06-06 | RN-AU-HAL-03 | Resultado con clasificación y descripción en el informe | Se incorpora | Hereda norma, Unidad Operativa, auditoría, resultado, tipo y descripción |
| CA-AU-HAL-06-07 | RN-AU-HAL-03 | Falla parcial con hallazgos ya creados | Se regulariza | Solo se crean los faltantes [PROVISIONAL B-54] |
| CA-AU-HAL-06-08 | RN-AU-HAL-03 | Informe solo con Conformidad | Se finaliza | No se crea hallazgo y se confirma el resultado |
| CA-AU-HAL-06-09 | RN-AU-HAL-03 | Informe reabierto con un resultado ya incorporado y modificado | Se finaliza de nuevo | No se duplica el hallazgo; su actualización está por definir [PROVISIONAL B-12] |

#### CU-AU-HAL-07 · Recibir un hallazgo de SIGTASA SSOMA

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-07-01 | RN-AU-HAL-06 | Evento elegible de ISO 45001 | SIGTASA SSOMA lo comunica | Se crea un hallazgo que conserva el código del evento [PROVISIONAL B-02, B-03] |
| CA-AU-HAL-07-02 | RN-AU-HAL-06 | Evento ya recibido | Se vuelve a recibir | No se crea otro hallazgo inicial |
| CA-AU-HAL-07-03 | RN-AU-HAL-02 | Evento con una norma no admitida | Se recibe | No se crea y queda para regularización [PROVISIONAL B-54] |
| CA-AU-HAL-07-04 | RN-AU-HAL-07 | Evento sin responsable | Se crea el hallazgo | Queda Pendiente |
| CA-AU-HAL-07-05 | RN-AU-HAL-06 | Evento válido que no requiere derivación | Se comunica | No se crea hallazgo ni se marca como error [PROVISIONAL B-02] |
| CA-AU-HAL-07-06 | RN-AU-HAL-14 | Evento de Medio Ambiente con versiones sucesoras | Se vuelve a recibir | Devuelve el hallazgo inicial y no crea otra versión |
| CA-AU-HAL-07-07 | RN-AU-HAL-14 | SIGTASA SSOMA consulta una versión | Se atiende la consulta | Devuelve solo el expediente de esa versión [PROVISIONAL B-57] |

#### CU-AU-HAL-08 · Derivar un hallazgo al módulo ACR

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-08-01 | RN-AU-HAL-15 | No conformidad de BASC sin responsable y con datos completos | Se evalúa la derivación | Se deriva; la asignación no es condición [PROVISIONAL B-38] |
| CA-AU-HAL-08-02 | RN-AU-HAL-15 | Oportunidad de mejora sin análisis | Se registra | No se deriva |
| CA-AU-HAL-08-03 | RN-AU-HAL-02 | Hallazgo de SIGTASA SSOMA en Seguridad y Salud en el Trabajo | Se determina el tratamiento | No aplica verificación de eficacia |
| CA-AU-HAL-08-04 | RN-AU-HAL-17 | Falta el Área o el reportante | Se intenta derivar | Se conserva el hallazgo con derivación pendiente y sin datos ficticios [PROVISIONAL B-39] |
| CA-AU-HAL-08-05 | RN-AU-HAL-17 | ACR rechaza la solicitud | Se recibe la respuesta | Queda «Derivación pendiente de regularización» con el motivo [PROVISIONAL B-56] |
| CA-AU-HAL-08-06 | RN-AU-HAL-15 | El expediente ya existe | Se reintenta la derivación | ACR responde Ya vinculado y no se duplica |
| CA-AU-HAL-08-07 | RN-AU-HAL-16 | Expediente creado | Se cambia el responsable del hallazgo | No se modifica el Responsable del ACR |
| CA-AU-HAL-08-08 | RN-AU-HAL-15 | Hallazgo cuyo tratamiento requiere análisis recién registrado | Termina el registro | No se asume la derivación inmediata; su momento está por definir [PROVISIONAL B-38] |
| CA-AU-HAL-08-09 | RN-AU-HAL-15 | ACR responde Ya vinculado a otra versión | Se recibe la respuesta | No se vincula y queda para regularización [PROVISIONAL B-39] |
| CA-AU-HAL-08-10 | RN-AU-HAL-14 | Sucesora de Medio Ambiente sin identidad homologada | Llega el momento de derivar | No se envía con la referencia del expediente anterior y queda pendiente [PROVISIONAL B-39] |
| CA-AU-HAL-08-11 | RN-AU-HAL-17 | Falta un dato del contrato ACR | Se evalúa la derivación | El hallazgo sigue válido y no se solicita la derivación [PROVISIONAL B-39] |

#### CU-AU-HAL-09 · Crear la versión sucesora

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-HAL-09-01 | RN-AU-HAL-14 | Eficacia No eficaz | Se procesa la conclusión | La versión evaluada queda Cerrado y se abre una sucesora enlazada |
| CA-AU-HAL-09-02 | RN-AU-HAL-14 | Conclusión ya procesada | Se procesa otra vez | No se crea otra sucesora |
| CA-AU-HAL-09-03 | RN-AU-HAL-14 | Eficacia Eficaz | Se procesa | No se crea versión y el hallazgo conserva su estado [PROVISIONAL B-35] |
| CA-AU-HAL-09-04 | RN-AU-HAL-07 | Sucesora creada | Se le asigna código | Lleva sufijo correlativo y no reutiliza un código [PROVISIONAL B-34] |
| CA-AU-HAL-09-05 | RN-AU-HAL-10 | Versión evaluada con responsable | Se crea la sucesora | Nace Asignada con un solo responsable vigente [PROVISIONAL B-35] |
| CA-AU-HAL-09-06 | RN-AU-HAL-14 | Sucesora de SIGTASA SSOMA en Medio Ambiente | Se intenta derivar | Depende de la homologación con ACR [PROVISIONAL B-39] |
| CA-AU-HAL-09-07 | RN-AU-HAL-14 | Versión con expediente y resultado | Se crea la sucesora | No hereda código de expediente, estados ni resultado; conserva procedencia y origen |
| CA-AU-HAL-09-08 | RN-AU-HAL-09 | Responsable anterior inactivo, propuesta no adoptada | Se crea la sucesora | No se le asigna y queda Pendiente [PROVISIONAL B-35] |
| CA-AU-HAL-09-09 | RN-AU-HAL-14 | Falla la sucesora tras cerrar la anterior | Se regulariza | Se completa una sola sucesora y queda identificado el pendiente [PROVISIONAL B-54] |
| CA-AU-HAL-09-10 | RN-AU-HAL-14 | Conclusión de una versión anterior | Se recibe | No cierra ni crea versiones sobre la vigente |
| CA-AU-HAL-09-11 | RN-AU-HAL-15 | Sucesora creada que requiere análisis | Se prepara su expediente | La precarga corresponde a ACR y está por definir [PROVISIONAL B-38] |

### Dominio EFI

#### CU-AU-EFI-01 · Crear la verificación de eficacia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EFI-01-01 | RN-AU-EFI-01 | No conformidad de BASC con expediente | ACR comunica el cierre | Se crea una verificación Pendiente vinculada al expediente y al hallazgo |
| CA-AU-EFI-01-02 | RN-AU-EFI-01 | Observación de BASC | ACR comunica el cierre | No se crea |
| CA-AU-EFI-01-03 | RN-AU-EFI-01 | Evento de SIGTASA SSOMA en Seguridad y Salud en el Trabajo | ACR comunica el cierre | No se crea |
| CA-AU-EFI-01-04 | RN-AU-EFI-02 | Verificación existente con responsable | Se recibe de nuevo el cierre | No se duplica ni se reinician responsable, fecha o resultado |
| CA-AU-EFI-01-05 | RN-AU-EFI-15 | Cierre que no identifica la versión | Se recibe | No se crea y se registra la incidencia [PROVISIONAL B-54] |
| CA-AU-EFI-01-06 | RN-AU-EFI-10 | Versión sucesora con expediente propio cerrado | ACR comunica el cierre | Se crea otra verificación y la anterior no cambia [PROVISIONAL B-39] |
| CA-AU-EFI-01-07 | RN-AU-EFI-05 | Plan aprobado, sin ejecutar | Se registra la aprobación | No es el cierre y no se crea la verificación |
| CA-AU-EFI-01-08 | RN-AU-EFI-05 | Aprobación parcial de evidencias | Se registra la revisión | No se crea la verificación |
| CA-AU-EFI-01-09 | RN-AU-EFI-05 | Una acción ejecutada de varias | Se registra la acción | No se crea la verificación |
| CA-AU-EFI-01-10 | RN-AU-EFI-05 | Cierre comunicado y verificación recién creada | No tiene responsable ni fecha | La evaluación no está habilitada |
| CA-AU-EFI-01-11 | RN-AU-EFI-02 | Verificación sin responsable | Se repite el cierre | Se conserva la misma, sin responsable |
| CA-AU-EFI-01-12 | RN-AU-EFI-02 | Verificación con responsable y fecha | Se repite el cierre | Conserva responsable y fecha |
| CA-AU-EFI-01-13 | RN-AU-EFI-02 | Verificación concluida | Se repite el cierre | No se reactiva y conserva el resultado |
| CA-AU-EFI-01-14 | RN-AU-EFI-15 | Código de expediente vinculado a otra versión | Se recibe el cierre | No se asocia de nuevo y se registra la incidencia [PROVISIONAL B-54] |
| CA-AU-EFI-01-15 | RN-AU-EFI-02 | Cierre de una versión anterior ya verificada | Se recibe | No cambia esa verificación ni afecta a la versión vigente |
| CA-AU-EFI-01-16 | RN-AU-EFI-01 | Oportunidad de mejora de BASC | ACR comunica el cierre | No se crea |
| CA-AU-EFI-01-17 | RN-AU-EFI-01 | Hallazgo de SIGTASA SSOMA en Medio Ambiente | ACR comunica el cierre | Se crea la verificación |
| CA-AU-EFI-01-18 | RN-AU-EFI-01 | Hallazgo de auditoría ISO 45001, no procedente de SIGTASA SSOMA | ACR comunica el cierre | Se aplica la configuración de su tipo, sin excluirlo por la regla de SIGTASA SSOMA [PROVISIONAL B-32] |

#### CU-AU-EFI-02 · Consultar verificaciones de eficacia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EFI-02-01 | RN-AU-EFI-11 | Coordinador de ISO 9001 | Abre Evaluación de eficacia | Ve las de ISO 9001 |
| CA-AU-EFI-02-02 | RN-AU-EFI-11 | Responsable de Eficacia sin perfil de la norma | Abre Evaluación de eficacia | Ve solo las que tiene asignadas [PROVISIONAL B-41] |
| CA-AU-EFI-02-03 | RN-AU-EFI-11 | Verificación fuera del alcance | Intenta abrirla por su enlace | «No tiene permiso para realizar esta operación.» |
| CA-AU-EFI-02-04 | RN-AU-EFI-11 | Usuario sin verificaciones | Abre Evaluación de eficacia | Listado vacío con «No se encontraron registros.» |
| CA-AU-EFI-02-05 | RN-AU-EFI-13 | Pendiente con 15 días para la fecha | Se consulta | Semáforo verde |
| CA-AU-EFI-02-06 | RN-AU-EFI-13 | Pendiente con 14 días o en la fecha programada | Se consulta | Semáforo amarillo |
| CA-AU-EFI-02-07 | RN-AU-EFI-13 | Pendiente con fecha vencida | Se consulta | Semáforo rojo y estado Pendiente |
| CA-AU-EFI-02-08 | RN-AU-EFI-08 | Verificación concluida | Se abre con «Ver» | Solo consulta, con resultado y sin semáforo |
| CA-AU-EFI-02-09 | RN-AU-EFI-13 | Pendiente sin fecha programada | Se consulta | No muestra semáforo |
| CA-AU-EFI-02-10 | RN-AU-EFI-11 | Designado en una sola verificación de la norma | Consulta el listado | No ve las demás de esa norma [PROVISIONAL B-41] |
| CA-AU-EFI-02-11 | RN-AU-EFI-11 | Responsable anterior de una verificación reasignada | Intenta consultarla | Su acceso histórico está por definir [PROVISIONAL B-41] |
| CA-AU-EFI-02-12 | RN-AU-EFI-08 | ACR no disponible | Se abre el detalle | Se muestran los datos de EFI y se informa que el expediente no está disponible |
| CA-AU-EFI-02-13 | RN-AU-EFI-10 | Hallazgo con dos versiones | Se abre la verificación de la anterior | Muestra su propio expediente y resultado, sin presentarlos como vigentes [PROVISIONAL B-39] |

#### CU-AU-EFI-03 · Asignar responsable y fecha

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EFI-03-01 | RN-AU-EFI-03 | Verificación Pendiente | El Coordinador asigna responsable y fecha | Quedan registrados y se avisa al responsable |
| CA-AU-EFI-03-02 | RN-AU-EFI-03 | Auditor Líder sin designación | Intenta asignar o evaluar | No se permite |
| CA-AU-EFI-03-03 | RN-AU-EFI-03 | Verificación con responsable | Se reasigna | Queda un solo vigente y se conserva el anterior en el historial |
| CA-AU-EFI-03-04 | RN-AU-EFI-03 | Verificación con fecha | Se reprograma | No se crea asignación y se conserva el cambio [PROVISIONAL B-46] |
| CA-AU-EFI-03-05 | RN-AU-EFI-03 | Verificación concluida | Se intenta cambiar responsable o fecha | No se permite |
| CA-AU-EFI-03-06 | RN-AU-EFI-03 | Usuario inactivo | Se intenta designar | No se designa |
| CA-AU-EFI-03-07 | RN-AU-EFI-05 | Verificación con responsable y sin fecha | Se intenta evaluar | No está habilitada |
| CA-AU-EFI-03-08 | RN-AU-EFI-12 | Reasignación guardada | Toca el siguiente recordatorio | Lo recibe solo el nuevo responsable |
| CA-AU-EFI-03-09 | RN-AU-EFI-03 | Verificación Pendiente | Cambian a la vez responsable y fecha | Se conservan ambos historiales y sigue Pendiente [PROVISIONAL B-46] |
| CA-AU-EFI-03-10 | RN-AU-EFI-03 | Verificación con fecha programada | Solo se reasigna | La fecha no cambia |
| CA-AU-EFI-03-11 | RN-AU-EFI-03 | Usuario activo que no es Auditor Líder ni Responsable del ACR | Se intenta designar | Su elegibilidad está por definir [PROVISIONAL B-41] |
| CA-AU-EFI-03-12 | RN-AU-EFI-03 | Usuario designado | Se guarda la asignación | No se le asigna ningún perfil de NOVA Seguridad |

#### CU-AU-EFI-04 · Registrar y finalizar la evaluación

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EFI-04-01 | RN-AU-EFI-04 | Responsable de Eficacia vigente con datos completos | Pulsa «Finalizar» | Concluye y registra quién finalizó [PROVISIONAL B-46] |
| CA-AU-EFI-04-02 | RN-AU-EFI-04 | Coordinador distinto del asignado | Finaliza | Se permite y se conserva quién finalizó |
| CA-AU-EFI-04-03 | RN-AU-EFI-04 | Responsable anterior ya reasignado | Intenta finalizar | El servidor lo rechaza |
| CA-AU-EFI-04-04 | RN-AU-EFI-05 | Plan sin revisiones concluidas o sin cierre comunicado | Se intenta evaluar | No está habilitada |
| CA-AU-EFI-04-05 | RN-AU-EFI-06 | Falta el detalle o la evidencia | Pulsa «Finalizar» | Indica qué completar y sigue Pendiente |
| CA-AU-EFI-04-06 | RN-AU-EFI-06 | Fecha de evaluación futura en Lima | Pulsa «Finalizar» | No finaliza |
| CA-AU-EFI-04-07 | RN-AU-EFI-06 | Detalle de 1001 palabras | Pulsa «Finalizar» | No finaliza |
| CA-AU-EFI-04-08 | RN-AU-EFI-06 | Fecha de evaluación distinta de la programada | Pulsa «Finalizar» | Se admite |
| CA-AU-EFI-04-09 | RN-AU-EFI-07 | Cinco archivos adjuntos | Se intenta adjuntar otro | Se rechaza |
| CA-AU-EFI-04-10 | RN-AU-EFI-07 | Archivo de más de 10 MB o de formato no admitido | Se adjunta | Se rechaza |
| CA-AU-EFI-04-11 | RN-AU-EFI-08 | Dos usuarios sobre la misma Pendiente | Ambos finalizan | Se registra una sola conclusión |
| CA-AU-EFI-04-12 | RN-AU-EFI-05 | Verificación sin responsable o sin fecha | Se intenta finalizar | No se permite |
| CA-AU-EFI-04-13 | RN-AU-EFI-04 | Usuario que pierde el permiso o la asignación con la pantalla abierta | Confirma «Finalizar» | Se rechaza y sigue Pendiente |
| CA-AU-EFI-04-14 | RN-AU-EFI-06 | Evaluación realizada antes de la fecha programada | Pulsa «Finalizar» | Se admite |
| CA-AU-EFI-04-15 | RN-AU-EFI-06 | Evaluación realizada después de la fecha programada | Pulsa «Finalizar» | Se admite |
| CA-AU-EFI-04-16 | RN-AU-EFI-06 | Fecha de evaluación anterior a la culminación del plan | Pulsa «Finalizar» | No se rechaza por esa sola condición; la restricción es una propuesta [PROVISIONAL B-44] |
| CA-AU-EFI-04-17 | RN-AU-EFI-07 | Una evidencia válida | Pulsa «Finalizar» | Concluye |
| CA-AU-EFI-04-18 | RN-AU-EFI-07 | Cinco evidencias válidas | Pulsa «Finalizar» | Concluye |
| CA-AU-EFI-04-19 | RN-AU-EFI-07 | Archivo PDF de exactamente 10 MB | Se adjunta | Se admite |
| CA-AU-EFI-04-20 | RN-AU-EFI-07 | Falla la incorporación del único archivo | Pulsa «Finalizar» | No finaliza |
| CA-AU-EFI-04-21 | RN-AU-EFI-07 | Verificación Pendiente con archivo incorporado | Se retira | Deja de contar como evidencia |
| CA-AU-EFI-04-22 | RN-AU-EFI-08 | Verificación concluida | Se intenta retirar, agregar o sustituir una evidencia | No se permite |
| CA-AU-EFI-04-23 | RN-AU-EFI-06 | Datos ingresados y archivo adjunto sin finalizar | El usuario sale | Sigue Pendiente; qué se conserva está por definir [PROVISIONAL B-44] |
| CA-AU-EFI-04-24 | RN-AU-EFI-05 | Cierre ya registrado y ACR no disponible | Pulsa «Finalizar» | La indisponibilidad no lo impide [PROVISIONAL B-44] |

#### CU-AU-EFI-05 · Comunicar la conclusión

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EFI-05-01 | RN-AU-EFI-09 | Conclusión Eficaz | Se comunica | HAL la registra en la versión evaluada sin crear otra [PROVISIONAL B-35] |
| CA-AU-EFI-05-02 | RN-AU-EFI-09 | Conclusión No eficaz | Se comunica | HAL cierra la versión y crea una sola sucesora |
| CA-AU-EFI-05-03 | RN-AU-EFI-09 | Comunicación reintentada | Se procesa otra vez | No se duplican efectos |
| CA-AU-EFI-05-04 | RN-AU-EFI-12 | Conclusión registrada | Termina la comunicación | El Coordinador recibe el resultado y cesan los recordatorios |
| CA-AU-EFI-05-05 | RN-AU-EFI-14 | Hallazgo de SIGTASA SSOMA en Medio Ambiente | Concluye como Eficaz | El incidente o accidente no se cierra |
| CA-AU-EFI-05-06 | RN-AU-EFI-14 | Hallazgo de SIGTASA SSOMA en Medio Ambiente | Concluye como No eficaz | El estado del incidente o accidente no cambia |
| CA-AU-EFI-05-07 | RN-AU-EFI-09 | Conclusión No eficaz y falla HAL al crear la sucesora | Se procesa | La verificación sigue No eficaz y el efecto queda pendiente [PROVISIONAL B-54] |
| CA-AU-EFI-05-08 | RN-AU-EFI-12 | Efecto pendiente en HAL | Se avisa al Coordinador | Informa el resultado sin dar por creada la sucesora, y los recordatorios han cesado |
| CA-AU-EFI-05-09 | RN-AU-EFI-09 | Conclusión de una versión anterior comunicada otra vez | Se procesa | No genera otra sucesora ni afecta a la vigente |

#### CU-AU-EFI-06 · Avisar y recordar la verificación pendiente

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-EFI-06-01 | RN-AU-EFI-12 | Responsable recién asignado | Se guarda la asignación | Recibe el aviso |
| CA-AU-EFI-06-02 | RN-AU-EFI-12 | Verificación Pendiente | Corresponde recordar | El responsable vigente recibe el recordatorio [PROVISIONAL B-43] |
| CA-AU-EFI-06-03 | RN-AU-EFI-12 | Fecha reprogramada | Se guarda | Se actualizan los avisos |
| CA-AU-EFI-06-04 | RN-AU-EFI-12 | Verificación concluida | Corresponde recordar | No se envía |
| CA-AU-EFI-06-05 | RN-AU-EFI-13 | Cambio de color del semáforo | Se calcula | No cambia el estado ni genera por sí solo un envío |
| CA-AU-EFI-06-06 | RN-AU-EFI-12 | Recordatorio fallido y eficacia ya concluida | Se reintenta | No se envía |
| CA-AU-EFI-06-07 | RN-AU-EFI-12 | Recordatorio pendiente de un responsable reasignado | Corresponde emitirlo | No se envía al anterior |
| CA-AU-EFI-06-08 | RN-AU-EFI-12 | Asignación guardada | Se generan los avisos | Se emite un solo aviso de asignación |
| CA-AU-EFI-06-09 | RN-AU-EFI-12 | Eficacia concluida con HAL pendiente | Corresponde recordar | No se envía |

### Dominio ADT

#### CU-AU-ADT-01 · Consultar auditores e indicadores

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-01-01 | RN-AU-ADT-15 | Auditores activos e inactivos en una norma | Se consulta el indicador | Cuenta los activos por norma |
| CA-AU-ADT-01-02 | RN-AU-ADT-15 | Auditor con tres auditorías y una evaluación | Se consulta | Muestra ambas cifras por separado |
| CA-AU-ADT-01-03 | RN-AU-ADT-14 | Coordinador de BASC | Consulta evaluaciones | Ve las de BASC |
| CA-AU-ADT-01-04 | RN-AU-ADT-17 | Coordinador de BASC | Abre la ficha de un auditor habilitado también en ISO 9001 | No puede modificar la habilitación de ISO 9001 [PROVISIONAL B-47] |
| CA-AU-ADT-01-05 | RN-AU-ADT-15 | PLA no disponible | Se abre el perfil | Muestra la ficha e informa que las participaciones no están disponibles |
| CA-AU-ADT-01-06 | RN-AU-ADT-13 | Evaluación desaprobada | El Coordinador consulta el historial | Se muestra |
| CA-AU-ADT-01-07 | RN-AU-ADT-15 | Auditor Líder y Auditor de la misma norma | Se consultan los auditores activos | Se cuenta una sola vez |
| CA-AU-ADT-01-08 | RN-AU-ADT-15 | Una auditoría con dos evaluaciones del mismo auditor | Se consultan sus auditorías | Cuenta una auditoría |
| CA-AU-ADT-01-09 | RN-AU-ADT-15 | Auditor con experiencia declarada | Se consultan sus auditorías | La experiencia no suma |
| CA-AU-ADT-01-10 | RN-AU-ADT-15 | Ficha Inactiva con habilitación Vigente | Se consultan los auditores activos | No se cuenta |

#### CU-AU-ADT-02 · Mantener la ficha y las habilitaciones

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-02-01 | RN-AU-ADT-01 | Trabajador sin ficha | Se registra con una habilitación | Queda Activa |
| CA-AU-ADT-02-02 | RN-AU-ADT-01 | Ficha sin habilitación | Se guarda | No se registra e indica lo que falta [PROVISIONAL B-47] |
| CA-AU-ADT-02-03 | RN-AU-ADT-01 | Persona que no es trabajador de TASA | Se intenta registrar | No se permite |
| CA-AU-ADT-02-04 | RN-AU-ADT-02 | Trabajador con ficha | Se intenta otro registro | Se usa la ficha existente |
| CA-AU-ADT-02-05 | RN-AU-ADT-02 | Auditor de BASC vigente | Se agrega Auditor de BASC otra vez | No se repite |
| CA-AU-ADT-02-06 | RN-AU-ADT-03 | Auditor de BASC | Se agrega Auditor Líder de ISO 9001 | Se admiten ambas |
| CA-AU-ADT-02-07 | RN-AU-ADT-03 | Dos habilitaciones en la misma norma | Se asigna a una auditoría | Desempeña una sola función |
| CA-AU-ADT-02-08 | RN-AU-ADT-03 | Auditor de otra Unidad Operativa | Se consulta para una auditoría | No se excluye por ello |
| CA-AU-ADT-02-09 | RN-AU-ADT-03 | Observador sin ficha | Se asigna como Observador | No se le exige habilitación [PROVISIONAL B-53] |
| CA-AU-ADT-02-10 | RN-AU-ADT-17 | Coordinador de BASC | Intenta retirar una habilitación de ISO 9001 | No se permite [PROVISIONAL B-47] |
| CA-AU-ADT-02-11 | RN-AU-ADT-04 | Ficha Inactiva | Se le agrega una habilitación | La ficha sigue Inactiva |
| CA-AU-ADT-02-12 | RN-AU-ADT-03 | Auditor con habilitaciones en BASC e ISO 9001 | Se retira la de BASC | La de ISO 9001 y el estado de la ficha no cambian |
| CA-AU-ADT-02-13 | RN-AU-ADT-04 | Ficha con una sola habilitación Vigente | Se retira | No hay efecto automático sobre el estado de la ficha [PROVISIONAL B-47] |
| CA-AU-ADT-02-14 | RN-AU-ADT-03 | Habilitación retirada | Se intenta recuperarla | El tratamiento queda por definir [PROVISIONAL B-47] |

#### CU-AU-ADT-03 · Registrar formación y experiencia

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-03-01 | RN-AU-ADT-05 | Certificado con todos los datos y un PDF | Se guarda | Queda registrado |
| CA-AU-ADT-03-02 | RN-AU-ADT-05 | Certificado sin documento | Se guarda | Se señala el dato faltante |
| CA-AU-ADT-03-03 | RN-AU-ADT-05 | Fecha de fin anterior a la de inicio | Se guarda | Se señala [PROVISIONAL B-50] |
| CA-AU-ADT-03-04 | RN-AU-ADT-05 | Documento Word o de más de 10 MB en un certificado | Se adjunta | Se rechaza |
| CA-AU-ADT-03-05 | RN-AU-ADT-05 | Ficha sin experiencia | Se guarda | Se admite |
| CA-AU-ADT-03-06 | RN-AU-ADT-05 | Experiencia declarada | Se consulta el historial de auditorías de NOVA | No la incluye como participación |
| CA-AU-ADT-03-07 | RN-AU-ADT-06 | Certificado registrado | Se da de baja | Baja lógica; se conserva el historial |
| CA-AU-ADT-03-08 | RN-AU-ADT-05 | Falla la carga del documento | Se guarda | No se registra el certificado |
| CA-AU-ADT-03-09 | RN-AU-ADT-17 | Coordinador de BASC | Intenta dar de baja un certificado de ISO 9001 | No se permite [PROVISIONAL B-47] |
| CA-AU-ADT-03-10 | RN-AU-ADT-06 | Certificado de una norma con habilitación Vigente | Se da de baja | La habilitación no cambia |

#### CU-AU-ADT-04 · Inactivar y reactivar un auditor

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-04-01 | RN-AU-ADT-04 | Ficha Activa | Se inactiva sin motivo | No se permite |
| CA-AU-ADT-04-02 | RN-AU-ADT-04 | Ficha Activa | Se inactiva con motivo | No se ofrece para nuevas asignaciones y conserva el historial |
| CA-AU-ADT-04-03 | RN-AU-ADT-04 | Ficha inactiva con una habilitación retirada antes | Se reactiva | Esa habilitación sigue retirada |
| CA-AU-ADT-04-04 | RN-AU-ADT-04 | Auditor en una auditoría en curso | Se inactiva | La participación no cambia ni se reasigna [PROVISIONAL B-51] |
| CA-AU-ADT-04-05 | RN-AU-ADT-17 | Ficha habilitada en BASC e ISO 9001 y Coordinador solo de BASC | Intenta inactivarla | La operación está restringida [PROVISIONAL B-47] |
| CA-AU-ADT-04-06 | RN-AU-ADT-04 | Auditor con solicitudes pendientes e historial | Se inactiva | Se conservan |

#### CU-AU-ADT-06 · Responder la evaluación de un auditor

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-06-01 | RN-AU-ADT-09 | Evaluador designado | Guarda sin finalizar | Sigue Pendiente y no se publica nada [PROVISIONAL B-72] |
| CA-AU-ADT-06-02 | RN-AU-ADT-09 | Un criterio sin responder | Pulsa «Finalizar» | No finaliza |
| CA-AU-ADT-06-03 | RN-AU-ADT-09 | Coordinador no designado | Intenta responder | El servidor lo rechaza |
| CA-AU-ADT-06-04 | RN-AU-ADT-14 | Evaluador sin otro perfil | Abre sus evaluaciones | Ve solo las que le designan |
| CA-AU-ADT-06-05 | RN-AU-ADT-08 | Cuestionario actualizado tras crear la solicitud | Se responde | Usa la versión de la solicitud [PROVISIONAL B-48] |
| CA-AU-ADT-06-06 | RN-AU-ADT-08 | Puntajes que suman 42 en BASC | Finaliza | Aprobado |
| CA-AU-ADT-06-07 | RN-AU-ADT-10 | Puntajes que suman 41 sin comentario | Pulsa «Finalizar» | No finaliza |
| CA-AU-ADT-06-08 | RN-AU-ADT-10 | Puntajes que suman 41 con comentario | Pulsa «Finalizar» | Finaliza como Desaprobado |
| CA-AU-ADT-06-09 | RN-AU-ADT-11 | Evaluación finalizada | Se intenta modificar | No se permite [PROVISIONAL B-51] |
| CA-AU-ADT-06-10 | RN-AU-ADT-11 | Evaluación finalizada en un año anterior | Se descarga | Conserva el año de la evaluación y el nombre del archivo |
| CA-AU-ADT-06-11 | RN-AU-ADT-16 | Evaluador que es la persona evaluada | Intenta responder | Se rechaza [PROVISIONAL B-51] |
| CA-AU-ADT-06-12 | RN-AU-ADT-11 | Evaluación Finalizada | Su evaluador la consulta | La ve sin poder modificarla |
| CA-AU-ADT-06-13 | RN-AU-ADT-14 | Evaluación Finalizada de BASC | La consulta el Coordinador de BASC | La ve sin poder modificarla |
| CA-AU-ADT-06-14 | RN-AU-ADT-08 | Evaluación de ISO 14001 sin umbral homologado | Se califica | No se aplica el umbral de 42 ni se determina resultado [PROVISIONAL B-48] |
| CA-AU-ADT-06-15 | RN-AU-ADT-08 | Evaluación de ISO 45001 sin umbral homologado | Se califica | No se aplica el umbral de 42 ni se determina resultado [PROVISIONAL B-48] |
| CA-AU-ADT-06-16 | RN-AU-ADT-09 | La asignación cambia con el formulario abierto | Confirma «Finalizar» | No se registra |

#### CU-AU-ADT-05 · Crear solicitudes de evaluación

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-05-01 | RN-AU-ADT-07 | Auditor con participación efectiva | PLA solicita su evaluación | Se crea Pendiente |
| CA-AU-ADT-05-02 | RN-AU-ADT-07 | Observador | Se solicita su evaluación | No se crea |
| CA-AU-ADT-05-03 | RN-AU-ADT-07 | Auditor reasignado con participación efectiva | Se solicita | Se crea [PROVISIONAL B-24] |
| CA-AU-ADT-05-04 | RN-AU-ADT-07 | Solicitud Pendiente | Se reenvía al mismo evaluador | No se duplica y se le vuelve a avisar |
| CA-AU-ADT-05-05 | RN-AU-ADT-07 | Solicitud Finalizada | Se reenvía al mismo evaluador | No se crea otra ni se reactiva |
| CA-AU-ADT-05-06 | RN-AU-ADT-07 | Solicitud Pendiente con un evaluador | Se elige otro | Adicionar o sustituir está por definir [PROVISIONAL B-52] |
| CA-AU-ADT-05-07 | RN-AU-ADT-08 | Norma sin cuestionario validado | Se solicita | No se usa el de otra y queda como efecto pendiente de regularizar [PROVISIONAL B-48, B-54] |
| CA-AU-ADT-05-08 | RN-AU-ADT-07 | Solicitud ya creada y avisada | Se reintenta la misma operación | No duplica solicitud ni aviso |
| CA-AU-ADT-05-09 | RN-AU-ADT-16 | Evaluador igual a la persona evaluada | Se recibe la solicitud | No se crea [PROVISIONAL B-51] |
| CA-AU-ADT-05-10 | RN-AU-ADT-07 | Evaluador no identificable | Se recibe la solicitud | Queda pendiente de regularizar [PROVISIONAL B-54] |
| CA-AU-ADT-05-11 | RN-AU-ADT-08 | Efecto pendiente por falta de cuestionario | Se regulariza la configuración | Se completa sin reenviar el informe [PROVISIONAL B-48, B-54] |
| CA-AU-ADT-05-12 | RN-AU-ADT-07 | Evaluación Finalizada con un evaluador | Se elige otro | La finalizada no se reemplaza ni reactiva; admitir otra está por definir [PROVISIONAL B-52] |

#### CU-AU-ADT-07 · Recordar y notificar evaluaciones

| Escenario | Regla | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-AU-ADT-07-01 | RN-AU-ADT-12 | Solicitud Pendiente desde hace un mes | Corresponde recordar | Se envía con código y fecha de auditoría [PROVISIONAL B-05] |
| CA-AU-ADT-07-02 | RN-AU-ADT-12 | Solicitud Pendiente | El Coordinador envía un recordatorio | El evaluador lo recibe |
| CA-AU-ADT-07-03 | RN-AU-ADT-12 | Solicitud Finalizada | Se reintenta un recordatorio | No se envía |
| CA-AU-ADT-07-04 | RN-AU-ADT-13 | Evaluación aprobada | Se finaliza | El Coordinador recibe el resultado en verde |
| CA-AU-ADT-07-05 | RN-AU-ADT-13 | Evaluación desaprobada | Se finaliza | El resultado llega en rojo y no se inactiva al auditor |
| CA-AU-ADT-07-06 | RN-AU-ADT-13 | Falla el aviso del resultado | Se procesa | La evaluación sigue Finalizada |
| CA-AU-ADT-07-07 | RN-AU-ADT-17 | Coordinador de BASC y solicitud de ISO 9001 | Envía un recordatorio manual | No se permite |
| CA-AU-ADT-07-08 | RN-AU-ADT-12 | Evaluación Finalizada con aviso de resultado fallido | Corresponde recordar | No se envía |
| CA-AU-ADT-07-09 | RN-AU-ADT-07 | Aviso ya enviado | Se reintenta técnicamente | No se duplica |
