# P1 — Fundamentos y design tokens

## Inventario

| Categoría | Valores encontrados | N.° variantes | Propuesta |
|---|---|---:|---|
| Azules de marca y enlace | #2B7BD6, #1A73E8, #3D8BFD | 3 | #1D4ED8 |
| Grises de texto | #222222, #1A1A1A, #333333, #9E9E9E | 4 | #1A1A1A, #666666 |
| Bordes | #D9D9D9, #CCCCCC | 2 | #767676 |
| Tamaños | 13, 14, 15, 17, 18, 22, 26, 30 | 8 | 12, 14, 16, 20, 24, 32, 40 |
| Radios | 4, 6, 8, 12 | 4 | 4, 8, 12 |
| Estados rojo/verde | #E53935, #43A047 | 2 | #B91C1C, #15803D |

Se elimina la dispersión de colores, tamaños y radios arbitrarios. Los nombres semánticos permiten que cada valor tenga una función consistente.

## Contraste

Ratios calculados mediante la fórmula de luminancia relativa WCAG sRGB (sin redondear para decidir cumplimiento). Los enlaces llevan a cada prueba WebAIM. **No se pudo ejecutar su interfaz JavaScript ni obtener capturas de WebAIM; el estudiante debe abrir los enlaces y guardar las capturas auténticas.** No afirmar que estas mediciones se hicieron en WebAIM.

| Combinación | Antes (texto/fondo) | Ratio | Umbral | ¿Cumple? | Después | Ratio | ¿Cumple? |
|---|---|---:|---:|---|---|---:|---|
| Reservar | [FFFFFF/2B7BD6](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=2B7BD6) | 4.28:1 | 4.5:1 | No | [FFFFFF/1D4ED8](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=1D4ED8) | 6.70:1 | Sí |
| Confirmar | [FFFFFF/1A73E8](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=1A73E8) | 4.51:1 | 4.5:1 | Sí | [FFFFFF/1D4ED8](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=1D4ED8) | 6.70:1 | Sí |
| Cancelar | [FFFFFF/E53935](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=E53935) | 4.23:1 | 4.5:1 | No | [FFFFFF/B91C1C](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=B91C1C) | 6.47:1 | Sí |
| Disponible | [FFFFFF/43A047](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=43A047) | 3.30:1 | 4.5:1 | No | [FFFFFF/15803D](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=15803D) | 5.02:1 | Sí |
| Título 1 | [222222/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=222222&bcolor=FFFFFF) | 15.91:1 | 4.5:1 | Sí | [1A1A1A/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=1A1A1A&bcolor=FFFFFF) | 17.40:1 | Sí |
| Título 2 | [1A1A1A/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=1A1A1A&bcolor=FFFFFF) | 17.40:1 | 4.5:1 | Sí | [1A1A1A/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=1A1A1A&bcolor=FFFFFF) | 17.40:1 | Sí |
| Título 3 | [333333/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=333333&bcolor=FFFFFF) | 12.63:1 | 4.5:1 | Sí | [1A1A1A/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=1A1A1A&bcolor=FFFFFF) | 17.40:1 | Sí |
| Ayuda | [9E9E9E/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=9E9E9E&bcolor=FFFFFF) | 2.68:1 | 4.5:1 | No | [666666/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=666666&bcolor=FFFFFF) | 5.74:1 | Sí |
| Borde 1 | [D9D9D9/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=D9D9D9&bcolor=FFFFFF) | 1.41:1 | 3:1 | No | [767676/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=767676&bcolor=FFFFFF) | 4.54:1 | Sí |
| Borde 2 | [CCCCCC/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=CCCCCC&bcolor=FFFFFF) | 1.61:1 | 3:1 | No | [767676/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=767676&bcolor=FFFFFF) | 4.54:1 | Sí |
| Enlace | [3D8BFD/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=3D8BFD&bcolor=FFFFFF) | 3.33:1 | 4.5:1 | No | [1D4ED8/FFFFFF](https://webaim.org/resources/contrastchecker/?fcolor=1D4ED8&bcolor=FFFFFF) | 6.70:1 | Sí |

El azul #2B7BD6 de Reservar parece adecuado, pero queda por debajo del umbral (4.28:1). #1A73E8 de Confirmar sí cumple por un margen pequeño (4.51:1); también cumplen los tres títulos. Las otras siete relaciones originales fallan.

| Relación | Contraste calculado | Umbral |
|---|---:|---:|
| [Hover blanco/azul oscuro](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=1E40AF) | 8.72:1 | 4.5:1 |
| [Texto deshabilitado sobre gris](https://webaim.org/resources/contrastchecker/?fcolor=666666&bcolor=F5F5F5) | 5.27:1 | 4.5:1 |
| [Enlace azul sobre azul claro](https://webaim.org/resources/contrastchecker/?fcolor=1D4ED8&bcolor=DBEAFE) | 5.49:1 | 4.5:1 |
| [Foco sobre blanco](https://webaim.org/resources/contrastchecker/?fcolor=1D4ED8&bcolor=FFFFFF) | 6.70:1 | 3:1 |
| [Borde sobre fondo gris](https://webaim.org/resources/contrastchecker/?fcolor=767676&bcolor=F5F5F5) | 4.17:1 | 3:1 |
| [Marca temporal](https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=0F766E) | 5.47:1 | 4.5:1 |
| [Error sobre gris](https://webaim.org/resources/contrastchecker/?fcolor=B91C1C&bcolor=F5F5F5) | 5.93:1 | 4.5:1 |


## Tokens semánticos

| Token | Alias | Hexadecimal |
|---|---|---|
| `color/bg/primary` | `blue/700` | `#1D4ED8` |
| `color/bg/surface` | `neutral/0` | `#FFFFFF` |
| `color/bg/secondary` | `neutral/100` | `#F5F5F5` |
| `color/text/primary` | `neutral/900` | `#1A1A1A` |
| `color/text/muted` | `neutral/600` | `#666666` |
| `color/text/on-primary` | `neutral/0` | `#FFFFFF` |
| `color/border/default` | `neutral/400` | `#767676` |
| `color/border/focus` | `blue/700` | `#1D4ED8` |
| `color/feedback/error` | `red/700` | `#B91C1C` |
| `color/feedback/success` | `green/700` | `#15803D` |
| `color/bg/hover` | `blue/800` | `#1E40AF` |
| `color/bg/subtle` | `blue/100` | `#DBEAFE` |
| `color/text/link` | `blue/700` | `#1D4ED8` |
| `color/border/strong` | `blue/700` | `#1D4ED8` |
| `color/bg/disabled` | `neutral/100` | `#F5F5F5` |
| `color/text/disabled` | `neutral/600` | `#666666` |

Las muestras están vinculadas a variables en [Fundamentos](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2003-32). Los componentes usan el significado `color/bg/primary`, no un código ni una escala concreta. Un hexadecimal exige cambios manuales; `blue/700` responde a cambios de valor pero acopla el componente a una familia específica. El alias semántico puede apuntar a otro primitivo o variar por modo Dark sin modificar los componentes; no se implementó un modo Dark porque el enunciado solo pide explicarlo.

## Escalabilidad

Prueba ejecutada en Figma: `blue/700` pasó de #1D4ED8 a #0F766E. El rectángulo `color/bg/primary` conservó el mismo alias y su relleno cambió automáticamente. También se actualizaron foco, enlace y muestras de espaciado. Contraste con blanco: 5.47:1, superior a 4.5:1. Se restauró #1D4ED8. Las capturas antes/después se visualizaron en la sesión del asistente; para el repositorio se deben exportar de nuevo al repetir la prueba. Los textos de códigos hexadecimales son etiquetas documentales estáticas; actualizar manualmente si se cambia la marca de forma permanente.

Propuesta IA: se aceptaron los colores que superan los umbrales calculados; se rechazó la afirmación del prototipo de que todos cumplían. La validación WebAIM visual sigue pendiente.

![Primitives originales](img/primitives.png)
![Tokens iniciales corregidos por el estudiante](img/tokens-iniciales.png)

Las capturas anteriores muestran las 10 variables y 10 alias originales; posteriormente se añadieron 6 alias, visibles en Figma.