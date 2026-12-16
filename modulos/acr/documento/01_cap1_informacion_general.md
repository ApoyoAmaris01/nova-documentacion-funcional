# 1. Información general del proyecto

## 1.1 Resumen ejecutivo

### 1.1.1 Nombre del producto

Módulo ACR (Análisis de Causa Raíz) del ecosistema NOVA. Es un módulo transversal que centraliza la elaboración del análisis de causa raíz, la definición del plan de acción y el seguimiento de las acciones de los casos derivados por los sistemas de origen. [BITÁCORA TR-01]

### 1.1.2 Propósito y objetivos del negocio

Hasta ahora cada sistema de origen gestionaba sus observaciones y su análisis de causa raíz en su propio sistema. Los Responsables del ACR y los Responsables de acción debían ingresar a varios sistemas para ver la misma información. El módulo ACR ofrece un único lugar de gestión transversal del análisis y de su seguimiento. [ACR-IC Q1, Q2]

Objetivos del módulo:

- Recibir los casos derivados de los sistemas de origen sin pedir un alta manual.
- Guiar al Responsable del ACR en la elaboración del análisis (5W + 1H, mapa de causas, causas raíz, medidas para cero fallas) y del plan de acción.
- Permitir que el Coordinador ACR de cada origen apruebe o devuelva la propuesta.
- Dar seguimiento a la ejecución de las acciones, a la presentación de evidencias y a su revisión por los niveles que cada origen exige.
- Medir cuatro indicadores solo informativos, sin metas numéricas: ACR presentados en plazo, avance y adherencia de los planes, tiempo desde el gatillado hasta el cierre y porcentaje de acciones con evidencia aprobada. Se calculan en vistas de consulta y pueden reproducirse con la exportación a Excel en una sola hoja con 23 columnas, filtrable por enfoque y período de gatillado; el módulo no tiene una pantalla de indicadores consolidados. [ACR-IC Q3, Q10] [DEF. ANALISTA 03/12/2026 · Indicadores] [DEF. ANALISTA 16/12/2026 · D-84]
- Cerrar el expediente ACR cuando el plan llega al 100 % y comunicar el resultado al sistema de origen, que continúa con la verificación de eficacia en su propio sistema. [DEF. ANALISTA 03/12/2026 · Cierre del ACR]

Estrategia de construcción: el módulo ACR se construye primero. Los documentos de los sistemas de origen existentes no contemplan un módulo intermedio entre la gestión de ACR y el seguimiento de acciones; por ello primero se define este módulo y después se adaptan los sistemas de origen para derivar casos y recibir resultados en base a él. [DOC-FE Q3]

### Alcance del módulo

El alcance del módulo permite:

- Recibir casos derivados desde SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO mediante un contrato común, con o sin responsable asignado. [BITÁCORA TR-02, TR-03]
- Asignar y reasignar al Responsable del ACR.
- Elaborar el formato ACR: información general, 5W + 1H, mapa de causas con niveles de porqué, causas raíz, medidas para cero fallas, validación opcional de la causa raíz y documentación complementaria opcional. [BITÁCORA MC-01 a MC-05]
- Registrar el plan de acción con responsable, plazo de acción, tipo de acción, fechas de inicio y compromiso y, en SHO, tipo de control.
- Designar, por el Coordinador ACR de SIGTASA Calidad al aprobar el plan, un verificador y una fecha de eficacia para todo el plan, solo para SIGTASA Calidad. [BITÁCORA CAL-03; DEF. ANALISTA 04/12/2026]
- Aprobar o devolver la propuesta, y habilitar la ejecución al aprobar.
- Cargar, enviar, revisar, observar y subsanar evidencias por acción, con versionado.
- Revisar evidencias por los niveles de cada origen: Local y Corporativa para SIGTASA SSOMA, SIGTASA Calidad y SIGTASA Auditorías, e Higiene Ocupacional para SHO.
- Solicitar y evaluar la reprogramación de acciones con sustento, conservando la fecha original.
- Consultar el seguimiento: avance, adherencia, pendientes vencidas y retraso acumulado.
- Cerrar el expediente al completarse todas las acciones y retornar el resultado al sistema de origen.
- Consultar el historial, imprimir el formato ACR, exportar la bandeja a Excel y consultar notificaciones por perfil.

### Fuera de alcance

- Alta manual de observaciones sin ACR (BK-01). La observación de evidencias sí permanece en el alcance. [BITÁCORA BK-01, FL-03]
- Verificador distinto por acción (BK-02). La versión conserva un verificador por plan. [BITÁCORA BK-02, CAL-06]
- Integración directa de SIGTASA SSOMA con el módulo, sin pasar por SIGTASA Auditorías (BK-03). [BITÁCORA BK-03, SSO-03]
- Gestión independiente de controles SHO (BK-04). [BITÁCORA BK-04]
- Relaciones lógicas Y, O y Y/O entre causas del mapa (BK-05). [BITÁCORA BK-05, MC-06]
- Flujo adicional de participación de Excelencia Operacional (BK-06). [BITÁCORA BK-06]
- Nuevos gatilladores, retornos, pantallas, reportes y reglas particulares de los sistemas de origen (BK-07). [BITÁCORA BK-07]
- Evaluación de la eficacia dentro del módulo: se realiza en el sistema de origen después del cierre del ACR. [DEF. ANALISTA 03/12/2026 · Cierre del ACR]
- Autenticación, perfiles y permisos reales: en esta versión la seguridad se simula y los puntos de integración con Seguridad NOVA quedan definidos en el Anexo A. [ACR-IC Q9]
- Gestión de usuarios, perfiles y credenciales: pertenece a Seguridad NOVA.

### Stakeholders principales

| Rol | Interés en el módulo |
|---|---|
| Owner del módulo (jefe del área de Soluciones TI) | Decide el alcance y la prioridad del módulo. |
| Coordinadores ACR de cada sistema de origen | Influyen en el alcance; asignan, aprueban propuestas y evalúan reprogramaciones de su origen. |
| Responsables del ACR | Elaboran el análisis y el plan de acción. |
| Responsables de acción | Ejecutan las acciones y presentan evidencias. |
| Coordinadores evaluadores | Revisan las evidencias en el nivel que corresponde a su origen. |
| Líder Técnica y Arquitecto de software | Aprueban la construcción técnica del módulo. |
| Administrador de base de datos | Certifica el modelo de datos. |
| Equipo de desarrollo | Construye el módulo a partir de este documento. |
| Equipos de los sistemas de origen | Adaptan el origen para derivar casos y recibir resultados. |

## 1.2 Contexto del negocio

### 1.2.1 Problemática que resuelve

Características de la situación actual que motivan la construcción del módulo: [ACR-IC Q1, Q2]

- Cada sistema de origen gestiona su propio análisis de causa raíz, con formatos y pantallas distintas.
- Quien debe ver el estado de un ACR o ejecutar una acción debe ingresar a varios sistemas para ver lo mismo.
- No hay una vista única del avance de los planes ni de su adherencia a las fechas comprometidas.
- La metodología de análisis (formato ACR FTO-117 con 5W + 1H y 5 porqués) es rígida: una tabla lineal no representa causas que se bifurcan ni distintos niveles de profundidad. [BITÁCORA MC-01]

### 1.2.2 Usuarios objetivo

| Rol | Qué hace | Contexto de uso |
|---|---|---|
| Coordinador ACR de origen | Asigna el responsable, aprueba o devuelve la propuesta, evalúa reprogramaciones y consulta el avance de los casos de su origen | Oficina, con acceso a la bandeja de su origen |
| Coordinador ACR global | Consulta y exporta todos los casos de los orígenes | Oficina |
| Responsable del ACR | Elabora el análisis, el mapa de causas y el plan; envía la propuesta | Oficina; en SHO es el Líder de planta |
| Responsable de acción | Ejecuta la acción, carga, envía y subsana evidencias, solicita reprogramación | Planta y oficina |
| Coordinador evaluador | Revisa las evidencias en su nivel: Local, Corporativa o Higiene Ocupacional | Oficina |

Cobertura: los cuatro sistemas de origen de esta versión (SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO), con unidades operativas como Planta Callao y Planta Pisco en los datos de referencia del prototipo. [HTML V14]

Volúmenes de referencia: el prototipo V14 incluye 12 casos de referencia con fecha de corte 02/12/2026; no existe todavía una medición de volumen real del módulo. Las cifras de capacidad del capítulo 8 se expresan como referencia de diseño. [HTML V14]
