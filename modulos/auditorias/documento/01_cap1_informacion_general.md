# 1. Información general del proyecto

## 1.1 Resumen ejecutivo

### 1.1.1 Nombre del producto

SIGTASA Auditorías por Normas, módulo del ecosistema NOVA. Gestiona las auditorías de las normas BASC, ISO 9001, ISO 14001 e ISO 45001, desde su programación hasta la verificación de la eficacia de las acciones. [BITÁCORA 1.1] [DECISIÓN D-01]

### 1.1.2 Propósito y objetivos del negocio

El propósito es mejorar el control y la trazabilidad de las auditorías por norma. [BITÁCORA 1.1.2]

Objetivos del módulo:

- Generar el programa anual de auditorías por especialidad y conservar los programas de periodos anteriores.
- Registrar la aprobación u observación de cada auditoría programada.
- Planificar y ejecutar las auditorías internas, controlar la asistencia y emitir el informe.
- Registrar los hallazgos con su norma, tipo, fuente y procedencia, y hacer seguimiento de su tratamiento.
- Verificar y registrar la eficacia del plan de acción una vez concluida su ejecución y recibida la confirmación de su cierre desde el módulo ACR, cuando corresponda.
- Gestionar las fichas, habilitaciones y evaluaciones de desempeño de los auditores.

Estrategia: reconstrucción del sistema actual en NOVA. El análisis de causa raíz, el plan de acción, las acciones y sus evidencias pasan al módulo transversal ACR, y Auditorías consulta su estado y recibe el resultado. [DECISIÓN D-02] [DECISIÓN D-32]

### 1.1.3 Alcance

El alcance del módulo permite:

- Generar y modificar el programa anual de auditorías, con las especialidades CALIDAD (ISO 9001), SEFIS (BASC) y SSOMA (ISO 14001 e ISO 45001). [DECISIÓN D-01]
- Registrar auditorías internas y externas. La auditoría externa concluye en la evaluación y conserva el registro de sus hallazgos. [DECISIÓN D-39]
- Evaluar cada auditoría programada.
- Elaborar el plan de auditoría, registrar reuniones y asistencia, y emitir el informe.
- Registrar hallazgos de auditorías y de las demás fuentes habilitadas para cada norma, de forma individual o por carga masiva. [DECISIÓN D-41]
- Consultar el estado del análisis de causa raíz y de sus acciones, que administra el módulo ACR.
- Verificar la eficacia una sola vez por plan de acción y adjuntar su sustento. [DECISIÓN D-76]
- Gestionar y evaluar a los auditores, que son trabajadores de TASA. [DECISIÓN D-30]
- Guardar los documentos adjuntos en el Repositorio Digital. [DECISIÓN D-03]

### 1.1.4 Fuera de alcance

| Identificador | Tema fuera de alcance | Quién lo atiende | Fuente |
|---|---|---|---|
| BK-01 | Análisis de causa raíz, plan de acción, acciones, evidencias, revisiones de evidencias y reprogramaciones | Módulo ACR | [DECISIÓN D-02] [DECISIÓN D-32] |
| BK-02 | Indicadores y tableros de gestión | Datalake de TASA y herramientas de inteligencia de negocios | [DECISIÓN D-18] [DECISIÓN D-53] |
| BK-03 | Gestión de usuarios, perfiles y roles | NOVA Seguridad | [DECISIÓN D-16] |
| BK-04 | Mantenimiento de las tablas generales de la organización, como unidades operativas y ubicaciones físicas | Arquitectura | [DECISIÓN D-23] [DECISIÓN D-50] |
| BK-05 | Auditorías internas que gestiona la aplicación SIGTASA Auditorías Internas | Aplicación SIGTASA Auditorías Internas | [BITÁCORA 2.2] |

### 1.1.5 Stakeholders principales

| Rol | Interés en el módulo |
|---|---|
| Owner del proyecto | Responsable de negocio: decide el alcance y la prioridad y aprueba los entregables. |
| Propietarios de Norma y Coordinadores de Norma | Conducen el programa y el seguimiento de las auditorías de su norma. |
| Responsables locales | Atienden las auditorías y los hallazgos de su ámbito. |
| Auditores líderes y auditores | Planifican, ejecutan e informan las auditorías. |
| Seguridad Física | Participa en la revisión y aprobación de los requerimientos. |
| Líder Técnica, Arquitecto de software y Jefe de Aplicaciones | Aprueban la construcción del módulo. |
| Administrador de base de datos | Certifica el modelo de datos. |
| Equipo de desarrollo | Construye el módulo a partir de este documento. |

## 1.2 Contexto del negocio

### 1.2.1 Problemática que resuelve

Características del sistema actual que motivan la reconstrucción: [BITÁCORA 1.2.1]

- La creación manual del programa exige una intervención cada año.
- La aprobación del programa en bloque resulta ambigua.
- Es difícil relacionar un hallazgo con la auditoría que lo originó.
- La aprobación parcial de evidencias podía cerrar antes de tiempo el plan de acción.

En la primera revisión de la propuesta BASC, los usuarios señalaron además: [SESIÓN BASC 09/07/2026]

- El sistema actual opera con lentitud.
- La información de las interfaces está desorganizada.
- La navegación entre funcionalidades es compleja.
- Varios procesos existentes no funcionan correctamente.

### 1.2.2 Usuarios objetivo

| Rol | Qué hace | Contexto de uso |
|---|---|---|
| Propietario de Norma | Conduce el programa, las auditorías y los hallazgos de su norma | Oficina |
| Coordinador de Norma | Apoya la organización y el seguimiento de las auditorías de su norma | Oficina |
| Responsable Local | Consulta y atiende los hallazgos que le asignaron, y realiza las evaluaciones locales de evidencias en el módulo ACR | Unidad Operativa |
| Auditor Líder | Dirige la auditoría y emite el informe | Oficina y Unidad Operativa |
| Auditor | Participa en la auditoría según su asignación y los permisos que esta le habilita | Unidad Operativa |
| Responsable del ACR | Elabora el análisis y el plan de acción desde el módulo transversal ACR | Oficina |
| Evaluador de Auditor | Registra la evaluación de desempeño del auditor que le asignaron | Oficina y Unidad Operativa |
| Responsable de Eficacia | Registra la evaluación de eficacia del hallazgo que le asignaron. Puede ser un Auditor Líder o un Responsable del ACR expresamente designado | Oficina y Unidad Operativa |
| Usuario Básico | Accede a las consultas que su perfil habilita | Oficina y Unidad Operativa |

Propietario de Norma, Coordinador de Norma, Responsable Local y Básico son roles de NOVA Seguridad. Auditor Líder, Auditor, Responsable del ACR, Responsable de Eficacia y Evaluador de Auditor son asignaciones sobre cada registro, no perfiles permanentes. El Coordinador de Norma y el Propietario de Norma asignan al Responsable de Eficacia y también pueden realizar la evaluación. [DECISIÓN D-16] [DECISIÓN D-32] [DECISIÓN D-44] [DECISIÓN D-83] [DECISIÓN D-84]

### 1.2.3 Cobertura

- Normas: BASC, ISO 9001, ISO 14001 e ISO 45001. [DECISIÓN D-01]
- Unidades de negocio: entre ellas Pesca, Astillero y Harina y Aceite de Pescado. [BITÁCORA 2.2] [DECISIÓN D-33]
- Unidades Operativas: sedes, chatas y embarcaciones. [DECISIÓN D-09] [DECISIÓN D-21]

### 1.2.4 Volúmenes de referencia

Las fuentes revisadas al 22/12/2026 no registran volúmenes medidos de auditorías, hallazgos ni usuarios. Las cifras de capacidad del capítulo 8 se expresan como referencia de diseño.
