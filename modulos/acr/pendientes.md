# Pendientes · Módulo ACR

Ordenados por prioridad para aterrizar el documento: el módulo sale primero y después cada sistema de origen se adapta a él, así que lo que los orígenes necesitan para adaptarse va primero.

## Dónde se retomó (04/12/2026)
Los puntos 8 a 17 de la revisión V0.1 están resueltos (D-21 a D-35). El siguiente es el punto 18 (¿el Coordinador ACR tiene la pantalla Mis pendientes?). Propuesta presentada al analista y sin confirmar: el Coordinador ACR no tiene la pantalla P02; sus pendientes están en la tarjeta y el filtro Mis pendientes de la bandeja (RN-ACR-32); si tiene también el perfil de Coordinador evaluador o de Responsable de acción, la ve por ese perfil; y participa en CU-ACR-12 solo por las notificaciones. Después siguen los puntos 19 a 26 en orden. Definiciones adoptadas del contrato de Calidad por confirmar: B-41 (entre ellas, el campo que hace de título del hallazgo). Si el Owner confirma la integración directa de SIGTASA SSOMA (BK-03), se registra como decisión nueva y se revisan D-01, D-09, D-21 y D-27.

## Prioridad alta · Lo que los orígenes necesitan para adaptarse

| ID | Tema | Qué falta | Estado |
|---|---|---|---|
| PA-01 | Guía de adaptación por origen | Por cada sistema de origen: qué debe enviar, qué recibe, qué pantallas o reglas cambia, qué conserva y qué puntos del Anexo B lo afectan (ficha de la guía, sección 4.1, fila "Adaptación requerida") | Abierto |
| PA-02 | Contrato de integración cerrado | Correspondencia campo por campo por origen, errores del contrato con motivo y literal, versión del contrato, idempotencia y qué hace el origen ante un rechazo | Abierto |
| PA-03 | Validación con los dueños de cada origen | Llevar a cada origen los puntos del Anexo B que le afectan, en especial B-02 plazos (Auditorías y Calidad), B-04 SSOMA directo (Owner de Incidentes y Accidentes), B-06 reprogramación, B-09 gatillador de SHO | Abierto |
| PA-04 | Puntos no bloqueantes de la revisión V0.1 | Los 19 puntos de la tabla siguiente; los puntos 8 a 17 están resueltos y quedan 9 | Abierto |

## Puntos no bloqueantes de la revisión V0.1

Detalle con citas en `revisiones/revision-directriz-v0.1.md`; la numeración es la de esa revisión.

| N.º | Tema | Pregunta para el área funcional | Estado |
|---|---|---|---|
| 8 | Datos del Anexo de incidentes y accidentes de SSOMA | ¿Dónde se guardan y se precargan los datos que envía SSOMA? ¿Dónde se guarda el vínculo al evento original? | Resuelto 04/12/2026 (D-21); el contrato queda en B-37 |
| 9 | Numeración del código `ACR-AAAA-NNN` | ¿Es consecutiva por año, global o por origen? ¿Qué pasa al superar 999? | Resuelto 04/12/2026 (D-22) |
| 10 | Estado "Plazo por definir" | ¿Puede existir un origen sin plazo? Si no, ¿se elimina ese estado? | Resuelto 04/12/2026 (D-23) |
| 11 | Filtro "Mis pendientes" de la bandeja | ¿Qué expedientes lista para cada perfil? | Resuelto 04/12/2026 (D-24) |
| 12 | Exportación por el Responsable de acción | ¿Puede exportar la bandeja? | Resuelto 04/12/2026 (D-25) |
| 13 | Clasificaciones que activan secciones | ¿Qué valores activan la sección Avería y el Anexo de incidentes y accidentes? | Resuelto 04/12/2026 (D-26) |
| 14 | Campos del Anexo de incidentes y accidentes | ¿Son 22 o 24 campos, y cuáles? | Resuelto 04/12/2026: el Anexo sale del alcance (D-26) |
| 15 | Cambio manual del nivel de un porqué | ¿El actor puede cambiarlo a mano? Si no, ¿cuándo se muestra el mensaje? | Resuelto 04/12/2026 (D-31) |
| 16 | Sustento de la validación de causa | ¿Una causa Descartada exige sustento? ¿Basta la evidencia sin sustento en una Verificada? | Resuelto 04/12/2026 (D-32) |
| 17 | Estados para designar el verificador | ¿En qué estados lo designan o modifican el Responsable del ACR y el Coordinador? | Resuelto 04/12/2026 (D-33) |
| 18 | Mis pendientes del Coordinador ACR | ¿El Coordinador ACR tiene esa pantalla? | Abierto |
| 19 | Botones por progreso de la acción | ¿Qué botones se muestran en cada progreso, en especial en Pendiente de envío? | Abierto |
| 20 | Aviso "plazo referencial de ACR vencido" | ¿Cuándo se dispara y a qué perfil llega? | Abierto |
| 21 | Carga de evidencia con envío directo | ¿Desde qué botón o pantalla se abre y quién la usa? | Abierto |
| 22 | Límites de archivos de evidencia | ¿Se rechaza toda la carga o solo el archivo inválido? ¿Qué ve el usuario? | Abierto |
| 23 | Origen sin niveles de revisión | ¿La evidencia queda Presentada o no se envía? ¿Cómo se completa la acción? | Abierto |
| 24 | Plan de acción del Responsable de acción | ¿Ve todas las acciones del plan o solo las suyas? | Abierto |
| 25 | Retraso de acciones cumplidas antes o no vencidas | ¿Qué retraso se muestra y cuánto aporta al acumulado? | Abierto |
| 26 | Falla del retorno al origen | ¿Hay reintentos automáticos antes del manual? ¿A quién se muestra el error? | Abierto |

## Prioridad media · Profundidad al nivel de Vales

| ID | Tema | Hoy | Vales | Estado |
|---|---|---|---|---|
| PM-01 | Eventos de dominio con su contenido | 17 | 29 | Abierto |
| PM-02 | Requisitos no funcionales | 35 | 63 | Abierto |
| PM-03 | Un diagrama de flujo por caso de uso | 5 | 18 | Abierto |
| PM-04 | Bandeja partida en casos propios (buscar, filtrar, limpiar, paginar, exportar) | 22 casos | 25 casos | Abierto |
| PM-05 | Capítulo 9 con capturas por perfil, patrones responsive y archivos de referencia | Inventario | Completo | Abierto |

## Prioridad baja · Cierre formal

| ID | Tema | Estado |
|---|---|---|
| PB-01 | Contrastar las fuentes que faltan: transcripciones de reuniones, presentación de alcance, documento funcional y DBML de Calidad | Abierto |
| PB-02 | Nueva revisión con la directriz sobre la V0.2 y verificación de consistencia | Abierto |
| PB-03 | Formato final: estilos NOVA en el Word, PDF, estados con nombre visible en los diagramas | Abierto |
| PB-04 | Ronda de aprobaciones (Owner, Líder Técnica, Arquitecto, Jefe de Aplicaciones) y certificación del modelo por el administrador de base de datos | Abierto |
