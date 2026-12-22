---
title: Documento Funcional Estructura
subtitle: Módulo ACR – Análisis de Causa Raíz
date: Proyecto NOVA · TASA · Versión 1.0 · Actualización del 22 de diciembre de 2026
---

**Control de versiones**

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0 | 17/12/2026 | Analista Funcional | Entrega para revisión técnica. Incorpora las precisiones posteriores a la revisión interna 0.3.2. |
| 1.0 | 22/12/2026 | Analista Funcional | Actualización documental con el modelo lógico ACR Versión 3, aprobado por el administrador de base de datos. Conserva el alcance funcional y registra las consideraciones de desarrollo en el Anexo B. |

**Cambios respecto de la revisión interna 0.3.2**

| Tema | Revisión 0.3.2 | Entrega 1.0 |
|---|---|---|
| Unidad operativa | Se recibe y conserva el nombre informado por el origen. | Se recibe el identificador obligatorio del maestro compartido, se rechaza el identificador inexistente y se conserva el nombre al registrar el expediente. |
| Repositorio Digital | La sección 8.4 incluye la ficha de intercambio. | La sección 8.4 referencia la ficha transversal y conserva las reglas propias de ACR. |
| Hallazgos de Auditorías | B-12 incluye No Conformidad Crítica y Seria. | B-12 las excluye para BASC, ISO 9001 e ISO 45001 de Auditorías, sin cambiar el contrato de Calidad. |
| Evidencias y otros maestros | La fecha de inicio solo se registra al confirmar íntegramente la primera carga exitosa. | Se mantiene la fecha de inicio y no se agrega el retiro de evidencias ni nuevas referencias a otros maestros. |

[[INDICE_WORD]]

**Modelo lógico ACR · Versión 3.** El administrador de base de datos aprobó el modelo el 22/12/2026. El capítulo 6 documenta ese diseño, incluidos los ajustes de integridad de D-104 a D-107. Esta aprobación no acredita el despliegue del esquema ni la homologación de las integraciones con los sistemas de origen.
