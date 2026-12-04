# Documento Funcional Estructura – Módulo ACR (Análisis de Causa Raíz) – Integración con los sistemas de origen

Proyecto NOVA · TASA · Versión 0.1 · 03 de diciembre de 2026

## Control de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | 03/12/2026 | Analista Funcional | Primera versión completa del documento: capítulos 1 a 9, anexos A a D. Redactada a partir de la Bitácora funcional V14, el prototipo HTML V14, la transcripción del EventStorming y los estándares funcional, de datos y UX de NOVA. |

## Cuadro de aprobaciones

| Rol | Nombre | Fecha | Firma |
|---|---|---|---|
| Owner del módulo | | | |
| Líder Técnica | | | |
| Arquitecto de software | | | |
| Jefe de Aplicaciones | | | |
| Administrador de base de datos (certifica el capítulo 6) | | | |

## Cómo leer este documento

- El documento describe cómo funcionará el módulo transversal de Análisis de Causa Raíz (ACR) en NOVA y cómo se conecta con los cuatro sistemas de origen de esta versión: SIGTASA SSOMA, SIGTASA Calidad, SIGTASA Auditorías y SHO.
- La estructura sigue los nueve capítulos de la plantilla de referencia y los lineamientos de documentación funcional de NOVA.
- Cada regla, caso de uso, requisito y escenario tiene un identificador estable. Los identificadores de regla usan el prefijo `RN-ACR` para el dominio Expediente ACR, `RN-ACR-SA` para el dominio Seguimiento de acciones y `RN-ACR-IO` para el dominio Integración con orígenes.
- Los literales de pantalla, estados y mensajes se escriben exactamente como aparecen en el prototipo HTML V14, que es la referencia aprobada de interfaz.
- La columna Fuente de las tablas usa las etiquetas del Anexo C.
- Las definiciones que el analista adoptó porque las fuentes se contradicen o no responden están listadas en el Anexo B junto con su fuente alternativa. Mientras no cambien por una decisión del Owner, el documento aplica la definición adoptada.

## Índice

1. Información general del proyecto
2. Visión del dominio
3. Definición de dominios y entidades
4. Interacciones entre dominios
5. Especificación funcional
6. Modelo de datos
7. Reglas de negocio consolidadas y roles
8. Requisitos no funcionales
9. Mockups y wireframes
10. Anexo A. Contratos de integración con los sistemas de origen
11. Anexo B. Validaciones abiertas y definiciones adoptadas
12. Anexo C. Convención de fuentes
13. Anexo D. Catálogo de mensajes al usuario
