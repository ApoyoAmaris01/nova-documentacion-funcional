# NOVA · Documentación funcional

Repositorio documental de los Documentos Funcionales Estructura de los módulos de NOVA (TASA). Aquí se redactan, revisan y versionan los documentos funcionales; no contiene código de aplicación ni usa AI-DLC.

## Contenido

| Carpeta | Qué contiene |
|---|---|
| `directrices/` | Estándares y guías que gobiernan la redacción y la revisión |
| `referencias/` | Documentos aprobados que sirven de referencia: Vales Electrónicos (profundidad y estilo) y Seguridad NOVA (modelo de autorización) |
| `modulos/<módulo>/` | Un módulo por carpeta, con sus fuentes, su documento, sus revisiones y su registro de decisiones |
| `modulos/_plantilla/` | Estructura para empezar un módulo nuevo |
| `herramientas/` | Generador del Word con diagramas y verificador de consistencia |
| `.kiro/steering/` | Reglas que Kiro carga siempre al trabajar en este repositorio |
| `AGENTS.md` | Instrucciones únicas para cualquier asistente de IA (Codex, GitHub Copilot, Claude); incluye el estado del módulo ACR y cómo retomar |
| `CLAUDE.md` y `.github/copilot-instructions.md` | Apuntan a `AGENTS.md` para Claude y GitHub Copilot |

## Directrices

| Archivo | Uso |
|---|---|
| `directrices/guia-documento-funcional.md` | Cómo se produce el documento: estructura, identificadores, proceso, reglas duras y Definición de Done |
| `directrices/estandar-funcional-nova.md` | Estándar de documentación funcional de NOVA |
| `directrices/estandar-datos-nova.md` | Estándar de modelado de datos de NOVA (v1.1, con los acuerdos del administrador de base de datos del 04/12/2026) |
| `directrices/estandar-ux-nova.md` | Reglas UX/UI del sistema de diseño NOVA (solo lectura) |
| `directrices/lineamientos-tecnicos.md` | Datos, seguridad, contratos de integración, fechas y requisitos no funcionales |
| `directrices/directriz-revision.md` | Directriz para revisar un documento y obtener lo que el área funcional debe responder |

## Módulos

| Módulo | Estado | Carpeta |
|---|---|---|
| ACR · Análisis de Causa Raíz (integración con los sistemas de origen) | Versión 0.1 en revisión | `modulos/acr/` |

## Cómo se trabaja

1. Para un módulo nuevo, copiar `modulos/_plantilla/` a `modulos/<sigla>/` y completar sus fuentes.
2. Redactar las partes Markdown numeradas siguiendo la guía. Las partes Markdown son la fuente de verdad.
3. Verificar la consistencia: `python3 herramientas/verificar_consistencia.py <sigla>`.
4. Revisar con la directriz y guardar la tabla en `modulos/<sigla>/revisiones/`.
5. Resolver los puntos con el área funcional y registrar cada decisión en `modulos/<sigla>/decisiones.md`.
6. Generar el Word: `python3 herramientas/generar_documento.py <sigla> --version <n.n>`.

La instalación de las herramientas está en `herramientas/INSTALACION.md`.

## Convenciones del repositorio

- Un commit por cambio con sentido, con mensaje en español que diga qué cambió y en qué módulo.
- Las versiones entregadas no se sobrescriben: cada versión nueva lleva su número en el Word y una fila en el control de versiones de la portada.
- Los archivos fuente de un módulo (prototipos, bitácoras, actas) se guardan en `modulos/<sigla>/fuentes/` y no se modifican.
