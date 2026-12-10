# Módulo ACR · Análisis de Causa Raíz

Documento Funcional Estructura del módulo transversal de Análisis de Causa Raíz de NOVA y de su integración con los sistemas de origen: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO.

El módulo se construye primero; después cada sistema de origen se adapta para derivar casos y recibir resultados según este documento.

## Estado

| Elemento | Estado |
|---|---|
| Versión del documento | 0.1, en revisión |
| Revisión con la directriz | 26 puntos: 7 bloqueantes cerrados, los 19 no bloqueantes resueltos (puntos 8 a 26). Revisión V0.2 hecha: 28 puntos, 4 bloqueantes; 3 corregidos, 4 bloqueantes resueltos (D-45 a D-48) y 21 no bloqueantes por decidir (`revisiones/revision-directriz-v0.1.md` y `revisiones/revision-directriz-v0.2.md`) |
| Consistencia | 83 reglas, 22 casos de uso, 6 casos entre dominios, 348 escenarios; cada regla con caso de uso y escenario |
| Modelo de datos | 35 tablas en el esquema `acr`, alineadas a los acuerdos del DBA del 04/12/2026 (estándar de datos v1.1); pendiente la certificación del administrador de base de datos (esquema, volúmenes y tratamiento de datos sensibles, B-29 a B-36) |
| Dónde se retomó | Los 21 puntos no bloqueantes de la revisión V0.2, agrupados por tema, y los pendientes de prioridad alta (ver `pendientes.md`) |
| Word | `documento/Documento_Funcional_Estructura_-_Modulo_ACR_v0_1.docx` corresponde al corte anterior de revisión. La fuente vigente son las partes Markdown; la regeneración del Word y de los archivos de diagramas se difiere hasta el cierre de la revisión. |

## Fuentes

| Archivo | Uso |
|---|---|
| `fuentes/Modulo_ACR_V14_Release_Final.html` | Prototipo V14: literales, estados, perfiles y comportamiento de interfaz |
| `fuentes/bitacora-funcional-acr-v14.md` | Bitácora funcional V14: decisiones, alcance y backlog |
| `fuentes/eventstorming-acr-transcripcion.md` y `fuentes/EventStorming_ACR_TASA_V2.excalidraw` | EventStorming del flujo objetivo |

## Origen

Copiado del repositorio del módulo (`LuisERG/acr`, commit `ccece59` del 03/12/2026), donde se inició con AI-DLC. Desde este repositorio el documento se trabaja sin AI-DLC.

## Comandos

```bash
python3 herramientas/verificar_consistencia.py acr
python3 herramientas/generar_documento.py acr --version 0.1
```
