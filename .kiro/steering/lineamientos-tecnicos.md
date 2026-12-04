---
inclusion: always
---

# Lineamientos técnicos

Al redactar o revisar los capítulos 3, 4, 6, 7 y 8 y los anexos de contratos, aplicar `directrices/lineamientos-tecnicos.md` y `directrices/estandar-datos-nova.md`.

#[[file:directrices/lineamientos-tecnicos.md]]

Puntos que se verifican siempre:

- Modelo de datos con la nomenclatura, tipos, auditoría y restricciones del estándar de datos NOVA.
- Autorización con el modelo de Seguridad NOVA: usuario, perfil vigente, rol, permiso, interfaz y acción; varios perfiles por usuario; separación de funciones por persona.
- Contratos de integración con campos, obligatoriedad, idempotencia, errores, versión, reintentos y estado (real o simulado).
- Fechas en UTC y plazos en la hora de Lima con corte explícito.
- Requisitos no funcionales con valor, condición de prueba y dueño del parámetro.
