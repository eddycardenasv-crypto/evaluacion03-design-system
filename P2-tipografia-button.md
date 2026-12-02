# P2 — Tipografía, espaciado y Button

## Escala modular

Base 16, razón 1.25. 16×1.25 = 20; 16×1.25² = 25; 16×1.25³ = 31.25; 16×1.25⁴ = 39.0625. Se adoptan 20, 24, 32 y 40 para aproximarse a una rejilla de 4 px; no son redondeos al entero más cercano. El interlineado en múltiplos de cuatro mantiene el ritmo vertical.

| Original | Estilo asignado | Justificación |
|---:|---|---|
| 13 | Caption 12/16 | Texto auxiliar |
| 14 | Body/Regular 14/20 | Lectura normal |
| 15 | Body/Medium 14/20 | Etiqueta de acción, escala coherente |
| 17 | Body/Large 16/24 | Lectura principal |
| 18 | Heading/H3 20/28 | Subtítulo |
| 22 | Heading/H3 20/28 | Encabezado menor |
| 26 | Heading/H2 24/32 | Encabezado de sección |
| 30 | Heading/H1 32/40 | Título de pantalla |

Estilos Inter: Heading/Display 40/48 Bold, Heading/H1 32/40 Bold, Heading/H2 24/32 Semi Bold, Heading/H3 20/28 Semi Bold, Body/Large 16/24 Regular, Body/Regular 14/20 Regular, Body/Medium 14/20 Medium, Caption 12/16 Regular. El DOCX no enumera los ocho nombres exactos del laboratorio, por lo que se adoptó esta nomenclatura coherente. Spacing: 4, 8, 12, 16, 20, 24, 32, 40, 44, 48 px. Radius: sm=4, md=8, lg=12. Elevation/1: sombra y=2, blur=8, negro al 10%.

## Diagnóstico

| Problema | Consecuencia | Corrección |
|---|---|---|
| Ancho fijo 120 | Recorta texto largo | Hug contents |
| Alto fijo 32 | Menos área cómoda de interacción (aunque supera 24) | 44 px vinculado |
| Color literal #2B7BD6 | Cambios dispersos y contraste insuficiente | Alias semántico primary |
| Contraste 4.28:1 | Texto menos legible | 6.70:1 |
| Texto 15 fuera de escala | Jerarquía inconsistente | Body/Medium 14/20 |
| Radio 6 arbitrario | Bordes inconsistentes | radius/md 8 |
| Posición manual X22 Y8 | No responde al contenido | Auto layout con padding |
| Copias con nombres ambiguos | Mantenimiento difícil | Un set Button con variantes |
| Sin foco, hover ni disabled | Estado no reconocible | Cuatro estados y anillo visible |

## Button

[Component set real](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2003-185): 3 tipos × 4 estados = 12 variantes. Label (text), Show icon (boolean), Icon (instance swap). Padding 12 vertical / 24 horizontal, gap 8, radio 8 y alto 44. Con fuente 14/20, el padding vertical 12+12 produce 44 px. Anillo de foco: trazo exterior de 2 px vinculado a color/border/focus. En Primary se añade un trazo interior blanco de 2 px, vinculado a color/bg/surface, para distinguir el contorno del relleno azul. Se comprobó visualmente en Figma. Los estados son muestras visuales; no equivalen a implementar navegación de teclado en una app.

## Prueba Auto Layout

[Comparación real en Figma](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2006-10): texto corto y largo en la reconstrucción del botón heredado y en instancias del nuevo. El Fixed permanece en 120 px y recorta; Hug pasa de 108 a 271 px con texto largo. Nuevo alto 44, antiguo 32; ambos superan el mínimo 24×24 (WCAG 2.5.8). El botón final Fill ocupa 342×44.

## Verificación de instrucciones IA

La documentación oficial confirma Shift+A (Auto layout), Ctrl+Alt+K en Windows (crear componente), Combine as variants en panel derecho y propiedades TEXT/BOOLEAN/INSTANCE_SWAP. La comprobación de estructura se hizo con objetos reales de Figma; falta que el estudiante repita los atajos manualmente para la sustentación.

Fuentes: [Variantes](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants), [Propiedades](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties), [Auto layout](https://help.figma.com/hc/en-us/articles/39749003039511-Create-a-reusable-list-component).