# Guía para producir un Documento Funcional Estructura NOVA

Versión 1.1 · 04/12/2026. Adaptada de la "Guía completa para producir un Documento Funcional Estructura NOVA con cualquier IA" (versión 1.0 del 30/10/2026), elaborada a partir del Documento Funcional de Vales Electrónicos, Módulo 01 – Recibir. Esta versión incorpora los acuerdos de trabajo del documento del módulo ACR; las diferencias con la versión 1.0 están marcadas como **Adaptación**.

Se aplica junto con `estandar-funcional-nova.md`, `estandar-datos-nova.md`, `estandar-ux-nova.md`, `lineamientos-tecnicos.md` y `directriz-revision.md`. "El analista" es el Analista Funcional que dirige el trabajo; "la IA" es el asistente que redacta.

---

## 1. Qué es el entregable y para quién

- **Nombre institucional:** "Documento Funcional Estructura – <Sistema> (Módulo NN – <Nombre>)". Es el documento que TASA usa para construir un sistema en la plataforma NOVA. La referencia de profundidad y estilo aprobada es el Módulo 01 – Recibir de Vales Electrónicos v1.4 (`referencias/`).
- **Lector principal:** un desarrollador fullstack que no participó del relevamiento. Todo debe ser entendible para él sin preguntar: literales exactos de pantalla, reglas con identificador, casos de uso paso a paso, criterios de aceptación, modelo de datos completo y requisitos no funcionales con valores.
- **Lector secundario:** el analista de QA, que convierte cada criterio en una prueba.
- **Quienes lo aprueban:** Owner del sistema, Líder Técnica, Arquitecto de software y Jefe de Aplicaciones. El administrador de base de datos certifica el modelo de datos. Sus nombres aparecen solo en la portada.
- **Qué es y qué no es:** describe cómo funcionará el sistema en NOVA. No es un manual de usuario, no lleva historias de usuario, no propone mejoras no aprobadas (van al backlog con identificador) y no rediseña la interfaz aprobada.
- **Vocabulario:** "reconstrucción" cuando se reemplaza un sistema existente; "construcción" cuando el módulo es nuevo (**Adaptación**: el módulo ACR es nuevo). "El sistema actual" para lo que se reemplaza. Roles con nombre de negocio, nunca el nombre técnico del rol.

## 2. Insumos y tratamiento de las fuentes

| Insumo | Para qué se usa | Si no existe |
|---|---|---|
| Plantilla de nueve capítulos (`estandar-funcional-nova.md`) y documento de Vales | Numeración, capítulos, estilo | Obligatorios |
| Diseños aprobados: prototipo HTML, mockups o láminas aprobadas por el Owner, con fecha | Única fuente de literales de pantalla, botones, filtros, mensajes y jerarquía de pantallas | Sin diseños aprobados no se redactan los capítulos 5 y 9; se pide la aprobación primero |
| Actas, bitácora o dossier de decisiones con identificador por decisión | Reglas de negocio con fuente | Se construye antes de empezar |
| Dossier técnico del sistema actual o del origen | Equivalente AS-IS, estados reales, contratos | Se declara la limitación |
| Modelo de autorización de Seguridad NOVA (`referencias/`) | Perfiles, roles, permisos, asignaciones | Obligatorio |
| Backlog del sistema | Alcance y fuera de alcance; citas BK-NN | Se arma desde las actas |
| Reglas vigentes del Arquitecto y del administrador de base de datos | Capítulos 6 y 8 | Se piden antes del capítulo 6 |

**Precedencia de fuentes (Adaptación).** La versión 1.0 fija la precedencia código verificado > pantalla de producción > acta firmada > documentación > presentación. Para módulos nuevos sin código ni producción, como ACR, ninguna fuente prevalece por sí sola: cuando dos fuentes se contradicen, la IA presenta las dos al analista y el analista decide. La decisión se registra en `modulos/<módulo>/decisiones.md`. Para reconstrucciones se mantiene la precedencia de la versión 1.0.

**Cifras con fecha.** Toda cifra lleva fecha de verificación y fuente. Lo que no tiene fuente se escribe como definición adoptada, se cita `[DEF. ANALISTA dd/mm/aaaa]` y se avisa en el chat; nunca se inventa.

**Convención de citas en los Markdown de trabajo:** `[HTML Vnn]`, `[BITÁCORA <id>]`, `[EVENTSTORMING #nn]`, `[ACTA N]`, `[DEF. ANALISTA dd/mm/aaaa]`, `[SEGURIDAD]`, `[ESTÁNDAR <nombre>]`, `[BACKLOG <id>]`, `[DECISIÓN <id>]`. Cada módulo define sus etiquetas en su Anexo C.

## 3. Partición en módulos

- **Un documento por módulo funcional.** El primer módulo es el dueño de lo compartido (glosario, mapa de contextos, convenciones, modelo de datos, requisitos transversales, anexos) y los siguientes lo referencian.
- **Criterio:** un módulo por proceso de negocio completo que el usuario reconoce y que tiene su propio ciclo de vida de la entidad principal. Lo transversal (notificaciones, seguridad, auditoría) es dominio compartido o contexto externo.
- **Primer paso:** la IA propone la partición con, por módulo, las pantallas que cubre, la entidad principal y su ciclo de vida y los contextos compartidos; espera el visto.
- **Identificadores por módulo:** `<S>` sigla del sistema y `<M>` sigla del módulo o del dominio.

| Elemento | Formato | Ejemplo Vales | Ejemplo ACR |
|---|---|---|---|
| Regla del dominio principal | `RN-<S>-<M>-NN` o `RN-<S>-NN` | RN-VE-R-03 | RN-ACR-05 |
| Regla de otro dominio | `RN-<S>-<DOM>-NN` | RN-VE-R-FE-02 | RN-ACR-SA-04 |
| Regla transversal | `RT-NN` | | RT-03 |
| Caso de uso | `CU-<S>-<M>-NN` | CU-VE-R-10 | CU-ACR-11 |
| Caso entre dominios | `CU-CD-<M>-NN` | CU-CD-R-04 | CU-CD-ACR-03 |
| Escenario de aceptación | `CA-<S>-<CU>-NN` | | CA-ACR-11-04 |
| Requisito no funcional | `RNF-<S>-NN` | RNF-VE-R-06 | RNF-ACR-14 |
| Parámetro operativo | `P-NN` | | P-07 |
| Backlog / mejora | `BK-NN` / `A-NN` | | BK-03 |
| Pantalla / diálogo | `Pnn` / `Mnn` | | P03 / M07 |
| Validación abierta | `B-NN` (Anexo B) | | B-04 |

Las variantes con letra (RN-VE-R-03b) solo para insertar sin renumerar; nunca se dejan huecos.

## 4. Estructura del documento

Todos los capítulos son obligatorios; si uno no aplica, se justifica. Cifras de Vales como referencia de profundidad, no como meta: 97 reglas, 29 eventos, 25 casos de uso, 9 cross-domain, 192 escenarios, 63 requisitos no funcionales, 17 tablas, 18 diagramas de flujo, 256 páginas.

- **Portada:** título, "Proyecto NOVA · TASA · Versión N.N · fecha", control de versiones, cuadro de aprobaciones. Único lugar con nombres de personas.
- **Capítulo 1 – Información general:** resumen ejecutivo (producto, propósito, objetivos, estrategia de construcción o reconstrucción), stakeholders por rol, alcance ("El alcance del módulo permite:") y fuera de alcance con identificador de backlog; problemática; usuarios objetivo (rol · qué hace · contexto); cobertura; volúmenes con fecha y fuente. Dos a cuatro páginas, prosa.
- **Capítulo 2 – Visión del dominio:** bounded contexts propios y externos con responsabilidad, entidades, objetos de valor, eventos publicados y consumidos, alcance; relaciones entre contextos; clasificación núcleo, soporte y genérico; reglas transversales; lenguaje ubicuo con fuente por término. El mapa se presenta primero en el chat.
- **Capítulo 3 – Dominios:** una sección por bounded context. Por entidad: tabla de atributos (Atributo · Tipo · Obligatorio · Origen del dato · Fuente) y los bloques fijos Identificadores, Relaciones, Invariantes (cada uno con su regla), Ciclo de vida (estados con código, recorrido numerado, tabla Paso · Desde · Hacia · Evento o condición · Regla, estados terminales, diagrama de estados de la entidad principal) y Operaciones clave. Objetos de valor. Reglas (ID · Regla · Tipo · Fuente · Estado; Tipo = Validación, Cálculo o Política; Estado = Firme o Nuevo NOVA). Eventos (Evento · Qué lo dispara · Consumidores · Consecuencia · Payload conceptual).
- **Capítulo 4 – Interacciones entre dominios:** casos CU-CD con dominios, disparador, secuencia numerada, datos intercambiados, reglas y diagrama de proceso en carriles; coordinación y orquestación (síncrono, asíncrono, reintentos con valores). Sin diagramas de secuencia. Cuando hay sistemas externos, una ficha de integración por sistema (**Adaptación**, ver sección 4.1).
- **Capítulo 5 – Casos de uso:** agrupados por dominio en "Casos de usuario" y "Casos de sistema"; convenciones transversales escritas una sola vez; por caso: identificador y nombre, actor, pantallas, reglas, precondiciones, flujo principal con literales exactos, flujos alternativos (FA) y de excepción (FE), postcondiciones, entidades involucradas. 5.2 un diagrama de flujo por caso con decisiones relevantes. 5.3 Definición de Done y escenarios por caso en tabla Escenario · Regla · Dado · Cuando · Entonces. Toda regla del capítulo 3 tiene al menos un escenario.
- **Capítulo 6 – Modelo de datos:** diagramas entidad-relación por dominio (pata de gallo; más de seis tablas, figuras a y b), diagrama de clases, diccionario por tabla (propósito, equivalente AS-IS o "nueva en NOVA", Campo · Tipo · PK · UK · NULL · Validaciones · Descripción, restricciones nombradas, índices, datos iniciales de catálogos) y vistas de consulta. Se sigue `estandar-datos-nova.md`.
- **Capítulo 7 – Reglas consolidadas y roles:** matriz de reglas (ID · Descripción · Entidades · Prioridad · Casos de uso) con pie de conteos reales; mapeo de roles y matriz pantalla y acción por rol; visibilidad de datos por rol; auditoría y convención de claves; validaciones a nivel de entidad, dominio y sistema.
- **Capítulo 8 – Requisitos no funcionales:** RNF agrupados por tema (rendimiento, concurrencia, disponibilidad, seguridad, auditoría, integraciones y reintentos, operación, usabilidad y accesibilidad, escalabilidad, archivos); tabla de parámetros operativos (parámetro · valor inicial · quién lo cambia · regla). Valores sin fuente: adoptados y listados en el Anexo B.
- **Capítulo 9 – Mockups:** inventario de pantallas y diálogos por rol con casos de uso, índice, especificación por pantalla (objetivo, actor, campos, acciones, condiciones de habilitación, estados vacíos), patrones responsive y archivos de referencia. Nunca se redibuja una pantalla aprobada; se insertan capturas del diseño aprobado.
- **Anexos:** A contratos o catálogo de servicios con su alcance; B validaciones abiertas y definiciones adoptadas; C convención de fuentes; D catálogo de mensajes al usuario (Literal · Tipo · Dónde · Regla).

### 4.1 Ficha de integración por sistema externo (Adaptación)

Para cada sistema que deriva o recibe información:

| Aspecto | Contenido |
|---|---|
| Gatillador | Qué situación del sistema genera el envío y qué queda fuera |
| Referencia | Identificador del caso en el sistema externo, con ejemplo ficticio |
| Datos que viajan | Campos del contrato y del contexto propio |
| Responsable | Si llega con responsable y quién lo resuelve |
| Niveles de revisión | Cuáles aplican a este sistema |
| Retorno | Qué recibe el sistema y qué hace con ello |
| Reglas propias que se conservan | Controles complementarios del sistema que no se homologan |
| Adaptación requerida | Qué debe construir o cambiar el sistema externo para integrarse |
| Pendientes | Puntos del Anexo B que lo afectan |

## 5. Entregables por módulo

**Durante la redacción:** las partes Markdown numeradas (`00_` a `13_`, con sufijos `a`, `b` para capítulos divididos) en `modulos/<módulo>/documento/` y un reporte breve en el chat con conteos, decisiones adoptadas, puntos abiertos y la parte siguiente.

**Artefactos de trabajo:** `modulos/<módulo>/decisiones.md`, `modulos/<módulo>/pendientes.md`, revisiones en `modulos/<módulo>/revisiones/`.

**Al cerrar una versión:** Word generado con `herramientas/generar_documento.py`, diagramas en `documento/diagramas/`, verificación con `herramientas/verificar_consistencia.py` sin problemas, revisión con la directriz y registro de decisiones actualizado.

## 6. Proceso paso a paso

Cada paso termina con una entrega y espera el visto.

0. **Preparación:** leer guía, estándares, diseños, decisiones y referencias; listar insumos; proponer partición e identificadores; preguntar solo lo que bloquea, una pregunta por mensaje.
1. **Capítulo 1.**
2. **Capítulo 2:** primero el mapa de contextos en el chat.
3. **Capítulo 3:** un dominio por mensaje, empezando por el principal; antes del ciclo de vida de la entidad principal, mostrar el diagrama de estados.
4. **Capítulo 4:** primero un diagrama de proceso de ejemplo; después todos los casos y las fichas de integración.
5. **Inventario de casos de uso** aprobado antes de redactar; luego un lote por mensaje con flujos, diagramas y escenarios.
6. **Capítulo 6:** confirmar las reglas del Arquitecto y del administrador de base de datos; primero un diagrama de ejemplo.
7. **Capítulos 7, 8 y 9**, uno por mensaje.
8. **Anexos.**
9. **Revisión de consistencia:** `verificar_consistencia.py` y cruce manual de reglas, casos, escenarios, estados, diccionario y roles.
10. **Revisión con la directriz** por un revisor independiente; guardar la tabla en `revisiones/`.
11. **Ensamblado:** `generar_documento.py`, revisión visual de diagramas y tablas.
12. **Revisiones externas y versiones:** cada observación se valida contra las fuentes, se responde punto por punto y se aplica como cambio numerado; nueva fila en el control de versiones.

**Adaptación:** cuando el analista lo pide, la IA puede redactar el documento completo en una sola entrega y aplicar después el ciclo de revisión (pasos 9 a 12) para cerrar las contradicciones por bloques.

## 7. Reglas duras

1. "Solo responde" significa no actuar. Se actúa solo con una orden explícita.
2. Confirmar antes de generar cuando el alcance no está claro; una pregunta corta por mensaje.
3. Todo cambio se avisa en el chat; las decisiones no se incrustan en silencio y se registran en `decisiones.md`.
4. Cero datos inventados. Lo que no tiene fuente es definición adoptada, citada y avisada.
5. Nada queda marcado como pendiente dentro del cuerpo: sin [PENDIENTE], [HIPÓTESIS], "por confirmar" ni "TBD". Lo abierto va al Anexo B con la definición adoptada mientras tanto.
6. Los diseños aprobados no se modifican; las mejoras van al backlog con identificador.
7. Estados de regla solo Firme o Nuevo NOVA; tipos solo Validación, Cálculo o Política.
8. Sin puntos suspensivos salvo en literales de pantalla; sin abreviaturas ("por ejemplo", no "p. ej."); sin nombres truncados; "Sí" con tilde.
9. Nombres de personas solo en la portada.
10. Datos de ejemplo ficticios y verosímiles; nunca datos reales de colaboradores ni de producción.
11. Error del servidor: "Error al procesar su solicitud. Intente nuevamente." salvo literal aprobado distinto.
12. Primero el texto y el Mermaid; el dibujo se genera desde el Mermaid con la herramienta; nunca se retoca un PNG a mano.
13. Un ejemplo aprobado antes de aplicar a todos los diagramas del mismo tipo.
14. Toda regla tiene al menos un caso de uso y un escenario, verificado por script.
15. Las fuentes de verdad son los Markdown; el Word se genera desde ellos y no se edita a mano.
16. Ediciones quirúrgicas: reemplazos con coincidencia única verificada, nunca reescrituras completas de una parte entregada.
17. Ninguna versión entregada se sobrescribe sin una fila nueva en el control de versiones.
18. Las reglas de datos del Arquitecto y del administrador de base de datos se aplican, no se discuten en el documento.
19. Las observaciones de terceros se validan contra las fuentes antes de aplicarlas.

## 8. Reglas de calidad

1. Cada regla se escribe para programarla y probarla sin preguntar; cada caso de uso puede ejecutarse como guion de prueba; cada parámetro tiene valor y dueño.
2. Por caso de uso se cubren vacíos, errores de validación con su literal, permisos, concurrencia, reintentos y límites.
3. Ciclo de vida numerado y cotejado entre texto, diagrama y tabla.
4. Prosa breve en el capítulo 1; tablas con columnas fijas en los capítulos 3, 5, 6, 7 y 8; párrafos de no más de seis líneas en secciones técnicas.
5. Un mismo botón, estado o mensaje se escribe igual en todo el documento y está en el Anexo D.
6. Toda cifra con fecha y fuente, como referencia y no como compromiso, salvo que el Owner la fije.
7. Equivalente AS-IS por tabla y por regla cuando existe.
8. Políticas estándar cuando el negocio no define (reintentos con espera creciente y tope, alerta ante fallo permanente), citadas y avisadas.
9. Comunicación con el analista en español, breve, con la conclusión primero y una recomendación clara con su porqué cuando se pide.

## 9. Diagramas

| Dónde | Tipo | Detalle |
|---|---|---|
| Estados de la entidad principal | Mermaid `stateDiagram-v2` | Flechas con evento o condición; estados con su código o su nombre visible, de forma consistente en todo el documento |
| Capítulo 4 procesos | Mermaid `flowchart` con `subgraph` por dominio (carriles) | Inicio, decisiones y fin visibles; sin diagramas de secuencia |
| 5.2 flujos por caso de uso | Mermaid `flowchart TD` | Decisiones con sus mensajes |
| 6.1 entidad-relación | Mermaid `erDiagram` en pata de gallo | Etiqueta con verbo y cardinalidad; más de seis tablas, figuras a y b |
| 6.2 clases | Mermaid `classDiagram` | Entidades del capítulo 3 |
| Capítulo 9 | Capturas del diseño aprobado | Nunca redibujadas |

Paleta NOVA: azul #184A7D, verde #76A040, celeste #58BBEA, superficie #F5F6F7. Revisión visual de cada imagen generada antes de entregar.

**Adaptación para ACR (D-72, D-73 y D-75).** Los procesos de los capítulos 4 y 5 usan BPMN 2.0, con roles y participantes identificados y la paleta de Bizagi Modeler como referencia. Las figuras entidad-relación se editan en diagrams.net, conservan la pata de gallo y la cardinalidad escrita, y muestran todos los atributos de cada tabla, incluida la auditoría aplicable. El mapa de contextos, los diagramas de estados y el de clases también se editan en diagrams.net y usan la misma paleta de referencia sin cambiar su notación. ACR no usa Mermaid para las figuras vigentes. Las fuentes editables se conservan junto a los PNG que enlaza el Markdown; el generador del Word incorpora los PNG sin modificar sus fuentes.

## 10. Definición de Done de una versión del documento

1. Partes en versión final, sin marcas de trabajo; `verificar_consistencia.py` sin problemas.
2. Cada regla con identificador, tipo, estado, fuente, al menos un caso de uso y un escenario; cada caso de uso con entidades; cada requisito no funcional con valor y dueño.
3. Conteos del capítulo 7 iguales a los reales.
4. Ciclo de vida cotejado entre texto, diagrama y tabla.
5. Diccionario y diagramas entidad-relación con las mismas tablas y relaciones.
6. Revisión con la directriz guardada en `revisiones/`, sin bloqueantes abiertos.
7. Anexo B con lo abierto y su definición adoptada; Anexo D con todos los literales.
8. Word regenerado y revisado visualmente; fila nueva en el control de versiones.

## 11. Lecciones aprendidas

- Los diagramas de secuencia no fueron claros para los aprobadores: usar procesos en carriles.
- La notación entidad-relación sin cardinalidad en texto no se entendía: pata de gallo con la cardinalidad también escrita.
- Dejar marcas [PENDIENTE] en el cuerpo obligó a un pulido largo al final: desde el inicio, definición adoptada más Anexo B.
- Una revisión externa encontró contradicciones entre reglas, casos de uso y tablas: la revisión de consistencia es obligatoria antes de ensamblar.
- Del módulo ACR: la directriz encontró contradicciones entre el contrato, la entidad y el diccionario; entre perfiles y permisos; y entre una regla de cálculo y sus escenarios. Al cambiar una regla, revisar siempre entidad, diccionario, casos de uso, escenarios, matriz y anexos en el mismo cambio.
- Del módulo ACR: sin fuentes instaladas, el renderizador de Mermaid falla en los diagramas de entidad-relación y de clases.
