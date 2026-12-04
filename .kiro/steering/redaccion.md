---
inclusion: always
---

# Redacción de documentos funcionales NOVA

Este repositorio es solo documental. No se usa AI-DLC ni se genera código de aplicación. Todo trabajo produce o revisa documentos funcionales en `modulos/<módulo>/`.

## Antes de redactar

- Leer `directrices/guia-documento-funcional.md` completa: estructura de nueve capítulos, identificadores, reglas duras y Definición de Done.
- Leer `directrices/estandar-funcional-nova.md`, `directrices/estandar-datos-nova.md`, `directrices/estandar-ux-nova.md` y `directrices/lineamientos-tecnicos.md` cuando el capítulo lo requiera.
- Leer `modulos/<módulo>/decisiones.md` y `modulos/<módulo>/pendientes.md`: no volver a preguntar lo decidido.
- Usar como referencia de profundidad el documento de Vales en `referencias/`. Los PDF se leen con `pypdf`.

## Cómo trabajar con el analista

- Responder en español, breve, con la conclusión primero.
- "Solo responde" significa no modificar archivos. Se actúa solo con una orden explícita.
- Una pregunta por mensaje cuando algo bloquea; si las fuentes se contradicen, presentar las dos versiones y una recomendación con su porqué.
- Toda decisión del analista se registra en `modulos/<módulo>/decisiones.md` con fecha y se aplica en todas las partes afectadas en el mismo cambio: regla, entidad, diccionario, casos de uso, escenarios, matriz del capítulo 7 y anexos.
- Avisar en el chat cada cambio hecho.

## Reglas de redacción

- Cero datos inventados: lo que no tiene fuente es una definición adoptada, citada `[DEF. ANALISTA dd/mm/aaaa]` y listada en el Anexo B.
- Nada pendiente dentro del cuerpo: lo abierto va al Anexo B con la definición adoptada.
- Literales de pantalla, estados y mensajes exactos del diseño aprobado, y todos en el Anexo D.
- Sin puntos suspensivos, sin abreviaturas, sin nombres de personas fuera de la portada.
- Ediciones quirúrgicas sobre las partes Markdown; el Word se regenera con `python3 herramientas/generar_documento.py <módulo>` y no se edita a mano.
- Después de cada cambio, correr `python3 herramientas/verificar_consistencia.py <módulo>`; debe terminar sin problemas.
