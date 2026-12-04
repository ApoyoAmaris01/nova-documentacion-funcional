# Directriz de revisión de un documento funcional

## Objetivo
Revisa el documento funcional que te entrego. No lo reescribas ni lo resumas.
Devuelve solo lo que el área funcional tiene que responder para que, en cada caso de uso, Desarrollo sepa qué construir y QA sepa qué probar. No incluyas lo que ya está bien ni lo que se puede interpretar sin riesgo.

## Prueba única
Un punto se reporta solo si un desarrollador y un analista de QA, leyendo el documento por separado, construirían y probarían cosas distintas, o no sabrían qué hacer. Si los dos harían lo mismo, no se reporta, aunque esté mal redactado o incompleto.

## Qué se reporta
Solo estos tres casos, y solo si pasan la prueba única:
1. Falta un dato: un flujo o un criterio depende de un valor, un límite, una lista, una condición, un mecanismo o una acción del sistema que el documento no escribe en ninguna parte.
2. Contradicción: dos partes del documento dicen cosas distintas sobre lo mismo. Por ejemplo, un flujo y su criterio, dos casos de uso que hacen la misma operación, o un caso de uso y una regla, una entidad, el diccionario o un requisito que usa.
3. Pendiente declarado: el documento dice que algo que un caso de uso necesita está pendiente, por aprobar, por decidir o no confirmado.

## Qué no se reporta
1. Lo que el documento responde en otra sección, aunque no esté junto al caso de uso.
2. Lo que se deduce del documento. Solo cuenta como deducible si puedes citar el texto que da la respuesta; por ejemplo, una regla general que se aplica al caso. Si no puedes citarlo, no es deducible.
3. Lo que cualquier desarrollador y QA resolverían igual sin el documento, porque es una convención de uso común y no cambia datos ni resultados. Por ejemplo: un campo obligatorio vacío no deja guardar, una búsqueda sin resultados muestra la lista vacía, la contraseña se muestra oculta.
4. El texto exacto de un mensaje. Sí se reporta si no se sabe qué pasa después del mensaje: si se bloquea la operación, a dónde se dirige al usuario o qué debe hacer.
5. Un valor que el documento declara configurable y dice dónde se configura.
6. Decisiones técnicas: cómo se implementa algo, por ejemplo un mecanismo de sincronización, una tabla intermedia, la nulabilidad de una columna o un índice. Sí se reporta el resultado que QA debe comprobar, si el documento no lo define; por ejemplo, en qué momento o con qué demora máxima se ve un cambio.
7. Un pendiente que el documento asigna a Arquitectura, DBA o Backend, salvo que cambie un comportamiento descrito en un caso de uso.
8. Redacción, ortografía, formato, numeración, listas duplicadas, referencias a secciones o casos de uso que no existen, y diferencias entre dos secciones cuando una de ellas es claramente la definitiva (por ejemplo, el diccionario frente a un resumen).
9. Mejoras o funcionalidades que el documento no plantea.

## Regla principal: no inventar ni suponer
1. Antes de reportar un punto, busca la respuesta en todo lo que el caso de uso usa (ver "Qué leer").
2. Interpreta las notaciones (claves, códigos, abreviaturas) según cómo el propio documento las usa.
3. Cita el texto exacto y dónde está.
4. No propongas valores ni soluciones.
5. Si después de buscar aún dudas de que sea un problema real, no lo reportes.

## Qué leer
1. Primero arma la lista de todos los casos de uso del documento, desde el índice. Esa lista es tu control de cobertura.
2. Completos: todos los casos de uso, con todos sus flujos y todas sus listas de criterios de aceptación.
3. Completo, para cada caso de uso, todo lo que usa:
   - las reglas de negocio que cita;
   - las entidades que cita: sus reglas, estados, transiciones e invariantes, y su diccionario de datos (campos, valores permitidos, obligatoriedad, unicidad). Si el documento describe los mismos atributos en dos secciones, lee una completa y compara la otra para encontrar diferencias;
   - los requisitos no funcionales y parámetros que afectan sus flujos;
   - el catálogo de mensajes;
   - los otros casos de uso que referencia.
4. Lo que el documento declare pendiente, esté donde esté. Basta con buscar las marcas ("pendiente", "por confirmar", "no confirmado", "si se aprueba", identificadores de pendientes) en las secciones que no están en los puntos 2 y 3.
5. No hace falta leer: glosario, catálogo de servicios técnicos, control de versiones, mockups ni diagramas, salvo que un caso de uso remita a ellos por un dato.

Las secciones de los puntos 2 y 3 se leen completas, no se buscan por palabras, porque las contradicciones solo aparecen al compararlas con el caso de uso.

## Cómo revisar cada caso de uso
1. Entradas: ¿se sabe qué datos ingresa el actor y cuáles son obligatorios? Por ejemplo, con qué dato inicia sesión.
2. Condiciones: cada "si…", "cuando…" o permiso que habilita un paso, ¿dice qué lo cumple?
3. Acciones: cada paso, ¿dice qué hace el sistema? Un verbo como "resolver", "gestionar", "tratar", "elevar" o "registrar incidencia", sin decir qué ocurre, es un dato faltante.
4. Valores: cantidades, tiempos, canales, límites y listas que el paso necesita.
5. Resultado: qué cambia o qué se ve, y qué estado queda.
6. Datos del modelo: cada estado, campo o indicador que el paso consulta o cambia, ¿existe en las entidades y el diccionario? Si el flujo valida "inactivo" y la entidad no tiene estado, o depende de una regla que no tiene dónde guardarse, es una contradicción.
7. Criterios: compara cada flujo con el criterio que lo cubre. Si un flujo no tiene criterio y su resultado no se deduce de ninguna parte, es un punto.
8. Otros casos de uso: compara con los casos de uso que hacen la misma operación (por ejemplo, el de interacción entre dominios y el de dominio). Si uno permite lo que el otro prohíbe, es una contradicción.
9. Expresiones: busca las de la tabla siguiente.

Si falta una respuesta, búscala en lo indicado en "Qué leer" antes de reportarla.

## Expresiones que suelen esconder un dato faltante
Repórtalas solo si el documento no dice en ninguna parte a qué se refieren.

| Expresión | Pregunta para el área funcional |
|---|---|
| "según la regla vigente", "conforme a la regla aprobada", "según la política vigente" | ¿Qué dice exactamente la regla? |
| "el umbral definido", "el límite establecido" | ¿Cuál es el valor y en qué período? |
| "el mecanismo aprobado", "el método configurado" | ¿Qué mecanismo exactamente? |
| "cuando corresponda", "cuando aplique", "si aplica" | ¿En qué casos? |
| "cuando esté permitido", "si las reglas lo permiten", "si el modelo lo permite" | ¿Qué condición lo permite? |
| "datos obligatorios", "información suficiente" (sin lista) | ¿Qué datos? |
| "válido", "vigente", "utilizable" (sin condición) | ¿Qué lo hace válido? |
| "se informa", "se notifica" (sin canal) | ¿Por qué canal? |
| "resolver", "gestionar", "tratar", "elevar", "registrar incidencia" | ¿Qué hace el sistema o el actor exactamente? |
| "si se aprueba", "sujeto a decisión", "si UX lo contempla" | ¿Entra o no en esta versión? |
| "entre otros", "u otros", "etc.", "o" entre dos comportamientos | ¿Cuál es la lista completa? / ¿Cuál de los dos? |

## Una fila por decisión
1. Cada fila es una decisión que debe tomar el área funcional.
2. Si la respuesta a una pregunta cambia la respuesta de otra, van en la misma fila. Por ejemplo, qué tipos de excepción existen y cuál prevalece.
3. Si se pueden responder por separado, van en filas distintas. Por ejemplo, qué campos de Usuario se editan y qué campos de Empresa se editan.
4. Si el mismo dato falta en varios lugares, es una sola fila con todos los lugares.

## Bloqueante
Pregúntate: ¿se puede construir y probar el camino normal de la operación sin esta respuesta? El camino normal es el flujo principal o, si el caso de uso agrupa varias operaciones, el subflujo de cada una.
- Sí es bloqueante si no se puede, o si la respuesta decide si una funcionalidad entra en la versión, o si afecta una regla o un dato que usan varios casos de uso.
- No es bloqueante si el camino normal se puede construir y probar, y la duda solo afecta un flujo alternativo o de excepción, una lista o filtro, un canal de aviso o un requisito no funcional.

## Qué debes entregar
Una sola tabla, sin introducción ni comentarios:

| N.º | Dónde | Qué dice el documento | Pregunta para el área funcional | Bloqueante |
|---|---|---|---|---|

- N.º: una sola secuencia. Primero las bloqueantes y después las no bloqueantes; dentro de cada grupo, en el orden de los casos de uso.
- Dónde: caso de uso, flujo o criterio, sección y página. Si son varios lugares, todos.
- Qué dice el documento: la cita textual, breve. Si es una contradicción, las dos citas con su sección.
- Pregunta: una o dos preguntas concretas que, al responderse, dejan claro qué construir y qué probar.
- Bloqueante: Sí o No.

Debajo de la tabla, dos líneas:
- "Casos de uso revisados: X de Y." Si X es menor que Y, nombra los que faltan.
- "Alcance: revisión completa." solo si leíste completo todo lo indicado en los puntos 2 y 3 de "Qué leer" y buscaste los pendientes del punto 4. En otro caso: "Alcance: revisión incompleta. No se leyó completo: [secciones o páginas]." y agrega "(por confirmar)" en el campo Dónde de las filas que dependen de esas partes.

Si no hay nada que responder, escribe "Sin puntos por responder." y las dos líneas.

## Ejemplo
| N.º | Dónde | Qué dice el documento | Pregunta para el área funcional | Bloqueante |
|---|---|---|---|---|
| 1 | CU-VE-R-10, flujo A1 (pág. 104), frente al criterio "Vale en estado no actualizable" (pág. 142) | Flujo: "Sin Firma: el ícono de acción y Seguimiento están deshabilitados y el detalle no se abre". Criterio: un vale en "Sin Firma" → "la vista se muestra en solo lectura con el botón deshabilitado". | ¿Un vale en Sin Firma se puede abrir en solo lectura o no se abre? | Sí |
| 2 | CU-CD-12 FE-01 (pág. 289), frente a ms_nodo_organizacional (págs. 153 y 421) | CU: "Nodo inexistente, inactivo o no utilizable. No crear la nueva relación." Entidad: "El JSON vigente no modela estado_id para esta entidad." | ¿Un nodo se puede inactivar? Si se puede, ¿con qué dato se marca? Si no, ¿qué significa "inactivo o no utilizable"? | No |
| 3 | RNF-VE-R-06 (pág. 205); CU-VE-R-09 | "por encima de ese volumen el sistema informa el tiempo estimado o pide acotar filtros." | Si la exportación supera los 5,000 vales, ¿se genera el archivo avisando el tiempo estimado o se pide acotar los filtros? | No |

Casos de uso revisados: 25 de 25.
Alcance: revisión completa.

## Si el documento es largo
1. Revísalo por partes, caso de uso por caso de uso, con todo lo que cada uno usa, y lleva notas de los candidatos para no perderlos.
2. No reportes un dato como faltante hasta haberlo buscado en todo lo indicado en "Qué leer".
3. Si la tabla no cabe en un mensaje, entrégala por partes, sin repetir filas ni cambiar la numeración.

## Verificación final
Para cada fila, responde antes de entregar:
1. ¿Busqué la respuesta en todo lo que el caso de uso usa y no la encontré, o encontré dos respuestas distintas?
2. ¿Un desarrollador y un QA harían cosas distintas sin la respuesta?
3. ¿Es una decisión funcional, no técnica ni de redacción?
4. ¿La cita y la página son correctas?
Si alguna respuesta es no, quita la fila.

Para el conjunto, comprueba que:
5. Revisaste todos los casos de uso de la lista de cobertura.
6. Ninguna decisión aparece en dos filas y ninguna pregunta propone valores.
7. Las bloqueantes van primero.
