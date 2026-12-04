---
inclusion: always
---

# Revisión de documentos funcionales NOVA

Cuando el analista pide revisar un documento, se aplica `directrices/directriz-revision.md` sin desviaciones.

#[[file:directrices/directriz-revision.md]]

## Cómo se ejecuta la revisión

- La revisión la hace un revisor independiente que no redactó el documento: en Kiro, un subagente nuevo con la directriz y la lista de partes, sin el historial de la redacción.
- El revisor lee completas todas las partes numeradas de `modulos/<módulo>/documento/` y no modifica archivos.
- Las referencias usan el archivo de la parte y la sección, porque el documento está en Markdown.
- Lo resuelto por una definición adoptada del cuerpo o del Anexo B no es un hallazgo.
- La tabla resultante se guarda en `modulos/<módulo>/revisiones/revision-directriz-v<versión>.md`.
- Los puntos bloqueantes se validan con el analista uno a uno; los no bloqueantes se agrupan por tema. Cada punto resuelto se marca "RESUELTO" en la tabla y su decisión va a `decisiones.md`.
- Antes de entregar una versión, además de la directriz, correr `python3 herramientas/verificar_consistencia.py <módulo>`.
