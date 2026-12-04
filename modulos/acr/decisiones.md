# Registro de decisiones · Módulo ACR

Decisiones del analista funcional. Mandan sobre cualquier texto del documento hasta que se apliquen en todas las partes. Las fuentes contradictorias están detalladas en el Anexo B del documento.

| ID | Fecha | Tema | Decisión | Fuente que reemplaza o aclara | Partes afectadas |
|---|---|---|---|---|---|
| D-01 | 03/12/2026 | Sistemas de origen | Cuatro orígenes en esta versión: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO. SHO no es SIGTASA. | Prototipo V14 | 01, 02, 03c, 04 |
| D-02 | 03/12/2026 | Nivel de detalle | Conexión y retorno con cada origen a nivel funcional; protocolos y formatos los define Arquitectura | | 04, 10 |
| D-03 | 03/12/2026 | Fuente base | La Bitácora V14 es la base: lo de Línea base es regla; lo Pendiente y Socializado va al Anexo B; el Backlog queda fuera | | Todo el documento |
| D-04 | 03/12/2026 | Precedencia de fuentes | Ninguna fuente prevalece; las contradicciones las decide el analista | Guía de Vales §2 | Guía, Anexo B |
| D-05 | 03/12/2026 | Capítulo 9 | Inventario y especificación de pantallas del prototipo HTML, sin redibujarlas | | 09 |
| D-06 | 03/12/2026 | Cierre del ACR | El módulo cierra el ACR al llegar al 100 % con todas las revisiones del plan cumplidas; la verificación de eficacia continúa en el origen | Bitácora FL-06; Feasibility del módulo Q10 y Q30; EventStorming #09 | 03a RN-ACR-26, 03c RN-ACR-IO-10, 04, 05c, 11 B-01 |
| D-07 | 03/12/2026 | Plazo de elaboración | 7 días calendario desde el gatillado, parametrizable por origen; el primer día hábil es una meta referencial. Auditorías y Calidad (15 días, corte 17:00 en Calidad) por confirmar | Bitácora TR-04; Feasibility del módulo Q17 y Q18; prototipo | 03c RN-ACR-IO-07, 08 P-18, 11 B-02 |
| D-08 | 03/12/2026 | Aprobación del ACR | Aprueba quien asigna al responsable, con el perfil de Coordinador ACR del origen | Documento funcional de Calidad; Feasibility del módulo Q13 | 03a RN-ACR-24, 11 B-03 |
| D-09 | 03/12/2026 | SIGTASA SSOMA | Ruta indirecta por SIGTASA Auditorías con SIGTASA SSOMA como origen. La gestión directa sin evaluación de eficacia queda pendiente con el Owner del módulo de Incidentes y Accidentes | Bitácora SSO-02, SSO-03; Feasibility del módulo Q5 | 03c RN-ACR-IO-12, 04, 11 B-04 |
| D-10 | 03/12/2026 | Gatillador de SHO | Un Control de Alto Riesgo registrado en SHO | Bitácora SHO-06 | 04, 11 B-09 |
| D-11 | 03/12/2026 | Bloqueante 1 · Contrato | Ocho campos obligatorios: sistema, referencia, título, descripción, clasificación, unidad operativa, área y reportante. Contrato incompleto se rechaza con "Contrato incompleto: falta <campo>." | Anexo A frente a RN-ACR-IO-02 | 03a, 03c, 05a, 05d, 06b, 10, 13 |
| D-12 | 03/12/2026 | Bloqueante 2 · Responsable SHO | SHO envía el responsable resuelto por área; sin responsable, Pendiente de asignación. El módulo no guarda tabla de áreas | EventStorming #02 | 03c RN-ACR-IO-04, 04, 05a, 05d, 10 |
| D-13 | 03/12/2026 | Bloqueante 3 · Fecha de inicio | Obligatoria solo en SHO; en los demás orígenes se completa con la fecha de la primera carga de evidencia | Prototipo (obligatoria en todos) | 03a RN-ACR-16 y 22, 03b RN-ACR-SA-26, 05a, 05b, 05d, 06c, 07, 09 |
| D-14 | 03/12/2026 | Bloqueante 4 · Perfiles | Los perfiles se mantienen. Un usuario puede tener varios perfiles (Seguridad NOVA). El Responsable Local de Calidad y Auditorías es una persona con los perfiles Coordinador ACR y Coordinador evaluador Local | Documento funcional de Calidad | 03a RN-ACR-24 y 31, 02, 04, 05d, 07, 10, 11 B-03 |
| D-15 | 03/12/2026 | Bloqueante 5 · Revisión en SHO | Perfil Coordinador evaluador · Higiene Ocupacional; la revisión de evidencias es real y lo simulado es el vínculo con SHO | Bitácora SHO-04; prototipo | 03b RN-ACR-SA-07, 04, 05d, 07, 09, 11 B-08 |
| D-16 | 03/12/2026 | Bloqueante 6 · Adherencia | La acción exigible vencida y sin completar cuenta como no cumplida | Redacción previa de RN-ACR-SA-19 | 03b RN-ACR-SA-19, 05c, 05d |
| D-17 | 03/12/2026 | Bloqueante 7 · Indicadores | Los cuatro indicadores se calculan en la vista `vw_acr_indicadores_origen` y la exportación a Excel (17 columnas), sin pantalla nueva | Capítulo 1 frente a casos de uso | 01, 03b RN-ACR-SA-24 y 27, 05a, 05d, 06c, 07 |
| D-18 | 04/12/2026 | Repositorio | El documento se trabaja en este repositorio documental, sin AI-DLC; la copia en `LuisERG/acr` queda como antecedente | | Repositorio |
