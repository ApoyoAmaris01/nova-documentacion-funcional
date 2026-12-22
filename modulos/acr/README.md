# Módulo ACR · Análisis de Causa Raíz

Documento Funcional Estructura del módulo transversal de Análisis de Causa Raíz de NOVA y de su integración con los sistemas de origen: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO.

El módulo se construye primero; después cada sistema de origen se adapta para derivar casos y recibir resultados según este documento.

## Estado

| Elemento | Estado |
|---|---|
| Versión del documento | 1.0, primera emisión para presentación al equipo técnico |
| Revisión con la directriz | V0.1: 26 puntos resueltos. V0.2: 28 puntos atendidos. V0.3: 6 bloqueantes y 5 no bloqueantes resueltos (D-78 a D-89, con D-88 en sustitución de D-81). Cierre de V0.3: ocho precisiones incorporadas y un punto derivado a B-71 (D-91 a D-99) |
| Consistencia | 84 reglas, 22 casos de uso, 6 casos entre dominios y 389 escenarios |
| Modelo de datos | 35 tablas en el esquema `acr`, alineadas a los acuerdos del DBA del 04/12/2026 (estándar de datos v1.1); pendiente la certificación del administrador de base de datos (esquema, volúmenes y tratamiento de datos sensibles, B-29 a B-36) |
| Diagramas | 6 procesos entre dominios y 22 casos de uso en BPMN 2.0; en Draw.io, 9 figuras entidad-relación con las 35 tablas del diccionario, un mapa de contextos, dos diagramas de estados y uno de clases (D-72, D-73 y D-75) |
| Dónde se retomó | Contrato funcional de ACR cerrado (D-90). La adaptación de los orígenes queda para después de implementar ACR y antes de activar cada integración; siguen abiertas las validaciones técnicas del Repositorio Digital y la certificación del modelo de datos (ver `pendientes.md`). |
| Primera emisión funcional · V1.0 | [`ACR_Documento_Funcional_V1.0.docx`](documento/Relaese%20V1.0/ACR_Documento_Funcional_V1.0.docx), con las capturas del capítulo 9 y el cuadro de cambios. El corte anterior se conserva como revisión interna 0.3.2. |
| Paquete de revisión del DBA · Versión 3 | En [`Revision DBA V3`](documento/Relaese%20V1.0/Revision%20DBA%20V3): `ACR_Documento_Funcional_Revision_DBA_V3.docx`, `ACR_Modelo_Logico_V3.dbml`, `ACR_Modelo_Datos_V3.drawio`, `ACR_Contexto_Tablas_V3.docx` (con su fuente Markdown) y `ACR_Indices_Filtrados_V3.sql`. El modelo sigue pendiente de certificación. |

## Fuentes

| Archivo | Uso |
|---|---|
| `fuentes/Modulo_ACR_V14_Release_Final.html` | Prototipo V14: literales, estados, perfiles y comportamiento de interfaz |
| `fuentes/bitacora-funcional-acr-v14.md` | Bitácora funcional V14: decisiones, alcance y backlog |
| `fuentes/eventstorming-acr-transcripcion.md` y `fuentes/EventStorming_ACR_TASA_V2.excalidraw` | EventStorming del flujo objetivo |

En `documento/diagramas/`, los editables y sus imágenes se agrupan así:

| Carpeta | Contenido |
|---|---|
| `bpmn/entre-dominios/` | Procesos del capítulo 4 |
| `bpmn/casos-de-uso/` | Flujos del capítulo 5 |
| `drawio/` | Mapa de contextos (capítulo 2), diagramas de estados (capítulo 3), modelo entidad-relación y clases (capítulo 6) |
| `archivo/` | Pilotos y versiones Mermaid sustituidas, fuera del ensamblado vigente |

Las imágenes de `documento/capturas/` ilustran el capítulo 9 y provienen del mockup editable, con nombres de usuario anonimizados.

Al modificar un `.bpmn` o un `.drawio`, reexportar su PNG en la misma carpeta y con el mismo nombre base.

## Origen

Copiado del repositorio del módulo (`LuisERG/acr`, commit `ccece59` del 03/12/2026), donde se inició con AI-DLC. Desde este repositorio el documento se trabaja sin AI-DLC.

## Comandos

```bash
python3 herramientas/verificar_consistencia.py acr
python3 herramientas/generar_documento.py acr --version 1.0
```

Antes de distribuir el Word, actualiza toda la tabla de contenido en Microsoft Word y guarda el archivo para incorporar la paginación de la entrega.
