---
inclusion: always
---

# Lineamientos de análisis y documentación funcional — NOVA

Versión 1.0 | Referencia exclusiva: SIGTASA Calidad | 02/12/2026

## 1. Propósito y alcance

El agente debe elaborar documentación funcional que permita a Negocio, Desarrollo, UX/UI, QA y DBA comprender la misma solución. Utilizar la estructura y el nivel de trazabilidad del `SIGTASA_Calidad_Documento_Funcional_V1.docx` como referencia. Los procesos, roles, catálogos, reglas y pantallas de Calidad son ejemplos de método, no requisitos del nuevo aplicativo. Estos son lineamientos personales de trabajo, no una directriz corporativa nueva.

## 2. Lectura de insumos y tratamiento de incertidumbre

- Leer las fuentes reales del proyecto: compromiso de desarrollo, minutas/transcripciones, documentos, modelos, mockups, catálogos y matrices. Si existen versiones, identificar cuál fue validada y cuál es una propuesta.
- Contrastar reglas con los antecedentes; separar alcance confirmado, propuesta, backlog y pendiente. Las precisiones humanas explícitas del proyecto destino deben registrarse. No sustituir una definición ausente por una suposición.
- Preparar preguntas específicas sobre datos, actores, transiciones, criterios de aceptación, permisos, integraciones y casos límite. Formular preguntas cuando la respuesta pueda cambiar diseño o implementación. No volver a preguntar algo ya respaldado.
- Señalar qué bloquea cada pendiente y qué artefacto o decisión lo resuelve. No paralizar actividades independientes por un pendiente localizado.
- Antes de editar una entrega aprobada, listar modificaciones e impactos, obtener validación y preservar la versión base.
- No confundir una pantalla demostrativa, un registro de ejemplo o un valor hardcodeado con una regla oficial. No afirmar que una prueba, aprobación o integración ocurrió sin evidencia.

## 3. Estructura del documento funcional

Conservar los nueve capítulos de la referencia y el orden jerárquico. El formato final puede ser Markdown durante el trabajo con IA y Word cuando se requiera entrega formal.

| Capítulo | Contenido mínimo |
|---|---|
| 1. Información general del proyecto | Resumen ejecutivo, contexto del negocio, objetivo, alcance y exclusiones, actores y sistemas involucrados. |
| 2. Visión del dominio | Mapa de contextos y lenguaje ubicuo. |
| 3. Definición de dominios y entidades | Convenciones del modelo lógico, detalle por BC y recursos comunes. |
| 4. Interacciones entre dominios | Casos de uso entre dominios, dependencias, eventos e intercambios relevantes. |
| 5. Especificación funcional | Casos de uso por dominio, diagramas de flujo y criterios de aceptación por CU. |
| 6. Modelo de datos | DER por dominio y diccionario de datos; seguir `modelado-datos-nova.md`. |
| 7. Reglas de negocio consolidadas | Matriz de reglas y validaciones/constraints. |
| 8. Requisitos no funcionales | Requisitos por dominio y transversales, archivos, capacidad propuesta, métricas y condiciones de prueba cuando apliquen. |
| 9. Mockups y wireframes | Índice de pantallas, vistas por módulo, detalles complementarios y condiciones de controles. |

Agregar anexos y fuentes funcionales cuando sean necesarios. No introducir capítulos o requisitos ajenos solo para rellenar la plantilla.

## 4. Visión de dominio y lenguaje ubicuo

- Definir cada BC por sus responsabilidades y límites del negocio. Identificar entidades principales, operaciones, invariantes, estados y vínculos con otros contextos.
- Mantener un glosario coherente de términos. Si dos palabras tienen significado distinto, no tratarlas como sinónimos. Si una denominación de interfaz no coincide con el concepto funcional, explicitar la correspondencia.
- Separar actor de negocio, perfil de Seguridad y asignación específica sobre el objeto. Un actor puede desempeñar distintas funciones en diferentes registros.
- Identificar qué contexto produce un dato y cuál lo consume. Explicar qué evento habilita otra etapa, qué información transfiere y qué ocurre ante rechazo o reintento.
- No usar las fronteras del menú como única definición de BC. El modelo unificado y sus vistas deben conservar una única definición por entidad.

## 5. Casos de uso y flujos

Asignar identificadores estables a los casos de uso (por ejemplo, CU01, CU02), reglas (RN-<DOMINIO>-NN) y pantallas (P01, P02). Conservar referencias cuando se actualice la redacción. Los prefijos exactos se adaptan al proyecto destino; no copiar la numeración de Calidad.

Por cada caso de uso especificar:

| Elemento | Instrucción |
|---|---|
| Identificación | Código, nombre expresado como acción y BC responsable. |
| Propósito | Resultado de negocio esperado. |
| Actores y acceso | Quién inicia, quién interviene y cuál es su ámbito. |
| Precondiciones | Datos, estado, permisos y dependencias requeridos. |
| Flujo principal (FP) | Pasos numerados, diferenciando acción del usuario y respuesta del sistema. |
| Subflujo (SF) | Secuencia reutilizable o detalle de una operación. |
| Flujos alternativos (FA) | Variaciones válidas, retorno y resultado. |
| Flujos de excepción (FE) | Rechazos, errores, bloqueos, mensajes y conservación de datos. |
| Postcondiciones | Persistencia, estados, historial, notificaciones y operaciones habilitadas. |
| Reglas y pantallas | RN y pantallas relacionadas; usar identificadores trazables. |
| Pendientes | Decisiones abiertas, operación afectada y evidencia requerida. |

No limitar la especificación a la descripción del camino exitoso. Cubrir las acciones realmente aplicables: crear, consultar, modificar, eliminar, presentar, observar, subsanar, aprobar, suspender, reanudar, finalizar, enviar, reasignar y consultar historial. No exigir que todas existan en cada módulo.

Los diagramas deben representar las mismas transiciones que los casos de uso: inicio, actor, decisión, acción, retorno y fin. No usar un cambio visual como sustituto de la regla de persistencia. Identificar qué se guarda en preliminar, cuándo se confirma un cambio, qué se descarta al cancelar y qué queda bloqueado después de finalizar.

## 6. Reglas de negocio, estados y validaciones

- Redactar cada RN con condición, comportamiento, restricciones y efecto verificable. Evitar reglas vagas como «gestionar correctamente».
- Mantener la matriz de reglas consolidada y referenciar las RN desde los CU y criterios de aceptación. Evitar duplicar una regla con interpretaciones diferentes.
- Para cada estado indicar objeto/ámbito, significado, transición de entrada, transición de salida, actor y efecto sobre acciones, plazos y avisos. Separar estado técnico de estados de flujo y de evaluación.
- Especificar obligatoriedad, cardinalidad, rangos, unicidad, dependencia entre campos y consistencia temporal. Separar validación al crear, guardar borrador, presentar o finalizar.
- Diferenciar reglas aplicadas por UI, backend y base de datos. El backend debe proteger las restricciones de acceso y negocio aunque se invoque una operación sin pasar por la interfaz.
- Documentar mensajes de validación, cuándo aparecen y qué datos deben conservarse. Evitar usar el mensaje como única definición de una regla.
- Distinguir la lógica de alertas, recordatorios, destinatarios y tareas. Definir disparador, condición de término, reintento, tratamiento de fallos y restricciones por ámbito cuando aplique.
- No inventar cálculos, plazos, estados, datos iniciales ni reglas de retorno. Registrar las fórmulas y condiciones solo cuando estén respaldadas o marcadas como propuesta pendiente.

## 7. Criterios de aceptación y cobertura QA

El documento de Calidad usa criterios por CU vinculados a pasos FP/SF/FA/FE y RN. Mantener esa relación. Cada criterio debe ser observable y comprobable mediante una prueba.

Formato recomendado (adaptado de Calidad):

```text
CA-<CU>-<NN> [FP-01; RN-<DOMINIO>-01]
Dado <actor, permiso, datos y estado inicial>,
cuando <acción concreta>,
entonces <resultado observable, estado o rechazo esperado>.
Mensaje: <texto validado, si corresponde>.
```

Ejemplo metodológico basado en CU01 de Calidad: cuando se solicita nuevamente la generación de un programa que ya existe, se conserva un único programa y sus auditorías. No trasladar esa regla al nuevo proyecto salvo que exista una necesidad equivalente.

Incluir casos positivos, negativos y límites: falta de datos, permisos insuficientes, ámbito incorrecto, intentos duplicados, cambio de estado no permitido, cancelación y conservación de información. Si hay integraciones, cubrir rechazo o fallo del canal y comportamiento definido ante reintentos. No asumir condiciones no descritas.

Mantener una tabla de cobertura por CU con flujo, RN y CA correspondientes. Para considerar concluida la especificación, cada criterio debe estar asociado a una regla o flujo respaldado. Para considerar concluida la implementación, registrar evidencia de las pruebas ejecutadas y pendientes; no declarar conformidad a partir del diseño solamente.

## 8. Seguridad y accesos

- Identificar los perfiles efectivos de Seguridad y las capacidades por interfaz/operación. Diferenciar acceso general, alcance organizacional y asignación sobre el registro.
- Especificar controles sobre consulta, modificación, enlaces directos, notificaciones y operaciones. No basta ocultar un botón para restringir el acceso.
- No crear una gestión de perfiles paralela cuando la responsabilidad pertenece a Seguridad. Documentar dependencias del contrato, no asumir endpoints o credenciales.
- Incluir criterios de aceptación para usuarios sin capacidad o fuera del ámbito, conservando datos y evitando exposición de información.
- Los perfiles de prueba de un mockup son ilustrativos; no equivalen a un permiso corporativo aprobado.

## 9. Requisitos no funcionales

Describir requisitos por BC y transversales: seguridad, integridad, trazabilidad, disponibilidad, rendimiento, archivos, accesibilidad o experiencia de uso, según necesidad demostrada. Indicar métricas, volumen, condición de prueba y responsable de validación cuando estén disponibles. Una capacidad de archivos propuesta no constituye un límite confirmado. Los formatos, tamaños, tiempos de respuesta, servicios y políticas pendientes deben quedar expresamente identificados; no inventar cifras para completar el capítulo.

## 10. Mockups y especificación de interfaces

El capítulo 9 de Calidad organiza pantallas por módulo, enlaza cada una con sus CU y presenta detalles complementarios y condiciones de controles. Aplicar esa metodología a todas las vistas relevantes.

- Construir un índice con ID de pantalla, nombre, módulo y casos de uso. Incluir vistas principales, modales, pestañas, vistas de consulta, confirmaciones, validaciones y escenarios alternativos relevantes.
- Reutilizar el estilo NOVA aprobado en el proyecto destino: navegación, filtros, grillas, formularios, modales, iconografía, estados, acciones principales y mensajes. No imponer mejoras estéticas que modifiquen un acuerdo funcional.
- Por pantalla indicar objetivo, actor, condiciones de acceso, campos, origen de datos, tipo, obligatoriedad, edición/consulta, acciones, habilitación y resultado. Incluir filtros, paginación y estado vacío cuando apliquen.
- Documentar los estados de lectura y edición, los efectos de guardar y cerrar, y las restricciones según estado. No dejar una acción habilitada que contradiga la regla del CU.
- Mantener mockups interactivos acumulativos cuando sirvan para verificar el flujo. Datos y servicios simulados deben identificarse; no afirmar que guardan en una base real, envían correos o integran Seguridad si no lo hacen.
- Capturar las pantallas revisadas en su totalidad, con legibilidad suficiente y correspondencia con el documento. No omitir modales por estar dentro de una misma página HTML.
- Antes de entregar, probar las operaciones principales y excepciones descritas, incluyendo retorno por observación si aplica, y registrar qué no se pudo verificar.

## 11. Redacción y presentación

- Escribir en español profesional, preciso y verificable. Preferir sujeto + acción + condición + resultado. Evitar lenguaje ambiguo, expresiones coloquiales, referencias internas de chat y explicaciones innecesarias del proceso de elaboración.
- Utilizar encabezados jerárquicos, tablas legibles, numeración estable, referencias cruzadas y títulos descriptivos. El índice debe corresponder a la estructura real; en Word, utilizar estilos de título e índice actualizable.
- Consolidar las reglas compartidas y referenciar el detalle en lugar de repetir textos inconsistentes. Mantener la trazabilidad sin exponer versiones intermedias irrelevantes en la especificación final.
- Diferenciar el contenido final del documento de la bitácora de cambios y de las propuestas. Conservar fuentes y control de versión por separado cuando corresponda.
- Alinear documentación, DER, DBML, flujos y mockups. No cambiar uno sin comprobar los efectos sobre los demás.

## 12. Aplicación en AI-DLC (adaptación de trabajo, no regla de Calidad)

Las siguientes pautas complementan el workflow AI-DLC instalado; no sustituyen sus fases, planes ni mecanismos de aprobación.

**Inception:** revisar insumos y alcance existente; identificar requisitos y dudas; delimitar BC, actores e interacciones; proponer historias/unidades según necesidad y obtener las validaciones correspondientes. Mantener decisiones y pendientes explícitos. No comenzar la construcción de una funcionalidad cuya definición esté bloqueada.

**Construction:** desarrollar el diseño funcional de cada unidad aprobada, reglas, modelos, flujos, interfaces y criterios de aceptación. Contrastar la implementación con dichos artefactos, generar pruebas de escenarios positivos/negativos y presentar evidencia al equipo. No ampliar alcance ni modificar contratos sin decisión humana.

**Operations:** conservar especificación, modelo y evidencia de cambios; identificar dependencias de seguridad, datos, archivos y comunicaciones; preparar documentación de entrega y condiciones de aceptación. No asumir permisos de despliegue ni aprobación de producción.

## 13. Checklist de entrega

- [ ] Alcance y exclusiones sustentados; pendientes con impacto identificado.
- [ ] Nueve capítulos completos o justificación de no aplicabilidad.
- [ ] BC y lenguaje ubicuo coherentes, interacciones explícitas.
- [ ] CU con actores, precondiciones, FP/SF/FA/FE, postcondiciones y RN trazables.
- [ ] Estados y permisos definidos; validaciones y mensajes coherentes.
- [ ] CA observables y cobertura de flujos; pruebas y limitaciones registradas.
- [ ] Modelo de datos equivalente al diccionario y requisitos.
- [ ] Requisitos no funcionales verificables o pendientes identificados.
- [ ] Todas las pantallas/modales relevantes incluidos, con controles y condiciones.
- [ ] Redacción, índice, numeración y referencias revisados.
- [ ] Cambios de alcance, supuestos y decisiones humanas trazables; entrega revisada antes de declararla final.
