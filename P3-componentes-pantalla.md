# P3 — Input, Card y pantalla de prueba

- [Input: 5 estados](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-2) — Default, Focus, Filled, Error, Disabled. Label, Placeholder, Helper, Show helper y Show icon. El estado Error tiene un mensaje visible independiente del helper: «Ingrese un DNI de 8 dígitos» y señal de advertencia.
- [Muestras de Input](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2010-31) — instancias con contenidos diferenciados por estado.
- [Card: 2 layouts](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-53) — Vertical/Horizontal, Show image, Show actions; instancias de Button, radio lg y Elevation/1. Imagen representada por marcador de iniciales, oculto en pantalla final.
- [Reservar cita](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-98) — 390×844, auto layout vertical, padding 24, gap 16.

| Elemento | Componente / variante | Tokens aplicados |
|---|---|---|
| Frame | Reservar cita | bg/secondary, space/24, space/16 |
| Título | Heading/H1 | text/primary |
| Paciente | Input Default | bg/surface, text/primary, text/muted, border/default, radius/md |
| DNI | Input Error | bg/surface, feedback/error, text/muted, radius/md |
| Fecha | Input Default + icono | bg/surface, border/default, text/link, radius/md |
| Dra. Rojas y Dr. Quispe | Card Horizontal | bg/surface, radius/lg, space/12, Elevation/1 |
| Elegir | Button Primary Default | bg/primary, text/on-primary, radius/md, space/12, space/24 |
| Ver perfil | Button Ghost Default | text/link, radius/md, space/12, space/24 |
| Confirmar | Button Primary Default Fill | bg/primary, text/on-primary, radius/md, space/44 |

Auditoría programática final: **0 rellenos o trazos sólidos sin vínculo de variable** en el árbol de la pantalla; el efecto de elevación usa un estilo. El título usa Inter Bold. La captura del panel Selection colors debe hacerse manualmente; no se inventó una captura.

## Anidamiento

[Prueba real en Figma](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2006-30). Se desacopló una copia de Card, no la pantalla final. Antes, ambas tenían botones de radio 8. Tras cambiar los maestros Button Primary y Ghost a radio 12, **ambas** tarjetas mostraron botones de radio 12: desacoplar Card no desacopla automáticamente sus instancias Button. Se restauró 8. Como control adicional se modificó el radio maestro de Card: normal 12→4, desacoplada permaneció en 12. Se restauró 12. Desacoplar rompe la relación con el maestro Card, no necesariamente cada componente anidado.

## Variante o boolean

Con una variante Icon sí/no, 3×4×2 = 24 variantes; con una propiedad boolean, 3×4 = 12. Se eligió boolean porque solo cambia visibilidad. El intercambio de icono se hace con instance swap. Card necesita Layout como variante porque modifica estructura, orientación y distribución, no únicamente visibilidad.

## Revisión de accesibilidad con IA

La IA revisó una captura real de la pantalla de Figma. Correcto: texto de error explícito además de rojo (1.4.1), etiquetas visibles, controles de 44 px (2.5.8), contrastes calculados por encima de mínimos. Corrección: afirmar que no existían colores sin token era prematuro: la primera auditoría detectó el relleno del calendario; se vinculó al token text/link y se comprobó cero rellenos/trazos sin vínculo. La IA inicialmente supuso que desacoplar Card rompería también Button; la medición demostró lo contrario. Otro detalle real detectado después: el foco primario azul sobre azul necesitaba separación visual, por lo que se incorporó una banda blanca. No se afirma cumplimiento WCAG total: el prototipo no prueba interacción por teclado ni lectores de pantalla; falta prueba manual.