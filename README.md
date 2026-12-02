# DS-SaludTec · Evaluación 04

![Figma](https://img.shields.io/badge/Figma-Design%20System-1D4ED8) ![WCAG](https://img.shields.io/badge/WCAG%202.2-AA%20objetivo-15803D) ![Estado](https://img.shields.io/badge/Estado-Dise%C3%B1o%20con%20evidencias%20pendientes-767676)

Sistema de diseño para la app de reserva de citas de SaludTec. Diseño de Interfaces de Programación Avanzado — Tecsup. Archivo de trabajo: [Figma](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-) (el propietario debe comprobar permiso Can view y renombrar sin el sufijo Copy antes de entregar).

## Contenido

- [P1 — Fundamentos](#p1--fundamentos)
- [P2 — Tipografía y Button](#p2--tipografía-y-button)
- [P3 — Input Card y pantalla](#p3--input-card-y-pantalla)
- [P4 — Documentación](#p4--documentación)
- [Bitácora de IA](#bitácora-de-ia)
- [Checklist](#checklist)
- [Conclusión](#conclusión)

## P1 — Fundamentos

[Inventario, ratios calculados, aliases y escalabilidad](P1-fundamentos.md). [Fundamentos en Figma](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2003-32).

![Fundamentos exportados de Figma](img/fundamentos.png)

## P2 — Tipografía y Button

[Escala, mapeo, diagnóstico y prueba Auto Layout](P2-tipografia-button.md). [Button](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2003-185) · [Fixed vs Hug](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2006-10).

![Button: 12 variantes](img/button.png)

![Prueba Fixed vs Hug](img/auto-layout.png)

## P3 — Input Card y pantalla

[Componentes, tabla de tokens, decisiones y prueba de anidamiento](P3-componentes-pantalla.md). [Input](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-2) · [Card](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-53) · [Reservar cita](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-98).

![Input: estados](img/input.png)

![Card: layouts](img/card.png)

![Pantalla de reserva](img/pantalla.png)

![Prueba de anidamiento](img/anidamiento.png)

## P4 — Documentación

![Portada](img/cover.png)

### Formato DTCG 2025.10

Fuente primaria: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/), informe del Community Group de 28 de octubre de 2025. Exportación manual estructurada en [tokens/tokens.json](tokens/tokens.json) con cuatro colecciones y alias conservados.

| Concepto | Definición resumida | Ejemplo en el archivo |
|---|---|---|
| Grupo | Contenedor de tokens y otros grupos para organizar nombres | `Primitives.blue` |
| `$value` | Valor del token, literal estructurado o referencia | `{"value": 24, "unit": "px"}` |
| `$type` | Categoría que determina el formato del valor | `color`, `dimension` |
| `$description` | Texto explicativo opcional para el consumidor | `Radio md de 8 px` |
| Alias | Referencia a un token por su ruta | `{Primitives.blue.700}` |

Los colores usan objeto sRGB con componentes normalizados y hex; dimensiones usan value y unit px. Se comprobó sintaxis JSON, tipos y resolución de las referencias mediante un script local (no certificación integral externa).

```mermaid
flowchart LR
    P[Primitivos] --> T[Tokens semánticos]
    T --> B[Button]
    T --> I[Input]
    T --> C[Card]
    C --> B
    B --> R[Reservar cita]
    I --> R
    C --> R
```

## Bitácora de IA

Registro de propuestas, correcciones y comprobaciones realizadas en la conversación. El estudiante debe revisar y asumir las decisiones personalmente para la sustentación.

| # | Pregunta | IA usada | Propuesta | Decisión | ¿Por qué? |
|---:|---|---|---|---|---|
| 1 | P1 | ChatGPT | Unificar azules y grises | Aceptó | Ratios sRGB calculados; falta contrastar visualmente en WebAIM |
| 2 | P1 | ChatGPT | Usar alias y agrupar con rutas slash | Corrigió | Capturas del estudiante mostraron grupos duplicados y texto blanco; se reorganizó y vinculó neutral/900 |
| 3 | P2 | ChatGPT | Crear Button con 12 variantes, Hug y 44 px | Aceptó | Component set real: 12 variantes y medidas 108→271; documentación oficial confirma menú y atajos |
| 4 | P2 | ChatGPT | Foco azul de 2 px pegado al botón | Corrigió | Vista inicial mostraba poco contraste entre relleno y anillo; se añadió separación de 2 px |
| 5 | P3 | ChatGPT | Icono del calendario e instancia de Input Error | Corrigió | Auditoría de rellenos detectó el icono sin vínculo; se vinculó y verificó cero rellenos/trazos sin alias |
| 6 | P3 | ChatGPT | Desacoplar Card rompería también Button anidado | Rechazó | Prueba real 8→12 en ambas; prueba adicional del maestro Card sí distingue normal y desacoplada |

## Checklist

- [x] Inventario y cálculo de contraste; capturas WebAIM pendientes.
- [x] Primitives y Tokens con alias; prueba de cambio de marca y restauración realizada.
- [x] Ocho estilos de texto, Spacing, Radius y Elevation/1.
- [x] Button con 12 variantes, propiedades y Auto Layout; comparación realizada.
- [x] Input con 5 estados, helper y mensaje de error.
- [x] Card con 2 layouts, botones anidados y prueba de desacoplamiento.
- [x] Pantalla 390×844 con instancias; auditoría de fills/strokes realizada, captura Selection colors pendiente.
- [ ] Entrega final: GitHub publicado; falta comprobar permiso público de Figma, capturas WebAIM y paneles exigidos, y sustentación personal.

## Conclusión

El desarrollo de DS-SaludTec permitió comprender la importancia de mantener una interfaz organizada y consistente. En lugar de asignar colores directamente a cada elemento, el sistema utiliza primitivos y tokens semánticos que facilitan los cambios de marca y permiten reutilizar los mismos estilos en diferentes pantallas. La organización de las variables también ayudó a identificar grupos duplicados y corregir el alias del texto principal.

Una de las decisiones más importantes fue utilizar Hug contents en los botones, ya que la prueba mostró que el componente se adapta a textos más largos sin recortarlos. Para los iconos se eligió una propiedad booleana, evitando duplicar las variantes innecesariamente. En cambio, la Card utiliza variantes porque sus distribuciones vertical y horizontal presentan estructuras diferentes. La prueba de anidamiento permitió distinguir entre el vínculo de una tarjeta y el de sus botones internos, mientras que el estado Error del Input incorpora un mensaje y una advertencia visual para no depender únicamente del color.

La inteligencia artificial sirvió como apoyo para construir los componentes, organizar la documentación y calcular los contrastes. Sin embargo, fue necesario revisar sus propuestas y corregir errores, como el vínculo de los colores y la apariencia del indicador de foco. Los contrastes se calcularon mediante la fórmula WCAG; su comprobación visual en WebAIM sigue siendo una verificación aparte. En conjunto, este proyecto muestra cómo un sistema de diseño bien estructurado facilita el mantenimiento, la reutilización y la comunicación entre diseño y desarrollo.
