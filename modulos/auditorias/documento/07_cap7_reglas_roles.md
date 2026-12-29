# 7. Reglas de negocio consolidadas

Este capítulo consolida las reglas del capítulo 3 y los permisos ya establecidos. No crea reglas, estados ni facultades nuevas. La redacción completa, las fuentes y el estado de cada regla están en el capítulo 3; aquí cada regla se resume. La marca «(B-nn)» indica que un aspecto de la regla sigue por validar en el Anexo B y se aplica de forma provisional.

## 7.1 Matriz de reglas

Criterio de prioridad: **Alta**, si su incumplimiento rompe un flujo principal, el control de acceso o un dato compartido; **Media**, si afecta un flujo alternativo, un cálculo o un aviso; **Baja**, si solo afecta la presentación o un dato opcional.

### PRO · Programa de auditorías

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-AU-PRO-01 | El sistema genera un solo programa por especialidad y año. | Programa de auditorías | Alta | CU-AU-PRO-01 |
| RN-AU-PRO-02 | Una auditoría pertenece a un programa y tiene una sola norma y una sola Unidad Operativa. | Auditoría, Programa de auditorías | Alta | CU-AU-PRO-03 |
| RN-AU-PRO-03 | El año de la auditoría es el de su programa. | Auditoría | Media | CU-AU-PRO-01, CU-AU-PRO-03 |
| RN-AU-PRO-04 | Correlativo único por norma y año, sin reutilización. | Auditoría | Alta | CU-AU-PRO-03 |
| RN-AU-PRO-05 | El código se forma con norma, Unidad Operativa, tipo, número y año. | Auditoría | Alta | CU-AU-PRO-03 |
| RN-AU-PRO-06 | Fechas obligatorias, no anteriores a la fecha actual de Lima y con fin no anterior al inicio. | Auditoría | Alta | CU-AU-PRO-03 |
| RN-AU-PRO-07 | Aviso de auditoría de otra norma en el mismo rango, con opción de continuar o cancelar. | Auditoría | Baja | CU-AU-PRO-03 |
| RN-AU-PRO-08 | Solo el Coordinador o el Propietario de la norma registran, corrigen y finalizan el registro. | Auditoría | Alta | CU-AU-PRO-02, CU-AU-PRO-03, CU-AU-PRO-04, CU-AU-PRO-05, CU-AU-PRO-06 |
| RN-AU-PRO-09 | La evaluación recibe las auditorías solo al finalizar el registro. | Auditoría, Programa de auditorías | Alta | CU-AU-PRO-04 |
| RN-AU-PRO-10 | Registro de auditorías hasta el último día de febrero del año siguiente (B-09). | Programa de auditorías, Auditoría | Media | CU-AU-PRO-02, CU-AU-PRO-03 |
| RN-AU-PRO-11 | El estado del programa se calcula de sus auditorías vigentes (precedencia, B-07). | Programa de auditorías | Alta | CU-AU-EVA-01, CU-AU-EVA-02, CU-AU-PRO-01, CU-AU-PRO-02, CU-AU-PRO-04, CU-AU-PRO-05, CU-AU-PRO-08, CU-AU-PRO-10 |
| RN-AU-PRO-12 | La auditoría observada se corrige y queda en evaluación Corregido. | Auditoría, Evaluación de auditoría | Alta | CU-AU-PRO-05 |
| RN-AU-PRO-13 | La auditoría externa termina en la evaluación, sin equipo, plan ni informe. | Auditoría | Alta | CU-AU-PRO-10 |
| RN-AU-PRO-14 | Solo se modifica en planificación o ejecución; el informe finalizado bloquea la modificación ordinaria. | Auditoría | Alta | CU-AU-PRO-06 |
| RN-AU-PRO-15 | Los cambios de flujo exigen motivo; los solo informativos no. | Auditoría, Reprogramación de auditoría | Alta | CU-AU-PRO-05, CU-AU-PRO-06 |
| RN-AU-PRO-16 | Un cambio de flujo en una auditoría aprobada la deja en evaluación Corregido y estado Reprogramada (salida, B-08). | Auditoría, Reprogramación de auditoría | Alta | CU-AU-EVA-02, CU-AU-PRO-06 |
| RN-AU-PRO-17 | Cada cambio de fechas conserva fechas anteriores y nuevas, motivo y usuario. | Reprogramación de auditoría | Media | CU-AU-PRO-05, CU-AU-PRO-06 |
| RN-AU-PRO-18 | El cambio de norma, dentro de la especialidad, asigna nuevo número y código (B-10, B-13). | Auditoría | Alta | CU-AU-PRO-05, CU-AU-PRO-06 |
| RN-AU-PRO-19 | El estado de la auditoría avanza por sus hitos. | Auditoría | Alta | CU-AU-PRO-10 |
| RN-AU-PRO-20 | No se elimina con informe finalizado ni, si es externa, con hallazgos vinculados. | Auditoría | Alta | CU-AU-PRO-08 |
| RN-AU-PRO-21 | La eliminación permitida es lógica y detiene los avisos. | Auditoría | Media | CU-AU-PRO-08 |
| RN-AU-PRO-22 | El Coordinador o el Propietario suspenden auditorías Asignadas, En Atención o Por Ejecutar (B-11). | Auditoría, Evento de suspensión | Media | CU-AU-PRO-07 |
| RN-AU-PRO-23 | Al reanudar se recupera el estado previo y se emite un solo aviso. | Auditoría, Evento de suspensión | Media | CU-AU-PRO-07 |
| RN-AU-PRO-24 | Solo el Auditor Líder reabre una auditoría Finalizada, con motivo (B-12). | Auditoría, Informe de auditoría | Alta | CU-AU-PRO-09 |

### EVA · Evaluación del programa

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-AU-EVA-01 | El Propietario evalúa solo las auditorías de sus normas. | Evaluación de auditoría, Auditoría | Alta | CU-AU-EVA-01, CU-AU-EVA-02, CU-AU-PRO-02 |
| RN-AU-EVA-02 | Se evalúan las auditorías presentadas, corregidas o con modificación solicitada. | Auditoría, Evaluación de auditoría | Alta | CU-AU-EVA-01, CU-AU-EVA-02 |
| RN-AU-EVA-03 | Decisión por auditoría; «Aprobar todas» no sobrescribe decisiones (B-65). | Evaluación de auditoría | Media | CU-AU-EVA-02 |
| RN-AU-EVA-04 | Observar exige observación no vacía (límite de palabras, B-15). | Evaluación de auditoría | Media | CU-AU-EVA-02 |
| RN-AU-EVA-05 | Las decisiones surten efecto solo al finalizar. | Evaluación de auditoría, Programa de auditorías | Alta | CU-AU-EVA-02 |
| RN-AU-EVA-06 | No se finaliza con auditorías pendientes sin decisión en las normas autorizadas. | Evaluación de auditoría | Alta | CU-AU-EVA-02 |
| RN-AU-EVA-07 | Una auditoría aprobada solo se vuelve a evaluar tras un cambio de flujo. | Evaluación de auditoría | Media | CU-AU-EVA-02 |
| RN-AU-EVA-08 | Una auditoría observada espera su corrección para una nueva evaluación. | Evaluación de auditoría | Media | CU-AU-EVA-02 |
| RN-AU-EVA-09 | Como máximo una ronda sin finalizar; las finalizadas son inmutables. | Evaluación de auditoría | Alta | CU-AU-EVA-02 |
| RN-AU-EVA-10 | La aprobación registra quién y cuándo, y habilita el equipo o deja No aplica. | Evaluación de auditoría, Auditoría | Alta | CU-AU-EVA-02 |
| RN-AU-EVA-11 | Aviso consolidado al Coordinador al finalizar. | Evaluación de auditoría | Media | CU-AU-EVA-02 |
| RN-AU-EVA-12 | El listado muestra evaluador y fecha de la última evaluación del programa. | Programa de auditorías, Evaluación de auditoría | Baja | CU-AU-EVA-01, CU-AU-PRO-02 |
| RN-AU-EVA-13 | Cómputo de correcciones por auditoría y programa (B-17). | Auditoría, Programa de auditorías | Media | CU-AU-EVA-01, CU-AU-EVA-02, CU-AU-PRO-02, CU-AU-PRO-05 |
| RN-AU-EVA-14 | El Propietario puede registrar y evaluar la misma auditoría. | Evaluación de auditoría | Media | CU-AU-EVA-02 |

### PLA · Planificación, ejecución e informe

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-AU-PLA-01 | Equipo solo en auditoría interna aprobada, con habilitación; el Observador sin ella (B-53). | Participación en el equipo | Alta | CU-AU-PLA-01 |
| RN-AU-PLA-02 | Un solo Auditor Líder obligatorio; Auditores y Observadores opcionales. | Participación en el equipo | Alta | CU-AU-PLA-01 |
| RN-AU-PLA-03 | Una sola función vigente por persona en la auditoría. | Participación en el equipo | Alta | CU-AU-PLA-01 |
| RN-AU-PLA-04 | Reasignación sin motivo hasta finalizar el informe (B-24, B-68). | Participación en el equipo, Actividad del plan | Alta | CU-AU-PLA-01 |
| RN-AU-PLA-05 | Actividades cargadas desde la plantilla de la norma, dentro del periodo (B-21). | Plan de auditoría, Actividad del plan | Media | CU-AU-PLA-02 |
| RN-AU-PLA-06 | Solo el Auditor Líder elabora el plan. | Plan de auditoría | Alta | CU-AU-PLA-02 |
| RN-AU-PLA-07 | «Finalizar Plan» exige los datos mínimos completos (B-22). | Plan de auditoría, Actividad del plan | Alta | CU-AU-PLA-02 |
| RN-AU-PLA-08 | Solo se envía un plan Finalizado; el envío no cambia estados. | Plan de auditoría | Media | CU-AU-PLA-03 |
| RN-AU-PLA-09 | Reunión y asistencia son datos distintos, sin personas repetidas (B-70). | Reunión, Asistencia | Media | CU-AU-PLA-02, CU-AU-PLA-04 |
| RN-AU-PLA-10 | El informe lo elabora solo el Auditor Líder sobre un plan Finalizado (B-19, B-20). | Informe de auditoría, Actividad del plan | Alta | CU-AU-PLA-05 |
| RN-AU-PLA-11 | Cada resultado nace como Conformidad; los demás exigen descripción (B-32). | Resultado de auditoría | Alta | CU-AU-PLA-05 |
| RN-AU-PLA-12 | «Finalizar Auditoría» exige resultados completos. | Informe de auditoría, Resultado de auditoría | Alta | CU-AU-PLA-05 |
| RN-AU-PLA-13 | Cada resultado distinto de Conformidad genera un solo hallazgo inicial (B-12). | Resultado de auditoría, Hallazgo | Alta | CU-AU-PLA-05 |
| RN-AU-PLA-14 | Solo se envía un informe Finalizado; el primer envío solicita evaluación. | Informe de auditoría, Solicitud de evaluación | Alta | CU-AU-PLA-06 |
| RN-AU-PLA-15 | Evaluación solo de Líder y Auditores con participación efectiva (B-52, B-69). | Participación en el equipo, Solicitud de evaluación | Alta | CU-AU-PLA-06 |
| RN-AU-PLA-16 | Un adjunto de usuario de hasta 10 MB, distinto del documento generado (B-25). | Plan de auditoría, Informe de auditoría | Media | CU-AU-PLA-02, CU-AU-PLA-05 |
| RN-AU-PLA-17 | Fecha del documento según su envío; año original de la auditoría (B-26). | Plan de auditoría, Informe de auditoría | Baja | CU-AU-PLA-03, CU-AU-PLA-06 |
| RN-AU-PLA-18 | Cada documento enviado se conserva sin reemplazo. | Plan de auditoría, Informe de auditoría | Media | CU-AU-PLA-03, CU-AU-PLA-06 |
| RN-AU-PLA-19 | Una modificación que invalida el plan lo devuelve a En elaboración (B-08). | Plan de auditoría | Media | CU-AU-PLA-02 |
| RN-AU-PLA-20 | La reapertura no altera hallazgos, expedientes ni evaluaciones ya gestionados (B-12). | Informe de auditoría, Resultado de auditoría | Alta | CU-AU-PLA-05, CU-AU-PRO-09 |
| RN-AU-PLA-21 | Asistencia visible para Propietario, Coordinador y Auditor Líder; la registra el Líder (B-27). | Asistencia | Media | CU-AU-PLA-04 |
| RN-AU-PLA-22 | Coordinador o Propietario cambian fechas desde el plan, con motivo y nueva evaluación (B-68). | Plan de auditoría, Auditoría | Alta | CU-AU-PLA-02 |

### HAL · Hallazgos

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-AU-HAL-01 | Propietario y Coordinador registran y cargan en sus normas. | Hallazgo | Alta | CU-AU-HAL-02, CU-AU-HAL-03 |
| RN-AU-HAL-02 | Tipo y fuente habilitados por norma; el tratamiento no lo decide el usuario (B-32). | Hallazgo | Alta | CU-AU-HAL-02, CU-AU-HAL-03, CU-AU-HAL-04, CU-AU-HAL-06, CU-AU-HAL-07, CU-AU-HAL-08 |
| RN-AU-HAL-03 | Cada resultado del informe distinto de Conformidad genera un solo hallazgo inicial Pendiente. | Hallazgo, Resultado de auditoría | Alta | CU-AU-HAL-06 |
| RN-AU-HAL-04 | Hallazgos de auditoría externa solo si está aprobada (B-30). | Hallazgo, Auditoría | Alta | CU-AU-HAL-02 |
| RN-AU-HAL-05 | Carga masiva con plantilla, vista previa y registro total o nulo (B-33). | Hallazgo | Media | CU-AU-HAL-03 |
| RN-AU-HAL-06 | SSOMA deriva solo eventos elegibles, sin duplicar el hallazgo (B-02, B-03). | Hallazgo | Alta | CU-AU-HAL-07 |
| RN-AU-HAL-07 | Código único no reutilizable; estado según tenga responsable (B-34). | Hallazgo | Alta | CU-AU-HAL-02, CU-AU-HAL-03, CU-AU-HAL-06, CU-AU-HAL-07, CU-AU-HAL-09 |
| RN-AU-HAL-08 | La fecha de registro es distinta de la de detección (B-29). | Hallazgo | Media | CU-AU-HAL-01, CU-AU-HAL-02 |
| RN-AU-HAL-09 | Propietario y Coordinador asignan a un usuario activo, con aviso (B-41). | Asignación de hallazgo | Alta | CU-AU-HAL-02, CU-AU-HAL-03, CU-AU-HAL-05 |
| RN-AU-HAL-10 | Un solo responsable vigente; reasignar conserva estado y avance. | Asignación de hallazgo | Alta | CU-AU-HAL-05, CU-AU-HAL-09 |
| RN-AU-HAL-11 | Asignación en un máximo de dos días, con alerta (B-36). | Hallazgo, Asignación de hallazgo | Media | CU-AU-HAL-05 |
| RN-AU-HAL-12 | Consulta limitada a normas autorizadas, por perfil y por asignación (B-41). | Hallazgo | Alta | CU-AU-HAL-01 |
| RN-AU-HAL-13 | Modificación y eliminación lógica con restricciones por origen y situación (B-37). | Hallazgo | Media | CU-AU-HAL-04 |
| RN-AU-HAL-14 | No eficaz cierra la versión y abre una sola sucesora (B-35, B-38, B-39). | Hallazgo | Alta | CU-AU-HAL-01, CU-AU-HAL-09 |
| RN-AU-HAL-15 | El hallazgo que requiere análisis es elegible para ACR, con o sin responsable (B-38). | Hallazgo | Alta | CU-AU-HAL-08 |
| RN-AU-HAL-16 | Cambiar el responsable del hallazgo no cambia al Responsable del ACR (B-40). | Asignación de hallazgo | Media | CU-AU-HAL-01, CU-AU-HAL-05, CU-AU-HAL-08 |
| RN-AU-HAL-17 | Una derivación incompleta o rechazada queda pendiente de regularizar (B-56). | Hallazgo | Media | CU-AU-HAL-01, CU-AU-HAL-08 |

### EFI · Eficacia

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-AU-EFI-01 | El cierre del expediente ACR crea la verificación cuando el tratamiento la exige (B-32). | Verificación de eficacia | Alta | CU-AU-EFI-01 |
| RN-AU-EFI-02 | El cierre repetido conserva la verificación (contrato con ACR por confirmar). | Verificación de eficacia | Alta | CU-AU-EFI-01 |
| RN-AU-EFI-03 | Coordinador o Propietario asignan responsable y fecha mientras esté Pendiente (B-41, B-44). | Verificación de eficacia, Asignación de verificador | Alta | CU-AU-EFI-03 |
| RN-AU-EFI-04 | Evalúan el Responsable de Eficacia vigente, el Coordinador o el Propietario (B-46). | Verificación de eficacia | Alta | CU-AU-EFI-04 |
| RN-AU-EFI-05 | La evaluación se habilita solo con todas las condiciones cumplidas. | Verificación de eficacia | Alta | CU-AU-EFI-03, CU-AU-EFI-04 |
| RN-AU-EFI-06 | «Finalizar» exige resultado, fecha, detalle y evidencia (B-44). | Verificación de eficacia, Evidencia de eficacia | Alta | CU-AU-EFI-04 |
| RN-AU-EFI-07 | Hasta 5 evidencias de 10 MB en los formatos admitidos. | Evidencia de eficacia | Media | CU-AU-EFI-04 |
| RN-AU-EFI-08 | Una sola conclusión; finalizada no se reabre. | Verificación de eficacia | Alta | CU-AU-EFI-02, CU-AU-EFI-04 |
| RN-AU-EFI-09 | La conclusión es única ante reintentos; No eficaz genera una sucesora. | Verificación de eficacia, Hallazgo | Alta | CU-AU-EFI-05 |
| RN-AU-EFI-10 | La sucesora tiene expediente y verificación propios (B-39). | Verificación de eficacia, Hallazgo | Alta | CU-AU-EFI-01 |
| RN-AU-EFI-11 | Consulta limitada a normas autorizadas y a asignaciones (B-41). | Verificación de eficacia | Alta | CU-AU-EFI-02 |
| RN-AU-EFI-12 | Avisos y recordatorios al responsable vigente, con cese al concluir (B-43). | Verificación de eficacia, Asignación de verificador | Media | CU-AU-EFI-03, CU-AU-EFI-05, CU-AU-EFI-06 |
| RN-AU-EFI-13 | Semáforo de la verificación Pendiente según la fecha programada. | Verificación de eficacia | Baja | CU-AU-EFI-02, CU-AU-EFI-06 |
| RN-AU-EFI-14 | El resultado no cierra el evento de SIGTASA SSOMA (B-45). | Verificación de eficacia | Media | CU-AU-EFI-05 |
| RN-AU-EFI-15 | Un cierre no identificable no crea verificación (B-54). | Verificación de eficacia | Alta | CU-AU-EFI-01 |

### ADT · Auditores

| ID | Descripción | Entidades afectadas | Prioridad | Casos de uso |
|---|---|---|---|---|
| RN-AU-ADT-01 | Ficha sobre un trabajador de TASA, con al menos una habilitación (B-47). | Auditor, Habilitación | Alta | CU-AU-ADT-02 |
| RN-AU-ADT-02 | Una sola ficha por persona y sin función repetida por norma. | Auditor, Habilitación | Alta | CU-AU-ADT-02 |
| RN-AU-ADT-03 | La asignación respeta la habilitación por norma y función (B-53). | Habilitación | Alta | CU-AU-ADT-02 |
| RN-AU-ADT-04 | Inactivar exige motivo y conserva el historial (B-51). | Auditor | Media | CU-AU-ADT-04 |
| RN-AU-ADT-05 | Datos obligatorios del certificado; experiencia opcional (B-50). | Formación, Experiencia | Media | CU-AU-ADT-03 |
| RN-AU-ADT-06 | Baja lógica de formación y experiencia. | Formación, Experiencia | Baja | CU-AU-ADT-03 |
| RN-AU-ADT-07 | Solicitud por participación y evaluador, sin duplicar en reenvíos (B-24, B-52). | Solicitud de evaluación | Alta | CU-AU-ADT-05, CU-AU-ADT-07 |
| RN-AU-ADT-08 | Cuestionario vigente al crear la solicitud; puntaje por suma (B-48). | Solicitud de evaluación, Cuestionario, Respuesta | Media | CU-AU-ADT-05, CU-AU-ADT-06 |
| RN-AU-ADT-09 | Solo el evaluador designado responde y finaliza. | Evaluación de auditor | Alta | CU-AU-ADT-06 |
| RN-AU-ADT-10 | Desaprobado exige comentario. | Evaluación de auditor | Media | CU-AU-ADT-06 |
| RN-AU-ADT-11 | La evaluación finalizada es de solo consulta (B-51). | Evaluación de auditor | Alta | CU-AU-ADT-06 |
| RN-AU-ADT-12 | Recordatorio mensual y manual mientras esté Pendiente (B-05). | Solicitud de evaluación | Media | CU-AU-ADT-07 |
| RN-AU-ADT-13 | Resultado al Coordinador; la desaprobación no inactiva (B-51). | Evaluación de auditor, Auditor | Media | CU-AU-ADT-01, CU-AU-ADT-07 |
| RN-AU-ADT-14 | El evaluador accede solo a sus solicitudes designadas (B-47). | Solicitud de evaluación, Evaluación de auditor | Alta | CU-AU-ADT-01, CU-AU-ADT-06 |
| RN-AU-ADT-15 | Indicadores calculados, sin contadores manuales. | Auditor, Evaluación de auditor | Media | CU-AU-ADT-01 |
| RN-AU-ADT-16 | El evaluador no puede ser la persona evaluada (propuesta, B-51). | Solicitud de evaluación | Alta | CU-AU-ADT-05, CU-AU-ADT-06 |
| RN-AU-ADT-17 | Coordinador y Propietario gestionan las habilitaciones de sus normas; la inactivación global se restringe en fichas de varias normas (B-47). | Auditor, Habilitación | Alta | CU-AU-ADT-01, CU-AU-ADT-02, CU-AU-ADT-03, CU-AU-ADT-04, CU-AU-ADT-07 |

### Pie de conteos

«Por validar» reúne las reglas que tienen al menos un aspecto pendiente, provisional o propuesto, aunque el resto de la regla sea firme.

| Dominio | Reglas | Firme | Nuevo NOVA | Por validar | Cálculo | Política | Validación |
|---|---|---|---|---|---|---|---|
| PRO | 24 | 15 | 3 | 6 | 4 | 11 | 9 |
| EVA | 14 | 10 | 1 | 3 | 2 | 6 | 6 |
| PLA | 22 | 8 | 1 | 13 | 1 | 9 | 12 |
| HAL | 17 | 3 | 0 | 14 | 2 | 8 | 7 |
| EFI | 15 | 5 | 0 | 10 | 1 | 7 | 7 |
| ADT | 17 | 4 | 0 | 13 | 2 | 6 | 9 |
| **Total** | **109** | **45** | **5** | **59** | **12** | **47** | **50** |

Casos de uso: 40. Los escenarios de aceptación de cada regla están en el capítulo 5.

## 7.2 Validaciones y restricciones

### 7.2.1 Roles y permisos del módulo

NOVA Seguridad administra los usuarios, la identidad, los perfiles, los roles y los permisos, cada permiso como par interfaz y acción. SIGTASA Auditorías no crea usuarios ni perfiles y decide sobre qué registros se aplica cada permiso. Solo acceden usuarios de TASA. [DECISIÓN D-16]

#### Perfiles administrados por NOVA Seguridad

| Rol | Perfiles | Depende de la norma | Alcance sobre los registros |
|---|---|---|---|
| Propietario | Uno por norma | Sí | Todas las Unidades Operativas de su norma |
| Coordinador | Uno por norma | Sí | Todas las Unidades Operativas de su norma |
| Responsable Local | Uno por norma | Sí | Su Unidad Operativa en esa norma |
| Básico | SIGTASA_BASICO | No | Acceso general; los registros que tenga asignados |

Con las cuatro normas son 12 perfiles por norma y el perfil Básico. Cada perfil contiene un solo rol y un usuario puede tener varios. SIGTASA conserva en `config_perfiles_normas` la equivalencia entre el código de perfil, la norma y el tipo, y en la asociación compartida con Calidad las Unidades Operativas de cada usuario. Un perfil sin equivalencia no otorga alcance y genera un aviso. [DECISIÓN D-16] [DECISIÓN D-51] [Propuesta de Seguridad del 22/10/2026]

#### Responsabilidades funcionales asignadas por registro

No son perfiles ni roles de Seguridad: valen solo sobre el registro en el que la persona fue asignada y terminan cuando deja de estarlo. [DECISIÓN D-16] [DECISIÓN D-38] [DECISIÓN D-84]

| Responsabilidad | Registro | Quién asigna | Facultades por la asignación | Regla |
|---|---|---|---|---|
| Auditor Líder | Auditoría | Coordinador o Propietario | Plan, asistencia, informe, envíos y reapertura | RN-AU-PLA-01, RN-AU-PRO-24 |
| Auditor | Auditoría | Coordinador o Propietario | Participa y puede figurar en actividades; no elabora plan ni informe | RN-AU-PLA-05, RN-AU-PLA-06 |
| Observador | Auditoría | Coordinador o Propietario | Ninguna facultad operativa definida | RN-AU-PLA-02 |
| Responsable del hallazgo | Hallazgo | Coordinador o Propietario | Consulta de los hallazgos asignados | RN-AU-HAL-09, RN-AU-HAL-12 |
| Responsable del ACR | Expediente ACR | Se gestiona en el módulo ACR | Según el módulo ACR | RN-AU-HAL-16 |
| Responsable de Eficacia | Verificación | Coordinador o Propietario | Consulta y evaluación de la verificación asignada | RN-AU-EFI-03, RN-AU-EFI-04 |
| Evaluador de Auditor | Solicitud de evaluación | Auditor Líder al enviar el informe | Responder y finalizar sus solicitudes | RN-AU-PLA-15, RN-AU-ADT-09 |

#### Matriz funcionalidad y acción por rol

La matriz se expresa por funcionalidad porque las pantallas del diseño preliminar no están aprobadas (Anexo B, B-58); el par interfaz y acción de cada fila se configura en NOVA Seguridad. «Sí» vale solo en las normas del perfil. «No» indica que el perfil no otorga la acción, aunque la persona puede tenerla por una asignación de la última columna. «Por definir» no habilita la acción hasta que se valide. La propuesta de Seguridad solo completa la vista de SAC y deja Hallazgos y Auditorías «Por definir»; se cita sin añadir reglas propias. [DECISIÓN D-54]

| Funcionalidad y acción | Propietario | Coordinador | Responsable Local | Básico sin asignación | Por asignación |
|---|---|---|---|---|---|
| Consultar programas y auditorías | Sí | Sí | Por definir (B-74) | Por definir (B-74) | Por definir (B-74) |
| Registrar, corregir y finalizar el registro | Sí | Sí | No | No | No |
| Modificar o reprogramar una auditoría | Sí | Sí | No | No | No |
| Suspender y reanudar | Sí | Sí | No | No | No |
| Eliminar una auditoría | Sí | Sí | No | No | No |
| Reabrir una auditoría Finalizada | No | No | No | No | Auditor Líder |
| Consultar programas por evaluar y evaluar | Sí | No | No | No | No |
| Asignar y reasignar el equipo auditor | Sí | Sí | No | No | No |
| Consultar el plan | Sí | Sí | Por definir (B-74) | Por definir (B-74) | Auditor Líder |
| Elaborar, finalizar y enviar el plan | No | No | No | No | Auditor Líder |
| Cambiar las fechas de ejecución desde el plan | Sí | Sí | No | No | No |
| Consultar y descargar la asistencia | Sí | Sí | No | No | Auditor Líder |
| Registrar y corregir la asistencia | No | No | No | No | Auditor Líder |
| Elaborar, finalizar y enviar el informe | No | No | No | No | Auditor Líder |
| Consultar hallazgos | Sí | Sí | Sí, su Unidad Operativa (provisional, B-41) | Sin registros en su alcance | Responsable del hallazgo |
| Registrar y cargar hallazgos | Sí | Sí | No | No | No |
| Modificar y eliminar hallazgos | Sí (B-37) | Sí (B-37) | No | No | No |
| Asignar o reasignar el responsable del hallazgo | Sí | Sí | No | No | No |
| Asociar y retirar documentos del hallazgo | Por definir (B-31) | Por definir (B-31) | Por definir (B-31) | Por definir (B-31) | Por definir (B-31) |
| Consultar verificaciones de eficacia | Sí | Sí | Por definir (B-41) | Por definir (B-41) | Responsable de Eficacia |
| Asignar responsable y fecha de la verificación | Sí | Sí | No | No | No |
| Registrar y finalizar la evaluación de eficacia | Sí | Sí | No | No | Responsable de Eficacia |
| Consultar auditores e indicadores | Sí (B-47) | Sí (B-47) | No | No | No |
| Mantener ficha, habilitaciones, formación y experiencia | Sí (B-47) | Sí (B-47) | No | No | No |
| Inactivar y reactivar un auditor | Sí, ficha de una sola norma (B-47) | Sí, ficha de una sola norma (B-47) | No | No | No |
| Responder la evaluación de un auditor | No | No | No | No | Evaluador de Auditor |
| Consultar evaluaciones de auditores | Sí | Sí | No | No | Evaluador de Auditor |
| Enviar recordatorio manual de evaluación | Por definir (B-05) | Sí | No | No | No |

Inactivar o reactivar una ficha habilitada en varias normas permanece restringido hasta validar B-47. Falta confirmar que las pantallas donde actúan los asignados se habiliten con el rol Básico (Anexo B, B-74). Esta definición no bloquea la documentación, pero condiciona la implementación de los accesos afectados: no se implementan ni habilitan hasta validarla.

### 7.2.2 Visibilidad de datos por rol

La visibilidad se evalúa norma por norma según el tipo del usuario en cada una, y el resultado es la unión; si tiene dos tipos en la misma norma prevalece el de mayor alcance. [Propuesta de Seguridad del 22/10/2026] [DECISIÓN D-54]

| Dato | Propietario y Coordinador | Responsable Local | Asignado por registro |
|---|---|---|---|
| Programas y auditorías | Auditorías de sus normas | Por definir (B-74) | Por definir (B-74) |
| Plan, asistencia e informe | Los de sus normas; alcance del informe por definir (B-74) | Por definir (B-74) | Auditor Líder: los de sus auditorías |
| Hallazgos | Todos los de sus normas | Los de su Unidad Operativa en sus normas (provisional, B-41) | Responsable del hallazgo: los asignados |
| Verificaciones y evidencias de eficacia | Las de sus normas | Por definir (B-41) | Responsable de Eficacia: las asignadas |
| Fichas y habilitaciones de auditores | Gestión de sus normas; información de otras normas por definir (B-47) | No definida | No definida |
| Solicitudes y evaluaciones de auditores | Las de sus normas | No definida | Evaluador de Auditor: solo sus solicitudes |

En un programa compartido por varias normas no se exponen auditorías de normas no autorizadas; el evaluador, la fecha y el número de correcciones se muestran como datos del programa (Anexo B, B-67). El expediente ACR se consulta según el contrato y los permisos del módulo ACR.

### 7.2.3 Auditoría y convención de claves

- Las tablas propias registran creación y actualización, y los pares de autorización y eliminación donde aplican, con usuario de NOVA y marca de tiempo en UTC. Las fechas de negocio siguen la hora de Lima. [DECISIÓN D-25]
- Las eliminaciones permitidas son lógicas; los códigos y correlativos no se reutilizan.
- Se conservan sin sobrescribir las rondas de evaluación finalizadas, las reprogramaciones, las suspensiones, las participaciones en el equipo, las asignaciones de responsables y los documentos enviados.
- Los procesos automáticos registran como actor la cuenta de servicio. Las claves, los catálogos y los índices siguen los acuerdos del administrador de base de datos (`directrices/estandar-datos-nova.md`, sección 13).
- El detalle físico pertenece al capítulo 6, que se consolidará con la respuesta del administrador de base de datos a la propuesta del Modelo de Datos V5.

### 7.2.4 Validaciones por nivel

**Nivel de entidad**

- Campos obligatorios, formatos, límites de texto y de archivos de cada formulario.
- Coherencia de fechas y horas: el fin no es anterior al inicio y la evaluación de eficacia no tiene fecha futura.
- Unicidad: programa por especialidad y año, correlativo por norma y año, código de hallazgo, ficha por persona, verificación por expediente y versión.
- Un solo vigente: Auditor Líder por auditoría, responsable por hallazgo, Responsable de Eficacia por verificación y ronda de evaluación sin finalizar por auditoría.

**Nivel de dominio**

- Transiciones de estado solo por los hitos y las acciones definidas en el capítulo 4.
- Precondiciones de finalización de programa, evaluación, plan, informe, eficacia y evaluación de auditor.
- Restricciones de modificación y eliminación según la situación del registro.

**Nivel de sistema**

- Cada operación se valida en el servidor contra el permiso, la norma del registro, la Unidad Operativa cuando corresponde y la asignación vigente, aunque la pantalla ya haya filtrado el registro.
- Las operaciones repetidas no duplican efectos: presentación del programa, hallazgos generados o integrados, solicitudes de evaluación, verificaciones y conclusiones.
- Una falla de notificación no revierte la operación; el aviso se reintenta sin duplicarla.
- Una integración incompleta o no identificable queda pendiente de regularización, sin crear datos ficticios ni asociaciones por aproximación (Anexo B, B-54 y B-56).
