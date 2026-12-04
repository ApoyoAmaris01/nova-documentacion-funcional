# NOVA · Reglas UX del Sistema de Diseño / Auditorías

> **Fuente:** archivo de Figma «Proyecto Nova» · página *DS IA* · láminas 02 a 13 del *Manual de producto 1.0* (estándares de interfaz).
> **Alcance:** este documento convierte el contenido de cada lámina en reglas UX accionables. La lámina 01 (introducción) está en el archivo `01-un-lenguaje-comun-para-nova.md`.

## Cómo leer este documento

- Cada regla tiene un **ID** (`UX-<lámina>.<n>`) para poder citarla en revisiones, tickets y checklists.
- **Existente** = valor o patrón observado en las pantallas de origen. **Propuesto** = regla de normalización o nueva muestra del kit. La mayoría de reglas de este documento son *Propuestas*.
- Verbos de las reglas: **usar / mantener / conservar** = obligatorio; **evitar / no** = prohibido; **permitir / ofrecer** = recomendado.
- Los textos entre «comillas» son literales de interfaz tomados del diseño.
- Los puntos marcados como **«confirmar con diseño»** son inconsistencias detectadas en el archivo (no se resolvieron aquí).

## Índice

| Lámina | Sección | Reglas |
|---|---|---|
| 02 | Color · Primitivos | UX-02.x |
| 03 | Roles semánticos y accesibilidad | UX-03.x |
| 04 | Tipografía y contenido | UX-04.x |
| 05 | Geometría, retículas y responsive | UX-05.x |
| 06 | Acciones y formularios | UX-06.x |
| 07 | Navegación y acceso a áreas | UX-07.x |
| 08 | Tablas, filtros y feedback | UX-08.x |
| 09 | Selección y personalización de columnas | UX-09.x |
| 10 | Plantilla aplicada y gobernanza | UX-10.x |
| 11 | Biblioteca nativa · Componentes NOVA | UX-11.x |
| 12 | Estados · Sistema global y matriz (1/2) | UX-12.x |
| 13 | Estados · Matriz e indicadores operativos (2/2) | UX-13.x |

## Las 15 reglas que más se incumplen (resumen rápido)

1. **Rol semántico, nunca HEX ni primitivo** en la interfaz (UX-02.2, UX-03.1).
2. **Contraste:** 4.5:1 texto normal, 3:1 texto grande y controles; validar cada pareja y estado (UX-03.2, UX-03.3).
3. **Nunca solo color:** todo estado lleva etiqueta + indicador/icono (UX-03.6, UX-12.3).
4. **Foco visible** de 2 px y **objetivos táctiles ≥ 44 px** (UX-03.4, UX-03.5).
5. **Un H1 por pantalla**, jerarquía semántica H1 → H2 → H3 (UX-04.3).
6. **Acciones = verbo + objeto**; mensajes de error con salida, sin culpar (UX-04.8, UX-04.11).
7. **Escala de 4 px** (0·4·8·12·16·24·32·48·64) y retícula 12/8/4 columnas (UX-05.1, tabla de retículas).
8. **Una acción primaria por bloque**; la destructiva pide confirmación (UX-06.1, UX-06.4).
9. **Labels siempre visibles;** el placeholder no es etiqueta ni instrucción (UX-04.10, UX-06.18).
10. **No borrar lo que escribió el usuario** al fallar; **llevar el foco al primer error** (UX-06.17, UX-06.20).
11. **Sidebar 272 / 80 px** y conservar selección y contexto al colapsar (UX-07.1, UX-07.8).
12. **Tablas: no ocultar datos para que quepan;** scroll accesible o ficha de detalle (UX-05.8, UX-09.10).
13. **Estados de resultado definidos:** vacío, carga, error y éxito; no mezclar fallo de red con lista vacía (UX-08.17 a UX-08.23, UX-09.12).
14. **Mismo significado funcional = mismo color en todo NOVA;** el color es la categoría, la etiqueta es el estado (UX-12.1).
15. **Usar un patrón existente antes de crear uno nuevo;** toda excepción lleva evidencia y fecha de revisión (UX-10.13, UX-10.14).

---

## 02 · Color · Primitivos

> Siete rampas existentes, diez pasos por familia. Es un catálogo de valores, **no** una autorización de uso en cualquier contexto.

### Reglas

- **UX-02.1** Usar la nomenclatura `color / familia / paso`. Paso 50 = fondos claros · 500 = base · 900 = tonos profundos.
- **UX-02.2** Los valores primitivos proceden de *NOVA · Primitivos*. **En la interfaz no se consumen primitivos directamente**: se usan los aliases de *NOVA · Semánticos* (ver sección 03).
- **UX-02.3** `green` conserva la identidad de marca; **no es `success`**. `success` comunica un resultado, nunca una acción.
- **UX-02.4** La rampa neutral aparece como «Blue» en el original; se documenta y usa como `color/neutral/*` sin modificar su origen.
- **UX-02.5** Cada familia tiene un rol de uso definido (ver tabla). No reasignar familias a otros fines.

### Familias y rol

| Familia | Rol | Base (500) |
|---------|-----|-----------|
| `blue` | Institucional | `#184A7D` |
| `green` | Marca (no es success) | `#76A040` |
| `sky` | Acento de marca | `#58BBEA` |
| `neutral` | Superficies y estructura | `#9CA3AF` |
| `success` | Confirmación de resultado | `#008000` |
| `warning` | Atención y revisión | `#F7C024` |
| `danger` | Error y riesgo | `#FF0000` |

### Rampas completas (50 → 900)

| Familia | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 |
|---|---|---|---|---|---|---|---|---|---|---|
| blue | `#E8EDF2` | `#B7C7D7` | `#95ACC3` | `#6486A8` | `#466E97` | `#184A7D` | `#164372` | `#113559` | `#0D2945` | `#0A1F35` |
| green | `#F1F6EC` | `#D5E2C4` | `#C0D3A7` | `#A3BF7F` | `#91B366` | `#76A040` | `#6B923A` | `#54722D` | `#415823` | `#32431B` |
| sky | `#EEF8FD` | `#CBEAF8` | `#B2E0F5` | `#8FD1F1` | `#79C9EE` | `#58BBEA` | `#50AAD5` | `#3E85A6` | `#306781` | `#254F62` |
| neutral | `#F5F6F7` | `#E0E2E6` | `#D1D5DA` | `#BDC1C9` | `#B0B5BF` | `#9CA3AF` | `#8E949F` | `#6F747C` | `#565A60` | `#42444A` |
| success | `#E6F2E6` | `#B0D8B0` | `#8AC58A` | `#54AA54` | `#339933` | `#008000` | `#007400` | `#005B00` | `#004600` | `#003600` |
| warning | `#FEF9E9` | `#FDEBBB` | `#FBE29A` | `#FAD56C` | `#F9CD50` | `#F7C024` | `#E1AF21` | `#AF881A` | `#886A14` | `#68510F` |
| danger | `#FFE6E6` | `#FFB0B0` | `#FF8A8A` | `#FF5454` | `#FF3333` | `#FF0000` | `#E80000` | `#B50000` | `#8C0000` | `#6B0000` |

### Valores auxiliares (existentes)

| Token | Valor |
|-------|-------|
| `color/white` | `#FFFFFF` |
| `color/ink` | `#374151` |
| `color/muted` | `#4B5563` |
| `color/legacy-background` | `#F0F0F0` |

---

## 03 · Roles semánticos y accesibilidad

> Seleccionar el token **por intención**. El contraste se verifica entre texto y fondo reales, no contra negro por defecto.

### Reglas

- **UX-03.1** Elegir un **rol semántico**, nunca un HEX ni un primitivo.
- **UX-03.2** Texto normal: contraste mínimo **4.5:1**. Texto grande (≥24 px regular o ≥18.7 px negrita): **3:1**. Controles e indicadores relevantes: **3:1** con el entorno.
- **UX-03.3** Las parejas documentadas **no certifican toda la interfaz**. Validar cada combinación y estado, incluidos *hover*, *error* y *selección*.
- **UX-03.4** **Foco visible**: anillo de 2 px con separación exterior de 2 px (`focus/ring`).
- **UX-03.5** **Área táctil ≥ 44 × 44 px**. Un control compacto de 32 px requiere ampliar su *hit area*.
- **UX-03.6** **No depender solo del color**: acompañar cada estado con etiqueta e indicador (texto + símbolo).
- **UX-03.7** No usar `warning` brillante como texto. Usar `warning/900` sobre `warning/50`.
- **UX-03.8** Texto blanco sobre `green/500` (`#76A040`) **no cumple AA** para texto normal (≈3.06:1). Para acciones con texto blanco usar `green/700`.

### Mapa de aliases

**Superficies y texto**

| Alias | Primitivo | Valor |
|---|---|---|
| `surface/canvas` | blue/50 | `#E8EDF2` |
| `surface/default` | white | `#FFFFFF` |
| `surface/subtle` | neutral/50 | `#F5F6F7` |
| `text/primary` | ink | `#374151` |
| `text/secondary` | muted | `#4B5563` |
| `text/inverse` | white | `#FFFFFF` |

**Marca, navegación y bordes**

| Alias | Primitivo | Valor |
|---|---|---|
| `brand/primary` | blue/500 | `#184A7D` |
| `brand/accent` | sky/500 | `#58BBEA` |
| `brand/green` | green/500 | `#76A040` |
| `navigation/background` | blue/500 | `#184A7D` |
| `navigation/selected` | blue/700 | `#113559` |
| `border/subtle` | neutral/200 | `#D1D5DA` |
| `border/control` | neutral/600 | `#8E949F` |

**Acciones y foco**

| Alias | Primitivo | Valor |
|---|---|---|
| `action/primary/default` | green/700 | `#54722D` |
| `action/primary/hover` | green/800 | `#415823` |
| `action/primary/pressed` | green/900 | `#32431B` |
| `action/secondary/text` | blue/500 | `#184A7D` |
| `action/disabled/background` | neutral/100 | `#E0E2E6` |
| `action/disabled/text` | neutral/700 | `#6F747C` |
| `focus/ring` | blue/500 | `#184A7D` |

### Estados semánticos · `status / intención / background + text`

| Estado | Intención | Fondo + texto |
|---|---|---|
| Confirmación | success | 50 + 700 |
| En revisión | warning | 50 + 900 |
| Error | danger | 50 + 700 |
| Cerrado | neutral | 50 + 800 |

### Contrastes verificados

| Pareja | Ratio | Resultado |
|---|---|---|
| Blanco / blue 500 | ≈ 9.07:1 | AA texto normal ✅ |
| Blanco / green 500 | ≈ 3.06:1 | NO AA normal ❌ |
| Blanco / green 700 | ≈ 5.49:1 | AA texto normal ✅ |
| warning 900 / warning 50 | ≈ 7.2:1 | AA texto normal ✅ |

---

## 04 · Tipografía y contenido

> ITC Avant Garde Gothic Std como familia de interfaz. Una escala consistente mejora lectura, accesibilidad y mantenimiento.

### Reglas

- **UX-04.1** Usar **una sola familia**: ITC Avant Garde Gothic Std para títulos, contenido, formularios y tablas.
- **UX-04.2** Pesos: **Book** para lectura · **Medium** para etiquetas y acciones · **Bold** para títulos · **Demi** solo para elementos de marca y muestras destacadas.
- **UX-04.3** **Un H1 por pantalla**; H2 para regiones y H3 para bloques. Mantener el orden semántico al implementar; no elegir el nivel solo por su tamaño.
- **UX-04.4** Cuerpo de lectura **16/24**. Formularios **14/20**. Ancho de línea recomendado: **45–75 caracteres**.
- **UX-04.5** Alinear el texto a la izquierda. Permitir zoom y reflujo sin recortar texto.
- **UX-04.6** `Body/Compact` (12/16) **solo en tablas densas**.
- **UX-04.7** Los campos heredados conservan su estructura y requieren revisión antes de publicar el kit.

### Escala tipográfica

| Estilo (NOVA/) | px / interlineado | Peso | Aplicación |
|---|---|---|---|
| Heading/XL | 32 / 40 | Bold | Título principal |
| Heading/L | 24 / 32 | Bold | Sección |
| Heading/M | 20 / 28 | Bold | Subsección |
| Heading/S | 16 / 24 | Bold | Bloque o tarjeta |
| Body/M | 16 / 24 | Book | Lectura de contenido |
| Body/S | 14 / 20 | Book | Ayuda y formularios |
| Body/Compact | 12 / 16 | Book | Solo tablas densas |
| Label/M | 14 / 20 | Medium | Acciones y labels |
| Label/S | 12 / 16 | Medium | Metadatos y estados |
| Caption | 12 / 16 | Book | Notas de especificación |

### Voz y contenido

**Sí**

- **UX-04.8** Acciones con **verbo + objeto**: «Buscar programas», «Guardar cambios», «Ver auditorías». Frases breves, voz activa, mayúscula inicial.
- **UX-04.9** **Fechas y cifras explícitas**: formato `dd/mm/aaaa`, etiquetas *Desde / Hasta*, «N.º correcciones». Usar raya (—) cuando no existe un dato.

**No**

- **UX-04.10** **No usar labels como placeholder.** La etiqueta debe permanecer visible al escribir; el placeholder solo aporta un ejemplo.
- **UX-04.11** **No mostrar mensajes sin salida.** Evitar «Error 500» como único mensaje: explicar qué ocurrió y cómo recuperarse, sin culpar al usuario.

---

## 05 · Geometría, retículas y responsive

> Escala de 4 px para dar ritmo a la interfaz. Las medidas se expresan en píxeles y usan *NOVA · Dimensiones* cuando están disponibles.

### Reglas

- **UX-05.1** Usar la escala `space/*` de base 4 px: **0 · 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64**. No inventar valores intermedios.
- **UX-05.2** Radios: `radius/0` estructura · `radius/4` campos y botones · `radius/8` tarjetas · `radius/999` badges.
- **UX-05.3** Bordes de **1 px**; foco de **2 px**. `border/subtle` separa; `border/control` delimita entradas.
- **UX-05.4** **Elevación con propósito**: tarjetas y tablas van en base, sin sombra. Solo menús y diálogos usan `NOVA/Elevation/Overlay` (desplazamiento 0/8, blur 24).
- **UX-05.5** **No aplicar sombra a cada fila** ni sustituir la jerarquía por profundidad.
- **UX-05.6** Controles con alturas **32 / 40 / 48 px**. Área táctil mínima propuesta: **44 px**.
- **UX-05.7** **Reorganizar, no encoger**: apilar filtros y acciones; preservar 14/20 en formularios.
- **UX-05.8** **No ocultar datos para que quepan.** En tablas: scroll horizontal accesible por teclado con cabeceras asociadas, o una vista de detalle accesible con todas las columnas. Nunca reducir el texto.
- **UX-05.9** Sidebar estándar: **272 px expandido / 80 px colapsado**. Las pantallas actuales usan 266/64 y aún no cumplen el estándar (discrepancia registrada).

### Retículas por contexto

| Contexto | Rango propuesto | Estructura | Contenido |
|---|---|---|---|
| Desktop | ≥ 1200 px | 12 col · margen 32 · gutter 24 | Sidebar 272 expandido / 80 colapsado |
| Tablet | 768–1199 px | 8 col · margen 24 · gutter 16 | Sidebar colapsado 80 o panel superpuesto |
| Móvil | < 768 px | 4 col · margen 24 · gutter 24 | Navegación en panel; filtros en una columna |

Referencia de cálculo en desktop de 1440: área útil = 1440 − 272 − 2×32 = **1104 px**; columna = (1104 − 11×24) / 12 = **70 px**.

> Los esquemas desktop/tablet no están a escala. La referencia móvil de 393 px y cuatro columnas es evidencia existente; el gutter de 16 px en tablet es propuesto.

---

## 06 · Acciones y formularios

> Muestras definitivas del kit. Etiquetas editables, auto-layout y nombres estables para su posterior conversión a componentes.

### Botones · prioridad antes que decoración

Medidas base: altura 40 · padding horizontal 16 · gap 8 · radio 4 · `Label/M` 14/20.

- **UX-06.1** **Una acción primaria por bloque.** Alinear las acciones al final del bloque.
- **UX-06.2** Estados del botón primario: Default `green/700` `#54722D` · Hover `green/800` `#415823` · Pressed `green/900` `#32431B` · Focus `focus/ring` 2 px exterior · Disabled `neutral/100` + `neutral/700`.
- **UX-06.3** **Secundaria**: fondo blanco, borde y texto `blue/500`. Para cancelar, limpiar o acciones de menor prioridad.
- **UX-06.4** **Destructiva** (`danger/700`): solo para pérdida de datos. Explicar el alcance y **pedir confirmación** antes de eliminar.
- **UX-06.5** Tamaños: **32 compacto · 40 regular · 48 amplio**. Un control compacto de 32 px requiere ampliar su área táctil a 44 px.
- **UX-06.6** **Estado de carga**: mostrar icono de progreso y texto en gerundio («Buscando…»), **bloquear el envío duplicado** y **conservar el ancho** del botón al cargar.
- **UX-06.7** Etiquetas del botón con verbo + objeto («Buscar programas», «Eliminar programa»).
- **UX-06.8** «Limpiar» **no debe enviar** el formulario.

### Campo · etiqueta + entrada + ayuda

Anatomía vertical: label → 8 px → control 40 → 8 px → helper 16. Icono 20; padding interior 12.

| Estado | Regla |
|---|---|
| Default | Borde `border/control` 1 px · radio 4. Ayuda visible («Identificador único del programa.»). |
| Focus | Borde `focus/ring` 2 px. **No desplazar el contenido.** |
| Error | Borde `danger/700` + icono + mensaje con instrucción («Usa el formato PRG-AAAA-000.»). **No solo rojo.** |
| Disabled | No editable; fondo `surface/subtle`, texto `action/disabled/text`. **Explicar la causa** cuando sea necesaria. |

### Selección y búsqueda

- **UX-06.9** El **buscador no sustituye los filtros estructurados**.
- **UX-06.10** Combinar campo de búsqueda + botón «Buscar» alineados al fondo, con gap 12.
- **UX-06.11** **Select desplegado**: conservar el valor; indicar la opción seleccionada con **check y fondo** (`surface/canvas`). Opciones de mínimo 44 px de alto, lista con `Elevation/Overlay`.
- **UX-06.12** En implementación: soporte de **teclado, tecla Escape y retorno del foco** al control.

### Checkbox

- **UX-06.13** Objetivo táctil **≥ 44 px**. Casilla 20 × 20, radio 4, gap 8.
- **UX-06.14** **La etiqueta también activa** la casilla.
- **UX-06.15** En tablas, **distinguir la selección parcial** del conjunto.
- Estados: Unchecked · Checked (fondo `brand/primary`, check blanco) · Disabled (explicar el motivo, p. ej. «Sin permiso de selección»).

### Uso de formularios

**Sí**

- **UX-06.16** **Un único siguiente paso**: una acción primaria por bloque, acciones alineadas al final.
- **UX-06.17** **Validar después de la interacción o del envío** y **llevar el foco al primer error**.

**No**

- **UX-06.18** **No usar el placeholder como instrucción** ni esconder etiquetas.
- **UX-06.19** No usar asteriscos sin explicar su significado: marcar «(obligatorio)» y **asociar los mensajes al campo**.
- **UX-06.20** **No borrar los valores del usuario al fallar** la validación.

---

## 07 · Navegación y acceso a áreas

> Mantener el contexto de la auditoría y una estructura reconocible al expandir o colapsar la navegación.

### Sidebar

- **UX-07.1** Anchos estándar: **272 px expandido / 80 px colapsado**. Las vistas actuales usan 266/64; adoptar 272/80 en pantallas nuevas y migrar las existentes en una tarea explícita, sin asumir cumplimiento actual.
- **UX-07.2** Agrupar los destinos en **Planificación · Ejecución · Seguimiento · Configuración** (agrupación existente). Mantener el orden de los grupos.
- **UX-07.3** Destinos por grupo:

| Grupo | Destinos |
|---|---|
| Planificación | Programa de auditorías · Evaluación de auditorías · Plan de auditorías |
| Ejecución | Ejecución y resultados |
| Seguimiento | Seguimiento de hallazgos · Plan de acción · Verificación de la eficacia |
| Configuración | Gestión de auditores · Grupos de correo |

- **UX-07.4** **Cerrar sesión** va **al pie** del sidebar, separado de los grupos.
- **UX-07.5** **Ítem de navegación**: 44 px de alto · padding H 16 · icono 20 · gap 12. Fondo `navigation/background` (`#184A7D`).
- **UX-07.6** **Selección**: fondo `navigation/selected` (`#113559`, blue/700) + indicador celeste de 3 px (`brand/accent`) + etiqueta. No indicar la selección solo con color.
- **UX-07.7** **Expandido**: icono y nombre completo. **Colapsado**: icono centrado; **conservar el nombre accesible** y mostrar **tooltip en foco y hover**.
- **UX-07.8** **Al colapsar, conservar** el ítem seleccionado, el orden de los grupos y el contexto.
- **UX-07.9** Botón de menú de **44 × 44 px** en la topbar.
- **UX-07.10** **No** sustituir nombres accesibles por abreviaturas (PLA/EJE/SEG), **no** usar iconos ambiguos sin ayuda, y **no** mover acciones de tarea a la navegación global.

### Pestañas de una misma entidad

- **UX-07.11** Usar pestañas **solo para vistas hermanas de un programa** (p. ej. Resumen · Auditorías (12) · Historial).
- **UX-07.12** La pestaña activa lleva **subrayado** (2 px `brand/primary`) y **nombre accesible**. Altura 48 px.
- **UX-07.13** **No duplicar** destinos globales del sidebar ni usar pestañas como botones de envío.

### Acceso por áreas (tarjeta de área)

- **UX-07.14** Anatomía: **icono 24 → título → descripción → acceso** («Abrir área» + flecha). Padding 24 · separación 16 · radio 8 · borde 1 px `brand/primary`.
- **UX-07.15** **Una tarjeta = un área y un destino.** Nunca varias acciones ambiguas.
- **UX-07.16** Reutilizar el mismo patrón para Operaciones Industriales, Calidad, Mantenimiento y Auditorías; **completar el contenido, no dejar cajas vacías**.
- **UX-07.17** Estados: **Foco** con anillo visible · **Hover** con fondo sutil · **Sin permiso**: indicar «Sin acceso» y la vía de solicitud, **en lugar de simular un destino disponible**.
- **UX-07.18** La tarjeta completa puede ser un enlace; **evitar enlaces anidados**. En móvil, apilar a ancho disponible.

---

## 08 · Tablas, filtros y feedback

> Presentar información trazable, conservar los criterios de consulta y ofrecer una salida clara en todos los estados.

### Estados y badges

- **UX-08.1** Los estados de programa se muestran con **badge**: píldora (`radius/999`), 24 px de alto, indicador de 6 px + etiqueta `Label/S`. **Nunca solo color**: siempre indicador + texto.

| Estado | Fondo | Texto | Referencia legada |
|---|---|---|---|
| Abierto | `surface/canvas` | `brand/primary` | ACTIVE · `#2563EB` |
| En revisión | `status/warning/background` | `status/warning/text` | ATTENTION · `#D97706` |
| Cerrado | `status/neutral/background` | neutral/800 | CLOSED · `#475569` |
| Error | `status/danger/background` | `status/danger/text` | ERROR · `#DC2626` |

> Nota: en las filas de la tabla de ejemplo «Abierto» aparece con `status/success`; confirmar con diseño cuál de las dos variantes es la oficial antes de implementar.

### Consulta estructurada (filtros)

- **UX-08.2** Agrupar los filtros bajo un título («Buscar programas») en una tarjeta con borde `border/subtle`, padding 24, radio 8.
- **UX-08.3** **Criterios principales** en la primera fila (ID programa · Especialidad · Fecha creación desde · Fecha creación hasta). **Criterios complementarios** en la segunda (Estado · N.º correcciones (mín.) · Evaluador) y las acciones al final.
- **UX-08.4** Acciones del filtro: **«Limpiar»** (secundaria) y **«Buscar»** (primaria), alineadas a la derecha.
- **UX-08.5** Rangos de fecha con etiquetas explícitas **Desde / Hasta**, formato `dd/mm/aaaa`.
- **UX-08.6** **Conservar los criterios de consulta** al reintentar, paginar o recuperarse de un error.
- **UX-08.7** Los filtros por período existentes (año / mes / semana) son recursos para vistas por período. **No añadirlos a Programa de auditorías** si ya se filtra por fecha de creación.

### Tabla densa

- **UX-08.8** Medidas: cabecera ≥ 48 px · fila ≥ 64 px · padding horizontal de celda 12–16 · texto `Body/Compact` 12/16.
- **UX-08.9** Columnas del ejemplo: ID programa · Especialidad · Fecha creación · N.º correcciones · Evaluador · Fecha evaluación · Estado · Acceso.
- **UX-08.10** **Cabeceras persistentes**; contenido **alineado a la izquierda**; **números de correcciones alineados a la derecha**.
- **UX-08.11** **Selección**: casilla por fila + «seleccionar página» en la cabecera.
- **UX-08.12** **El acceso es un enlace explícito** con etiqueta clara («Ingresar», «Ver auditorías»), no un icono ambiguo.
- **UX-08.13** La visibilidad, el orden y la fijación de una columna son **configurables por la persona usuaria** (ver sección 09).

### Paginación

- **UX-08.14** Mostrar el rango: «Mostrando 1–5 de 100 programas».
- **UX-08.15** Botones de página de **44 px** de alto y ancho mínimo 44; página actual en `brand/primary` con texto blanco; incluir «Anterior» / «Siguiente».
- **UX-08.16** **El rango y el tamaño de página deben coincidir con las filas reales.**

### Estados de resultado

- **UX-08.17** **Vacío sin coincidencias**: icono + «No encontramos programas» + sugerencia («Prueba otra especialidad o amplía el intervalo de fechas.») + acción **«Limpiar filtros»**. **Conservar filtros y encabezados.**
- **UX-08.18** **Primer uso**: «Aún no hay programas» y una acción de creación **solo si hay permiso**.
- **UX-08.19** **Carga con estructura estable** (esqueleto de filas): anunciar «Cargando programas…» de forma accesible. **No mostrar cero resultados durante la carga**; conservar el espacio y **no bloquear toda la pantalla**.

### Feedback

- **UX-08.20** **Error persistente junto a la región afectada**, con icono, título, explicación y acción **«Reintentar»** (ej.: «No se pudieron cargar los programas — Revisa tu conexión e inténtalo de nuevo. Los filtros se conservarán.»).
- **UX-08.21** Al reintentar, **conservar la búsqueda y la selección válida.**
- **UX-08.22** **Anunciar el mensaje** a tecnologías de apoyo; no depender solo del color.
- **UX-08.23** **Éxito**: «Cambios guardados». **Advertencia**: explicar la consecuencia antes de continuar.

---

## 09 · Selección y personalización de columnas

> Casuística de construcción · Columnas visibles, orden personalizable y una columna fija a elección. *(En el pie de lámina figura como «08 · 2/2»: es la segunda hoja de la sección Tablas.)*

### Reglas

- **UX-09.1** **Seleccionar columnas**: desde el botón **«Columnas»** (con contador, p. ej. «Columnas · 11») abrir un **selector de columnas** donde la persona elige cuáles se muestran y **aplica** los cambios con «Aplicar».
- **UX-09.2** El selector muestra el resumen **«N de N columnas visibles»** y un botón **«Restablecer»** que recupera la configuración predeterminada.
- **UX-09.3** **Orden personalizable**: la persona usuaria puede cambiar el orden de las columnas según su necesidad. **Esto no modifica los datos ni la ordenación de los registros.**
- **UX-09.4** **Una columna estática**: permitir **fijar una columna a elección**. Debe **permanecer visible al desplazarse horizontalmente**. Se puede **cambiar** la columna fijada o **liberarla**.
- **UX-09.5** **Criterio de construcción**: combinar selección, reordenamiento y fijación **sin desalinear cabeceras y celdas**.
- **UX-09.6** Ofrecer **controles accesibles, sin depender únicamente de arrastrar** (p. ej. botones de subir/bajar o alternativa de teclado).
- **UX-09.7** Controles de contexto de la tabla: selector de cantidad de registros («Mostrar 11 registros de 1000»), paginación con el texto «Mostrando registros del 1 al 9 de un total de 100 registros» y acciones externas («Ver Power BI») ubicadas fuera de la rejilla.
- **UX-09.8** Cabeceras en MAYÚSCULAS cortas y abreviadas cuando hay muchas columnas (p. ej. «ÁREA (REC.)», «DIVISIÓN (REC.)»); el nombre completo vive en el selector de columnas.
- **UX-09.9** El texto largo (p. ej. «Comentario») se **trunca con puntos suspensivos** en la celda; el contenido completo debe estar disponible en el detalle.

### Acceso a todas las columnas

**Sí**

- **UX-09.10** **En ancho reducido**: scroll horizontal con foco y cabeceras asociadas, **o** una **ficha accesible con todos los datos**. **Mantener el tamaño del texto** y un **acceso explícito al detalle**.

**No**

- **UX-09.11** **No usar el verde de marca como badge de éxito**, no usar **amarillo brillante como texto**, ni usar **solo un icono para errores**.
- **UX-09.12** **No mezclar un fallo de red con una lista legítimamente vacía.** Cada situación tiene su propio mensaje y salida.

---

## 10 · Plantilla aplicada y gobernanza

> Programa de auditorías a 1440 px. Ejemplo completo del estándar; **no sustituye ni modifica** las pantallas de origen.

### Plantilla de pantalla · Programa de auditorías (desktop)

Especificación: **1440 px · sidebar 272 · margen 32 · gutter 24 · 12 columnas**.

- **UX-10.1** **Orden de lectura** (y de composición) de una pantalla:
  1. Navegación y contexto global.
  2. Ruta (breadcrumb), título y explicación breve.
  3. Filtros en tarjeta independiente.
  4. Conteo y tamaño de página.
  5. Tabla, estados y acceso por fila.
  6. Rango y paginación.
- **UX-10.2** **Barra de aplicación** de 80 px con el control de navegación (44 × 44), el nombre del contexto («Gestión de auditorías») y, a la derecha, avisos («2 avisos»), identidad de usuario (avatar con iniciales) y nombre.
- **UX-10.3** **Ruta de navegación** sobre el título con el formato «Grupo / Pantalla» (p. ej. «Planificación / Programa de auditorías»), en `Label/S`.
- **UX-10.4** **Encabezado de pantalla**: un título `Heading/XL` + una descripción breve en `Body/S` que diga qué se puede hacer («Consulta los programas, revisa su estado y accede a las auditorías de cada especialidad.»).
- **UX-10.5** **Filtros en una tarjeta independiente**, separada de la tabla.
- **UX-10.6** **Resumen de consulta**: título de la lista («Programas registrados») a la izquierda y selector «Mostrar [N] de 100 programas» a la derecha.
- **UX-10.7** Espaciado: **secciones separadas 24 px**; **padding de tarjeta 24 px**.
- **UX-10.8** **Labels siempre visibles.** Los controles de una misma fila **se alinean por su base**.
- **UX-10.9** Indicar la **frescura de los datos** al pie de la tabla: «Datos de ejemplo · Actualizado el dd/mm/aaaa · hh:mm».

### Gobernanza

- **UX-10.10** **Roles**:
  - **Producto** define el problema y los permisos.
  - **Diseño** mantiene tokens, anatomías y variantes.
  - **Desarrollo** implementa semántica, teclado y responsive.
  - **QA** valida estados, contenido y accesibilidad.
- **UX-10.11** **Flujo de cambio**: solicitar → revisar evidencia → probar → aprobar → publicar.
- **UX-10.12** **Registrar en cada cambio**: responsable, fecha, versión, impacto y plan de migración.

### Evolución sin duplicación

- **UX-10.13** **Usar un rol o patrón existente antes de crear uno nuevo.**
- **UX-10.14** Una **excepción** debe justificar por qué no encaja, **incluir evidencia y una fecha de revisión**.
- **UX-10.15** `Kit/` conserva el contrato **Tone / State / Status**. Convertir sus frames en variantes **después de revisar el manual**; **no crear paletas ni estilos paralelos**.

### Checklist · antes de entregar una pantalla

**Sistema**

- [ ] Tokens semánticos y estilos vinculados
- [ ] Retícula y sidebar 272/80 documentados
- [ ] Componentes y excepciones identificados

**Contenido y estados**

- [ ] Datos y conteos consistentes
- [ ] Vacío, carga, error y éxito definidos
- [ ] Permisos y acciones destructivas revisados

**Accesibilidad y adaptación**

- [ ] Contraste verificado por pareja
- [ ] Foco, teclado y objetivos ≥ 44 px
- [ ] Móvil y acceso a todas las columnas

---

## 11 · Biblioteca nativa · Componentes NOVA

> «Componentes para construir pantallas». *(En el archivo el frame se titula «11» pero la numeración interna de lámina es «10 · Biblioteca Nativa».)*

### Reglas

- **UX-11.1** **Construir pantallas con los componentes locales del kit NOVA** (`NOVA/…`) y no con cajas sueltas. Las muestras de las secciones 06–08 están conectadas a estos componentes.
- **UX-11.2** **Cambiar Tone, State o Status** y **editar las propiedades de texto desde cada instancia**; no desvincular ni redibujar el componente.
- **UX-11.3** Los componentes representan **estados visuales, sin interacciones de prototipo** (la interacción se define en implementación).
- **UX-11.4** El **campo «Default»** conserva su estructura de instancia heredada (ITC Avant Garde Gothic Std Book) y **se mantiene fuera de esta biblioteca nativa**; los campos Focus / Error / Disabled sí son nativos.
- **UX-11.5** Usar siempre las **variables NOVA** y las **propiedades de texto** de cada componente; no fijar colores ni textos a mano.

### Catálogo de componentes

| Componente | Variantes | Propiedades / estados |
|---|---|---|
| `NOVA/Button` | 7 | Tone = Primary · Secondary · Danger; State = Default · Hover · Pressed · Focus · Disabled (Primary tiene los 5 estados; Secondary y Danger solo Default) |
| `NOVA/Field` | 3 | State = Focus · Error · Disabled |
| `NOVA/Checkbox` | 3 | State = Unchecked · Checked · Disabled |
| `NOVA/NavItem` | 2 | State = Default · Selected |
| `NOVA/AreaCard` | 1 muestra | State = Default |
| `NOVA/Badge` | 4 | Status = Abierto · En revisión · Cerrado · Error |
| `NOVA/Pagination` | 1 muestra | State = Default |
| `NOVA/Alert` | 1 muestra | Status = Error |

### Estado de conversión

- **UX-11.6** Los frames `Kit/` son **muestras atómicas editables**; su conversión definitiva a variantes se realiza **después de revisar el manual** (ver UX-10.15).

---

## 12 · Estados · Sistema global y matriz (1/2)

> Sistema transversal de colores para estados · **Aplicable a todos los sistemas y módulos**.

### Principio de homologación

**Un mismo significado funcional debe conservar el mismo color en NOVA.**

### Regla UX central

- **UX-12.1** **El color comunica la categoría; la etiqueta textual conserva el estado específico.** La categoría define el color, **no reemplaza el nombre original** del estado.
- **UX-12.2** Los **estados ambiguos** se resuelven **según su significado y transición funcional, no solo por su nombre**.
- **UX-12.3** Cada estado se muestra con **indicador de categoría + etiqueta textual** (barra/punto de color + texto), nunca solo color (ver UX-03.6).

### Global Status Color System · 6 categorías

| Categoría | Color | Cuándo usarla | Estados típicos |
|---|---|---|---|
| **Neutral / Sin iniciar** | `#7BA4DF` ¹ | Sin acción iniciada o sin resultado operativo que comunicar. | Borrador · Creado · Nuevo · Guardado · No aplica |
| **Pendiente / Requiere atención** (ATTENTION) | `#D97706` | Existe una acción, validación o decisión pendiente. | Pendiente · En revisión · Observado · Por aprobar · Por vencer |
| **En proceso / Activo** (ACTIVE) | `#2563EB` | El trabajo está en marcha o el elemento está habilitado para operar. | En curso · En trámite · En ejecución · En atención · Asignado |
| **Conforme / Completado** (SUCCESS) | `#16A34A` | El resultado esperado se alcanzó o la condición es satisfactoria. | Aprobado · Completado · Finalizado · Firmado · Vigente |
| **Rechazado / Incumplimiento** (ERROR) | `#DC2626` | El resultado es negativo o se incumplió una condición. | Rechazado · Vencido · No ejecutada · No eficaz |
| **Cerrado / No vigente** (CLOSED) | `#475569` | El elemento fue retirado o ya no participa del flujo operativo. | Cancelado · Eliminado · Archivado · Inactivo · Deshabilitado |

¹ En el frame la muestra está rotulada «#64748B» pero el valor aplicado es `#7BA4DF`; **confirmar con diseño cuál es el valor oficial** de la categoría Neutral.

### Status Mapping Matrix · 1/2 — «Homologación de estados identificados en ocho sistemas»

Cada fila: **estado original → categoría**. Fondo de fila con el color de fondo de la categoría y barra de 3 px con el color funcional.

**Categoría SUCCESS** (`#16A34A`; fondo `status/success/background`, texto `status/success/text`)

- Aprobado / Aprobada
- Activo / Activa
- Completado / Completada
- Conforme
- Culminado
- Eficaz
- Ejecutada
- Finalizado / Finalizada
- Firmado / Firmado externo / Firmado interno
- Justificada
- Publicado (versión #)
- Vigente / Vigentes
- Saldo recibido
- Disponible *
- Recibido
- Confirmación / Confirmado *
- Participación confirmada
- Liquidado · Liquidado (estado final)
- Documentado *
- Atendida
- En Destino

**Categoría ACTIVE** (`#2563EB`; fondo `surface/canvas`, texto `brand/primary`)

- En curso / En Curso
- En ejecución / En ejecucion
- En proceso
- En trámite
- En atención
- Asignado / Asignada
- Abierto / Abierta
- Modificada / Modificado
- Reprogramada
- Registrada
- Subido
- Corregido / Corregida
- Recepción *
- Seguimiento
- Enviada / Enviado *
- En cierre

**Categoría ATTENTION** (`#D97706`; fondo `status/warning/background`, texto `status/warning/text` = warning/900)

- Pendiente
- Por aprobar / Por firmar / Por confirmar
- Por justificar / Por completar / Por corregir
- Por cerrar / Por ejecutar / Por subir
- Por evaluar / En evaluación *
- En revisión
- En espera
- Programado *
- Agendado *
- Sin señal *
- Ensaque (por enviar)
- Por atender
- Observado / Observada
- Devuelto
- Pendiente de revisión
- Por vencer
- Con alerta
- Suspendido / Suspendida *
- Validación archivo *
- Salió de origen *
- En cola
- Por Autorizar
- Confirmado (pendiente)

**Categoría ERROR** (`#DC2626`; fondo `status/danger/background`, texto `status/danger/text`)

- Incumplimiento
- Desconectado

> **\*** Estado **ambiguo**: su categoría se asignó por su significado y transición funcional (ver UX-12.2). Ejemplos: «Disponible» (habilitado para operar, pero se trata como éxito), «Programado/Agendado» (aún no ocurre → atención), «Recepción/Enviada» (movimiento en curso → activo).

### Reglas derivadas de la matriz

- **UX-12.4** Aplicar **la misma categoría a estados equivalentes de cualquier módulo** aunque el nombre cambie (p. ej. «Aprobado», «Conforme» y «Culminado» son SUCCESS).
- **UX-12.5** Los estados con prefijo **«Por …»** (por aprobar, por firmar, por cerrar, por vencer…) **siempre son ATTENTION**: hay una acción pendiente.
- **UX-12.6** Los estados **«En …»** de trabajo en marcha (en curso, en trámite, en proceso, en atención, en cierre) son **ACTIVE**; las excepciones («En revisión», «En espera», «En cola», «En evaluación») son **ATTENTION** porque esperan una decisión.
- **UX-12.7** Un estado **final y positivo** (Liquidado, Finalizado, Vigente) es **SUCCESS**; un estado **final negativo** (Rechazado, Vencido, No eficaz, Incumplimiento) es **ERROR**; un estado **retirado del flujo** (Cancelado, Archivado, Inactivo) es **CLOSED**.
- **UX-12.8** Al agregar un estado nuevo: identificar su significado funcional → elegir la categoría → **conservar el nombre original como etiqueta** → registrarlo en la matriz.

---

## 13 · Estados · Matriz e indicadores operativos (2/2)

> Continuación del sistema transversal de estados (en la lámina figura como «12 · 2/2»). Aplicable a todos los sistemas y módulos.

### Status Mapping Matrix · 2/2

Las reglas UX-12.1 a UX-12.8 siguen vigentes. Estados adicionales y su categoría:

**NEUTRAL** (`#7BA4DF`; fondo `rgba(123,164,223,0.15)`, texto `status/neutral/text`)

- Borrador · Sin iniciar · Solicitado · Creado / Creada · Nuevo / Nuevo ingreso · Guardado · No aplica · Sin convoy

**ACTIVE** (`#2563EB`)

- Usado (Asignado) · Marcado

**SUCCESS** (`#16A34A`)

- En plazo · En marcha · Conectado

**ATTENTION** (`#D97706`)

- Convoy Guardado · Conectado parcial * · Creación pendiente · Pendiente de aprobación · **Por vencer / Vencido** (ATTENTION / ERROR, ver UX-13.3)

**ERROR** (`#DC2626`)

- Detenido · Rechazado / Rechazada · Archivo rechazado · Vencido · No ejecutada · No eficaz · Creación rechazada · Malogrado (inactivo) * · Desconectado * · Incompleto *

**CLOSED** (`#475569`; fondo `status/neutral/background`)

- Anulado · Archivado · Cancelado / Cancelada · Eliminado / Eliminados · Inactivo · Deshabilitado · Cerrado / Cerrada · Expulsado (Bloqueado) *

> **\*** Estado ambiguo resuelto por su significado funcional (UX-12.2).

### Reglas derivadas

- **UX-13.1** Los estados **de conexión** se mapean por grado: **Conectado → SUCCESS**, **Conectado parcial → ATTENTION**, **Desconectado → ERROR**.
- **UX-13.2** Los estados **«En plazo» / «En marcha»** (cumplimiento de tiempo o de operación normal) son **SUCCESS**; **«Detenido»** es **ERROR**.
- **UX-13.3** **«Por vencer / Vencido»** cambia de categoría según la **transición**: mientras **no ha vencido** es **ATTENTION**; **al vencer** pasa a **ERROR**. No fijar un único color a esa etiqueta.
- **UX-13.4** Los estados de **creación** siguen su avance: **Creación pendiente → ATTENTION**, **Creación rechazada → ERROR**, **Creado → NEUTRAL**.
- **UX-13.5** Estados de **bloqueo/anulación** del elemento («Anulado», «Expulsado (Bloqueado)») son **CLOSED**.
- **UX-13.6** Estados de **archivo/carga** («Archivo rechazado») son **ERROR**; «Validación archivo» es **ATTENTION** (ver 12).

### Operational State Indicators (indicadores operativos)

> Sistema de representación visual mediante **iconografía** para identificar **etapas, condiciones y tratamientos específicos** de los procesos operativos. *(La lámina incluye dos imágenes de ejemplo de estos indicadores cuyo contenido gráfico no se transcribe aquí.)*

**Reglas de aplicación**

- **UX-13.7** **Utilizar iconos representativos del significado funcional del estado.**
- **UX-13.8** **Mantener una tonalidad cromática uniforme** para los estados pertenecientes a una misma familia operativa.
- **UX-13.9** **Conservar siempre la etiqueta textual del estado** (el icono nunca va solo).
- **UX-13.10** **Incorporar valores complementarios** cuando sean relevantes para la interpretación (temperatura, rangos, etc.).
- **UX-13.11** **No utilizar los colores globales para representar etapas operativas que no correspondan a su significado semántico.** Los colores de la matriz (neutral, atención, activo, éxito, error, cerrado) están reservados a su significado; las etapas operativas propias del proceso se representan con iconografía y su propia familia cromática.

---

## Anexo · Inconsistencias detectadas en el archivo (confirmar con diseño)

| # | Dónde | Detalle |
|---|---|---|
| 1 | Lám. 12 | La muestra de la categoría *Neutral / Sin iniciar* está rotulada «#64748B», pero el color aplicado es `#7BA4DF`. |
| 2 | Lám. 08 | El estado «Abierto» aparece con `status/success` en las filas de la tabla, pero con `surface/canvas` + `brand/primary` en el badge de la leyenda (equivale a ACTIVE `#2563EB` en la matriz global). |
| 3 | Lám. 05 / 07 | Las pantallas actuales usan sidebar 266/64 px; el estándar adoptado es 272/80 px. |
| 4 | Lám. 02 | La rampa neutral figura como «Blue» en el original; aquí se normaliza como `color/neutral/*`. |
| 5 | Numeración | Los títulos de los frames en Figma no coinciden con el número interno de lámina (p. ej. el frame «11 · Biblioteca nativa» muestra «10», el frame «13» muestra «12 · 2/2», el frame «09» muestra «08 · 2/2»). |
| 6 | Lám. 12–13 | Algunas etiquetas de estado de la matriz usan la fuente *Inter* en lugar de ITC Avant Garde Gothic Std (regla UX-04.1). |
