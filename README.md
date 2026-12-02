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

![Captura real de primitivos originales](img/primitives.png)

![Captura real de los tokens iniciales](img/tokens-iniciales.png)

## P2 — Tipografía y Button

[Escala, mapeo, diagnóstico y prueba Auto Layout](P2-tipografia-button.md). [Button](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2003-185) · [Fixed vs Hug](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2006-10).

## P3 — Input Card y pantalla

[Componentes, tabla de tokens, decisiones y prueba de anidamiento](P3-componentes-pantalla.md). [Input](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-2) · [Card](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-53) · [Reservar cita](https://www.figma.com/design/SUNCj9j4dpIqIMkb8VTWbU/DS-Cardenas-Eval03--Copy-?node-id=2004-98).

## P4 — Documentación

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
- [ ] Entrega final: capturas exigidas, enlace público de Figma y repositorio GitHub publicados; sustentación personal.

## Conclusión

Borrador para revisión personal (no atribuye al estudiante pruebas que no haya realizado): El sistema de diseño de SaludTec demuestra que organizar la interfaz con valores reutilizables es más importante que elegir colores de manera aislada. La diferencia entre los primitivos y los tokens semánticos permite cambiar el valor de marca sin recorrer cada pantalla. Se conservó la paleta inicial que se había configurado manualmente en Figma y se corrigieron nombres de grupos y un alias de texto que estaba asociado al blanco. En el botón, la decisión de usar Hug contents evita el recorte cuando una acción tiene una etiqueta más larga. También es más conveniente controlar la presencia del icono con una propiedad booleana que duplicar todas las variantes, mientras que la orientación de Card sí necesita una variante porque cambia la estructura. La prueba de anidamiento reveló que desacoplar una tarjeta no elimina necesariamente el vínculo de sus botones internos: por eso fue importante observar los valores reales en lugar de aceptar una suposición de la IA. El estado Error incorpora una advertencia y un mensaje, no solo un borde rojo. La IA ayudó a organizar la documentación, calcular contrastes y construir componentes, pero sus propuestas deben ser verificadas con mediciones, documentación oficial y cambios reales. Antes de presentar, corresponde comprobar WebAIM y repetir manualmente las pruebas para poder justificar las decisiones sin depender del asistente.

## Evidencias por completar

Consultar [img/EVIDENCIAS.md](img/EVIDENCIAS.md). Las capturas originales se incluyen; el entorno no permitió descargar las nuevas capturas Figma ni renderizar WebAIM. No se deben sustituir por capturas simuladas. Los enlaces de nodos permiten abrir las pruebas reales y exportarlas. Los commits progresivos se generaron localmente; publicar en GitHub es un paso separado.


## Láminas de referencia (simulaciones)

Las siguientes imágenes son reconstrucciones calculadas/documentales, NO capturas auténticas de WebAIM ni de los paneles de Figma. Se incluyen para orientar la comprobación y no sustituyen la evidencia exigida.

![Simulación: simulacion-button](img/simulacion-button.png)

![Simulación: simulacion-contraste-1](img/simulacion-contraste-1.png)

![Simulación: simulacion-contraste-2](img/simulacion-contraste-2.png)

![Simulación: simulacion-estilos](img/simulacion-estilos.png)

![Simulación: simulacion-input-card](img/simulacion-input-card.png)

![Simulación: simulacion-pantalla](img/simulacion-pantalla.png)

![Simulación: simulacion-pruebas](img/simulacion-pruebas.png)

![Simulación: simulacion-tokens-finales](img/simulacion-tokens-finales.png)
