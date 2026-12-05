# Instrucciones para agentes de IA · Repositorio de documentación funcional NOVA

Este archivo es la fuente única de instrucciones para cualquier asistente de IA que trabaje en este repositorio (Codex con modelos GPT, GitHub Copilot con modelos de Claude como Opus o Sonnet, Claude Code u otros). Léelo completo antes de actuar. `CLAUDE.md` y `.github/copilot-instructions.md` solo apuntan aquí.

## 1. Qué es este repositorio

Es un repositorio solo documental. Contiene los Documentos Funcionales Estructura de los módulos de NOVA (TASA). No contiene código de aplicación y no se usa AI-DLC. Todo trabajo produce o revisa documentos funcionales en `modulos/<módulo>/`.

El módulo en curso es ACR, Análisis de Causa Raíz transversal, en `modulos/acr/`. La meta es un documento con la calidad y el detalle del documento de Vales (`referencias/`), pero aplicando las directrices y lineamientos vigentes, que son posteriores a Vales.

La persona que dirige el trabajo es el Analista Funcional. Tú redactas y revisas; él decide. Responde siempre en español.

## 2. Estructura

| Ruta | Qué contiene |
|---|---|
| `directrices/` | Guía del documento, estándares funcional, de datos y de UX, lineamientos técnicos y directriz de revisión |
| `referencias/` | PDF aprobados: Vales (profundidad y estilo) y Seguridad NOVA (modelo de autorización). Se leen con `pypdf` |
| `modulos/<módulo>/documento/` | Partes Markdown numeradas (`00_` a `13_`, con sufijos `a`, `b`, `c`, `d`). Son la fuente de verdad |
| `modulos/<módulo>/documento/diagramas/` | `.mmd` de Mermaid y sus `.png` generados |
| `modulos/<módulo>/fuentes/` | Prototipo HTML, bitácora y EventStorming. No se modifican |
| `modulos/<módulo>/decisiones.md` | Registro de decisiones del analista (D-nn) |
| `modulos/<módulo>/pendientes.md` | Pendientes, puntos abiertos y dónde se retomó |
| `modulos/<módulo>/revisiones/` | Tablas de revisión con la directriz |
| `herramientas/` | `generar_documento.py` (Word y diagramas) y `verificar_consistencia.py` |
| `modulos/_plantilla/` | Estructura para un módulo nuevo |

El Word (`.docx`) se regenera y no se edita a mano.

## 3. Lectura obligatoria antes de redactar o revisar

1. `directrices/guia-documento-funcional.md` completa: nueve capítulos, identificadores, reglas duras y Definición de Done.
2. `directrices/estandar-funcional-nova.md`, `directrices/estandar-datos-nova.md`, `directrices/estandar-ux-nova.md` y `directrices/lineamientos-tecnicos.md` según el capítulo.
3. `modulos/<módulo>/decisiones.md` y `modulos/<módulo>/pendientes.md`: no vuelvas a preguntar lo ya decidido.
4. Para revisar: `directrices/directriz-revision.md`, sin desviaciones.
5. Para el estilo y la profundidad: el documento de Vales en `referencias/`.

Los capítulos 3, 4, 6, 7 y 8 y los anexos de contratos deben cumplir `directrices/lineamientos-tecnicos.md` y `directrices/estandar-datos-nova.md`. La sección 13 del estándar de datos recoge los acuerdos del administrador de base de datos (DBA) del 04/12/2026 y prevalece sobre las secciones anteriores si hay diferencia: esquema por módulo, claves foráneas en singular sin prefijo (`expediente_id`), usuario y auditoría en `bigint`, fechas en UTC, tipo de clave por volumen, `check` o catálogo `cat_` según la regla, índice en toda clave foránea, cuenta de servicio como actor de procesos automáticos.

## 4. Cómo trabajar con el analista

- Responde breve y con la conclusión primero.
- "Solo responde" significa no modificar archivos. Actúa solo con una orden explícita.
- Haz una pregunta por mensaje cuando algo bloquea. Presenta siempre una recomendación con su porqué. Si las fuentes se contradicen, muestra las dos versiones y recomienda una.
- Para cada punto: cita lo que dice el documento, lo que hace el prototipo (`fuentes/Modulo_ACR_V14_Release_Final.html`), qué pasaría sin respuesta, la recomendación y la pregunta de confirmación.
- Cuando el analista confirma, aplica la decisión en todas las partes afectadas en el mismo cambio: regla, entidad, diccionario, casos de uso, escenarios, matriz del capítulo 7, anexos y diagramas.
- Toda decisión se registra en `decisiones.md` con fecha y número (D-nn) y las partes afectadas.
- Avisa en el chat cada cambio hecho.
- Si el analista trae un documento de precisiones, aplícalo completo. Si contradice una decisión anterior, di cuáles quedan cambiadas y confirma solo lo que cambia el alcance.
- Permisos: las operaciones rutinarias (leer, editar partes Markdown, correr las herramientas, hacer commit y push a `main`) se hacen sin pedir confirmación. Pregunta solo por decisiones funcionales y por acciones destructivas o irreversibles. No uses `git push --force`, `git reset --hard` ni borres datos.

## 5. Reglas de redacción

- Cero datos inventados. Lo que no tiene fuente es una definición adoptada, citada `[DEF. ANALISTA dd/mm/aaaa]` y listada en el Anexo B con quién la valida.
- Nada pendiente dentro del cuerpo: lo abierto va al Anexo B con la definición adoptada.
- Los literales de pantalla, estados y mensajes son los del diseño aprobado y todos van en el Anexo D. Si adoptas un literal nuevo, márcalo como adoptado.
- Sin puntos suspensivos, sin abreviaturas y sin nombres de personas fuera de la portada.
- Los datos de ejemplo son ficticios.
- Un valor fijo del prototipo no es una regla oficial salvo que una fuente lo confirme. Las funciones solo de demostración se marcan fuera de la funcionalidad de producción.
- Ediciones quirúrgicas sobre las partes Markdown, con reemplazos de coincidencia única verificada. No reescribas una parte entregada.
- Seguridad: la autorización sigue el modelo de Seguridad NOVA (usuario, perfil vigente, rol, permiso, interfaz y acción), la separación de funciones se escribe por persona y cada operación se valida en el servidor.
- Fechas: marcas de tiempo en UTC y plazos en la hora de Lima con corte diario explícito.

## 6. Comandos

```bash
python3 herramientas/verificar_consistencia.py acr        # debe terminar con "Sin problemas de consistencia."
python3 herramientas/generar_documento.py acr             # regenera diagramas y el Word
```

La instalación de las herramientas (Python, Pandoc, Mermaid) está en `herramientas/INSTALACION.md`.

El verificador comprueba que cada regla tenga caso de uso, escenario y matriz. No detecta identificadores de escenario repetidos. Después de agregar escenarios, corre esta comprobación y corrige cualquier duplicado:

```bash
python3 - <<'EOF'
import re,collections
ids=collections.Counter()
for l in open('modulos/acr/documento/05d_cap5_criterios_aceptacion.md',encoding='utf-8'):
    m=re.match(r'\| (CA-ACR-[0-9-]+) \|',l)
    if m: ids[m.group(1)]+=1
print("duplicados:",[k for k,v in ids.items() if v>1],"total",len(ids))
EOF
```

## 7. Método de cambio que funcionó

1. Haz una copia de respaldo de `modulos/<módulo>` fuera del repositorio antes de un cambio grande.
2. Escribe un script de Python con reemplazos exactos que verifiquen que la coincidencia es única (`assert s.count(a)==1`). Si una coincidencia falla, el script se detiene sin dejar el cambio a medias: reaplica solo lo que faltó.
3. Corre `verificar_consistencia.py` y la comprobación de duplicados.
4. Busca restos de la regla anterior con `grep` en todas las partes (a menudo quedan en diagramas, anexos y escenarios).
5. Actualiza `decisiones.md`, `pendientes.md`, la tabla de la revisión (marca "RESUELTO") y el conteo del `README.md` del módulo.
6. Regenera el Word y haz un commit en español que diga qué cambió y en qué módulo. Haz push a `main`.

Registros que acompañan a cada cambio: decisión en `decisiones.md` (D-nn), definición adoptada en el Anexo B (B-nn), literal nuevo en el Anexo D, escenarios en `05d`, fila en la matriz del capítulo 7.

## 8. Cómo se revisa un documento

La revisión la hace un revisor independiente que no redactó el documento: una sesión o un agente nuevo, con la directriz y la lista de partes, sin el historial de la redacción y sin modificar archivos. Lee completas todas las partes numeradas de `modulos/<módulo>/documento/`, aplica `directrices/directriz-revision.md` y devuelve una sola tabla. No debe leer `decisiones.md`, `pendientes.md` ni las revisiones anteriores.

Para un documento largo, divide la cobertura por casos de uso y consolida las tablas sin repetir filas. Lo resuelto por una definición adoptada del cuerpo o del Anexo B no es un hallazgo. La tabla se guarda en `modulos/<módulo>/revisiones/revision-directriz-v<versión>.md`.

Los puntos bloqueantes se validan con el analista uno a uno. Los no bloqueantes se agrupan por tema. Cada punto resuelto se marca "RESUELTO" en la tabla y su decisión va a `decisiones.md`. Antes de entregar una versión, corre además `verificar_consistencia.py`.

## 9. Estado del módulo ACR (04/12/2026)

- Documento V0.1, en revisión. 81 reglas, 22 casos de uso, 6 casos entre dominios y 319 escenarios.
- Modelo de datos: 34 tablas en el esquema `acr`, alineadas al estándar del DBA. Falta la certificación del DBA.
- Cuatro orígenes: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO. SIGTASA SSOMA llega por SIGTASA Auditorías y es el origen funcional de sus expedientes. La integración directa de SSOMA con el módulo es backlog (BK-03) y el analista consulta con el Owner si pasa a decisión tomada.
- Revisión V0.1: 7 bloqueantes y 19 no bloqueantes resueltos (decisiones D-11 a D-17 y D-21 a D-43).
- Revisión V0.2 hecha el 04/12/2026: 28 puntos en `modulos/acr/revisiones/revision-directriz-v0.2.md`. Hay 4 bloqueantes y 24 no bloqueantes. Se corrigieron 3 (D-44, B-43) y quedan 25 por decidir. Su estado está en `modulos/acr/pendientes.md`, sección "Puntos de la revisión V0.2".

### Siguientes pasos, en orden

1. Resolver los 4 puntos bloqueantes de la V0.2, uno a uno con el analista: identificación del responsable en el contrato, quién aprueba con varios Coordinadores ACR, dónde se obtienen los indicadores por origen y la consulta y el retorno de SIGTASA SSOMA.
2. Resolver los 21 no bloqueantes restantes de la V0.2, agrupados por tema.
3. Repetir la revisión independiente sobre el documento corregido, hasta que no queden bloqueantes ni no bloqueantes.
4. Pendientes de prioridad alta (`pendientes.md`): PA-01 guía de adaptación por origen, PA-02 contrato de integración cerrado campo por campo, PA-03 validación con los dueños de cada origen.
5. Mejoras de profundidad respecto a Vales (PM-01 a PM-05) y cierre de versión (PB-01 a PB-04).

### Dependencias de terceros, ya registradas en el Anexo B

- Administrador de base de datos: esquema `acr`, volúmenes y tipos de clave (B-29, B-30, B-34, B-35).
- Seguridad: cuentas de servicio y cifrado de datos sensibles (B-31, B-33).
- SIGTASA Calidad: campo que hace de título del hallazgo y homologación del contrato (B-41, B-43).
- Owner de Incidentes y Accidentes y SIGTASA Auditorías: contrato de SSOMA y clasificación del hallazgo (B-37, B-39, B-40).
- Líder Técnica y Arquitecto: límites de archivos y parámetros del capítulo 8 (B-16, B-42).

## 10. Cómo arrancar una sesión

Pega esto al inicio de una sesión nueva:

> Lee `AGENTS.md` completo, luego `modulos/acr/decisiones.md` y la sección "Dónde se retomó" y "Puntos de la revisión V0.2" de `modulos/acr/pendientes.md`. Retoma en el punto bloqueante 1 de la revisión V0.2. Presenta la cita del documento, lo que hace el prototipo, la recomendación y una sola pregunta. No modifiques archivos hasta que el analista confirme.

## 11. Trampas conocidas

- Las referencias cruzadas a otros documentos usan el archivo de la parte y la sección, porque el documento está en Markdown y no hay páginas.
- El estándar de datos de Calidad (v1.0) y los acuerdos del DBA difieren en claves foráneas, tipo de usuario y auditoría de las `h_`. Rigen los acuerdos del DBA.
- Un reemplazo que cambia un nombre en el capítulo 6 también cambia los diagramas `.mmd`, el diccionario, las vistas y las referencias de los capítulos 3 y 5.
- El plazo de Calidad usa corte a las 17:00 (RN-ACR-IO-07); SSOMA cuenta días hábiles de lunes a viernes sin feriados mientras no se defina un calendario (B-38).
- Si una herramienta de IA no tiene subagentes, haz la revisión independiente en una conversación nueva, con solo la directriz y las partes del documento.
