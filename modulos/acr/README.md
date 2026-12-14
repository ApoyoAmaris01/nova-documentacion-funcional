# Módulo ACR · Análisis de Causa Raíz

Documento Funcional Estructura del módulo transversal de Análisis de Causa Raíz de NOVA y de su integración con los sistemas de origen: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO.

El módulo se construye primero; después cada sistema de origen se adapta para derivar casos y recibir resultados según este documento.

## Estado

| Elemento | Estado |
|---|---|
| Versión del documento | 0.1, en revisión |
| Revisión con la directriz | V0.1: 26 puntos resueltos. V0.2: 28 puntos atendidos; 4 bloqueantes resueltos (D-45 a D-48), 3 errores de redacción corregidos (D-44) y 21 no bloqueantes resueltos (D-49 a D-58 y D-60 a D-71) |
| Consistencia | 83 reglas, 22 casos de uso, 6 casos entre dominios y 370 escenarios |
| Modelo de datos | 35 tablas en el esquema `acr`, alineadas a los acuerdos del DBA del 04/12/2026 (estándar de datos v1.1); pendiente la certificación del administrador de base de datos (esquema, volúmenes y tratamiento de datos sensibles, B-29 a B-36) |
| Diagramas | 6 procesos entre dominios y 22 casos de uso en BPMN 2.0; 9 figuras entidad-relación en Draw.io con las 35 tablas del diccionario (D-72 y D-73) |
| Dónde se retomó | Puntos 5 a 17, 19 a 24, 27 y 28 resueltos (D-49 a D-58 y D-60 a D-71); falta la nueva revisión independiente y siguen los pendientes de prioridad alta (ver `pendientes.md`) |
| Word | `documento/Documento_Funcional_Estructura_-_Modulo_ACR_v0_1.docx` corresponde al corte anterior de revisión. Las partes Markdown ya enlazan las figuras nuevas; la regeneración del Word de entrega se difiere hasta el cierre de la revisión. |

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
| `drawio/` | Modelo entidad-relación del capítulo 6.1 |
| `mermaid/` | Mapa de contextos, estados y diagrama de clases; el generador los regenera desde los bloques Markdown |
| `archivo/` | Pilotos y versiones Mermaid sustituidas, fuera del ensamblado vigente |

Al modificar un `.bpmn` o un `.drawio`, reexportar su PNG en la misma carpeta y con el mismo nombre base.

## Origen

Copiado del repositorio del módulo (`LuisERG/acr`, commit `ccece59` del 03/12/2026), donde se inició con AI-DLC. Desde este repositorio el documento se trabaja sin AI-DLC.

## Comandos

```bash
python3 herramientas/verificar_consistencia.py acr
python3 herramientas/generar_documento.py acr --version 0.1
```
