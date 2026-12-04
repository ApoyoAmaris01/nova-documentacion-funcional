# Plantilla de módulo

Copiar esta carpeta a `modulos/<sigla>/` para empezar el documento funcional de un módulo nuevo. La sigla en minúsculas es también el argumento de las herramientas y la base de los identificadores (`RN-<SIGLA>-NN`).

## Estructura

| Carpeta o archivo | Contenido |
|---|---|
| `fuentes/` | Insumos tal como se recibieron: prototipos, bitácoras, actas, EventStorming, documentos de los sistemas relacionados. No se modifican |
| `documento/` | Partes Markdown numeradas del documento, `diagramas/` generados y el Word |
| `revisiones/` | Tablas de revisión con la directriz, una por versión |
| `decisiones.md` | Registro de decisiones del analista con fecha y partes afectadas |
| `pendientes.md` | Puntos abiertos y su estado |

## Nombres de las partes del documento

| Archivo | Contenido |
|---|---|
| `00_portada_y_control.md` | Portada, control de versiones, aprobaciones, índice |
| `01_cap1_informacion_general.md` | Capítulo 1 |
| `02_cap2_mapa_contextos.md` | Capítulo 2 |
| `03a_cap3_<dominio>.md`, `03b_...` | Capítulo 3, una parte por dominio |
| `04_cap4_interacciones.md` | Capítulo 4 |
| `05a_cap5_casos_uso_...md`, `05b_...` | Capítulo 5, casos de uso por lotes |
| `05d_cap5_criterios_aceptacion.md` | Capítulo 5.3. El nombre debe contener "criterios" |
| `06a_cap6_...md`, `06b_...` | Capítulo 6 |
| `07_cap7_reglas_roles.md` | Capítulo 7 |
| `08_cap8_requisitos_no_funcionales.md` | Capítulo 8 |
| `09_cap9_pantallas.md` | Capítulo 9 |
| `10_anexo_a_...md` a `13_anexo_d_mensajes.md` | Anexos A a D |

Las herramientas toman las partes que empiezan con dos dígitos, en orden alfabético.
