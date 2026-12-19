# g360-signature

> Web component nativo (agnostico de frameworks) para branding G360 - Microherramientas para apoyo CRM y datos en escritorio.

[![npm version](https://img.shields.io/npm/v/g360-signature)](https://www.npmjs.com/package/g360-signature)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Tabla de Contenidos

- [Descripcion](#descripcion)
- [Caracteristicas](#caracteristicas)
- [Instalacion](#instalacion)
- [Uso Web](#uso-web)
- [Uso Flet](#uso-flet)
- [Atributos](#atributos)
- [Colores](#colores)
- [Desarrollo](#desarrollo)
- [Contribucion](#contribucion)
- [Licencia](#licencia)
- [Familia G360](#familia-g360)

---

## Descripcion

Web component nativo agnostico de frameworks para implementar el branding G360 en cualquier proyecto web. Incluye soporte para **Flet** (Python/Flutter) como widget reutilizable.

**Tipo**: Web Component + Flet Widget
**Compatibilidad**: Todos los frameworks web (Lit, Svelte, React, Vue, vanilla JS) + Flet (Python/Flutter) >= 1.0
**NPM**: https://www.npmjs.com/package/g360-signature
**Version**: 1.2.0

---

## Caracteristicas

- **Isotipo**: 3 puntos verticales paralelos (gris-verde-gris) + chevron `>`
- **Tipografia**: Monospace (sin bold)
- **Texto**: G360 en bold verde, resto en gris
- **Opacidad**: 0.4 por defecto, 1.0 en hover (web)
- **Tema**: Auto-detecta prefers-color-scheme (web)
- **Medidas**: Height 18px, compacto para footers
- **Agnostico**: Funciona en cualquier proyecto sin dependencias
- **Flet**: Widget Python con soporte completo para web/desktop/mobile

---

## Instalacion

### Web (npm)

```bash
npm install g360-signature
```

### Flet (copiar archivo)

```bash
# Copiar el directorio g360_flet/ a tu proyecto
cp -r node_modules/g360-signature/g360_flet/ tu-proyecto/
```

---

## Uso Web

### Vanilla JS

```html
<script src="node_modules/g360-signature/index.js"></script>

<!-- Modo propio: G360 by ccusi -->
<g360-signature mode="own"></g360-signature>

<!-- Modo para clientes: powered by G360 -->
<g360-signature mode="powered"></g360-signature>

<!-- Con version -->
<g360-signature mode="powered" version="3.1"></g360-signature>
```

### Lit

```javascript
import 'g360-signature/index.js';

render() {
  return html`
    <footer>
      <g360-signature mode="own"></g360-signature>
    </footer>
  `;
}
```

### Svelte

```svelte
<script>
  import 'g360-signature/index.js';
</script>

<footer>
  <g360-signature mode="powered" version="2.0.0" />
</footer>
```

### React

```jsx
import 'g360-signature/index.js';

function Footer() {
  return (
    <footer>
      <g360-signature mode="own" />
    </footer>
  );
}
```

### Vue

```vue
<script setup>
import 'g360-signature/index.js';
</script>

<template>
  <footer>
    <g360-signature mode="powered" version="1.0" />
  </footer>
</template>
```

### Proyecto Vite / carpeta public/ (convencion G360)

```bash
# Copiar el JS del paquete instalado a public/
cp node_modules/g360-signature/index.js public/g360-signature.js
# o usar el CLI de G360:
# g360 signature install
```

```html
<script type="module" src="/g360-signature.js"></script>
<g360-signature mode="powered" style="position: fixed; bottom: 16px; right: 16px;"></g360-signature>
```

### CDN (version fijada)

```html
<script type="module" src="https://unpkg.com/g360-signature@1.2.0/index.js"></script>
<g360-signature mode="powered"></g360-signature>
```

> Nota: fijar la version (`@1.2.0`, nunca `@latest`) para builds reproducibles.
> La instalacion npm/local es preferible al CDN.

---

### TypeScript

```typescript
import 'g360-signature';

// Import side-effect: el componente se registra como custom element.
// Los tipos se cargan automaticamente via index.d.ts (no hay default export).
const el = document.querySelector('g360-signature');
el.mode = 'powered';
el.version = '2.0';
```

---

## Uso Flet

### Basico

```python
import flet as ft
from g360_flet.g360_signature import G360Signature

def main(page: ft.Page):
    page.add(
        G360Signature(mode="own"),
        G360Signature(mode="powered", version="3.1"),
    )

ft.run(main)
```

### Funciones de conveniencia

```python
from g360_flet.g360_signature import g360_own, g360_powered, g360_footer

def main(page: ft.Page):
    # Modo rapido
    page.add(g360_own())
    page.add(g360_powered(version="1.0"))

    # Footer completo
    page.add(g360_footer(version="2.0"))
```

### Propiedades

```python
G360Signature(
    mode="powered",       # "own" o "powered"
    version="3.1",        # Version opcional
    opacity=0.4,          # Opacidad (0.0 a 1.0)
    grayscale=False,      # Tonos de gris
    on_hover=lambda e: ...,  # Callback hover
)
```

### Grayscale

```python
from g360_flet.g360_signature import G360Signature

# Sin color (solo grises)
page.add(G360Signature(mode="own", grayscale=True))
```

### Ejemplo completo

Ver `flet_example.py` para un demo interactivo con todas las variantes.

```bash
pip install flet
python flet_example.py
```

---

## Atributos

### Web Component

| Atributo | Tipo | Defecto | Descripcion |
|----------|------|---------|-------------|
| mode | string | "own" | "own" = G360 by ccusi, "powered" = powered by G360 |
| version | string | - | Version opcional (ej: "1.0.0", "3.1") |

### Flet Widget

| Parametro | Tipo | Defecto | Descripcion |
|-----------|------|---------|-------------|
| mode | str | "own" | "own" o "powered" |
| version | str | None | Version opcional |
| opacity | float | 0.4 | Opacidad del componente |
| grayscale | bool | False | Usar tonos de gris |
| on_hover | callable | None | Callback al hacer hover |

---

## Colores

| Elemento | Dark Mode | Light Mode |
|----------|-----------|------------|
| Verde (punto medio + chevron + G360) | #00d084 | #00d084 |
| Gris (puntos extremos + texto) | #94a3b8 | #64748b |

---

## Estructura del Proyecto

```
g360-signature/
├── index.js              # Web component principal
├── index.d.ts            # Tipos TypeScript
├── package.json          # Metadata npm
├── LICENSE               # MIT
├── test.html             # Test manual en navegador
├── verify-py.bat         # Verificador Python
├── flet_example.py       # Demo Flet
├── README.md
└── g360_flet/
    ├── __init__.py       # Package Flet
    └── g360_signature.py # Widget Flet
```

---

## Desarrollo

### Test web

```bash
# Opcion 1: Abrir test.html directamente en navegador
# Opcion 2: Servidor local
npx serve .
# Abrir http://localhost:3000/test.html
```

### Test Flet

```bash
pip install flet
python flet_example.py
```

### Publicar npm

```bash
# Revisar que el tarball lleve los 7 archivos esperados (sin __pycache__)
npm pack --dry-run
npm login
npm publish --access public
# Confirmar version publicada
npm view g360-signature version
```

---

## Contribucion

1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/nueva-funcion`)
3. Commit tus cambios (`git commit -m 'Agregar funcion'`)
4. Push a la rama (`git push origin feature/nueva-funcion`)
5. Abre un Pull Request

---

## Licencia

MIT License - ver [LICENSE](LICENSE) para mas detalles.

---

## Familia G360

Este proyecto forma parte de la familia de microherramientas **G360** para apoyo CRM y gestion de datos en escritorio, enfocadas en areas como ventas, finanzas y logistica.

### Herramientas Relacionadas

- **[g360-cli](https://github.com/carloscus/g360-cli)**: Bootstrap de proyectos G360
- **[g360-order-xlsx](https://github.com/carloscus/g360-order-xlsx)**: Procesador de cotizaciones Excel
- **[g360-day-calculator](https://github.com/carloscus/g360-day-calculator)**: Calculadora de dias laborables

---
**Marca**: G360
**Isotipo**: 3 puntos verticales paralelos (gris-verde-gris) + chevron `>`
**Autor**: Carlos Cusi
**Desarrollo**: Con asistencia de herramientas de codigo IA (Vibe Code)
**Powered by**: g360-signature
