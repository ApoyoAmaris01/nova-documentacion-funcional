# Instrucciones para GitHub Copilot

Las instrucciones completas de este repositorio están en `AGENTS.md` en la raíz. Léelo completo antes de actuar y sigue lo que dice. Después lee `modulos/acr/decisiones.md` y `modulos/acr/pendientes.md`.

Reglas esenciales:

- El repositorio es solo documental: documentos funcionales de NOVA en Markdown, sin código de aplicación y sin AI-DLC. Responde siempre en español, breve y con la conclusión primero.
- Una pregunta por mensaje cuando algo bloquea, siempre con una recomendación y su porqué. No modifiques archivos hasta que el analista confirme.
- Cero datos inventados. Lo que no tiene fuente es una definición adoptada, citada `[DEF. ANALISTA dd/mm/aaaa]` y listada en el Anexo B.
- Aplica cada decisión en todas las partes afectadas (regla, entidad, diccionario, casos de uso, escenarios, matriz del capítulo 7, anexos y diagramas) y regístrala en `decisiones.md`.
- Los literales de pantalla van en el Anexo D. Sin puntos suspensivos, sin abreviaturas y sin nombres de personas fuera de la portada.
- Modelo de datos según `directrices/estandar-datos-nova.md`; la sección 13 (acuerdos del DBA) prevalece.
- Ediciones quirúrgicas sobre las partes Markdown de `modulos/<módulo>/documento/`. El Word se regenera con `python3 herramientas/generar_documento.py acr` y no se edita a mano.
- Después de cada cambio corre `python3 herramientas/verificar_consistencia.py acr`; debe terminar sin problemas. Revisa también que no haya identificadores de escenario repetidos (la comprobación está en `AGENTS.md`).
- Haz commit en español que diga qué cambió y en qué módulo, y push a `main`. No uses `--force` ni borres datos.
- Una revisión con la directriz (`directrices/directriz-revision.md`) la hace una sesión independiente, sin el historial de la redacción y sin modificar archivos.
