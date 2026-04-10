# g360-signature

web component nativo (agnóstico de frameworks) para branding g360 ecosystem.

## uso

### básico

```html
<script src="g360-signature/index.js"></script>

<!-- modo propio -->
<g360-signature mode="own"></g360-signature>

<!-- modo para clientes -->
<g360-signature mode="powered"></g360-signature>

<!-- con versión -->
<g360-signature mode="powered" version="3.1"></g360-signature>
```

### lit

```bash
npm install g360-signature
```

```javascript
import 'g360-signature/index.js';

// en tu componente lit
render() {
  return html`
    <footer>
      <g360-signature mode="own"></g360-signature>
    </footer>
  `;
}
```

### svelte

```javascript
import 'g360-signature/index.js';
```

```svelte
<!-- en tu componente svelte -->
<g360-signature mode="powered" version="2.0.0" />
```

### react

```javascript
import 'g360-signature/index.js';
```

```jsx
// en tu componente react
function Footer() {
  return (
    <footer>
      <g360-signature mode="own" />
    </footer>
  );
}
```

## atributos

| atributo | tipo | defecto | descripción |
|----------|------|---------|-------------|
| mode | string | "own" | "own" = G360 by ccusi, "powered" = powered by G360 |
| version | string | - | versión opcional (ej: "1.0.0", "3.1") |

## caracteristicas

- **isotipo**: 3 puntos verticales (gris-verde-gris) + chevron `>` 
- **tipografía**: monospace (sin bold)
- **texto**: uppercase para "G360" (resto lowercase)
- **opacidad**: 0.4 por defecto, 1.0 en hover
- **tema**: auto-detecta prefers-color-scheme
- **medidas**: height 18px, compacto para footers

## colores

| elemento | dark mode | light mode |
|----------|-----------|------------|
| verde (dot medio + chevron) | #00d084 | #00d084 |
| gris (puntos extremos + texto) | #94a3b8 | #64748b |

## subir a github

```bash
cd projects/g360-signature

# inicializar repo si no está inicializado
git init

# agregar archivos
git add .
git commit -m "initial commit"

# crear repo en github (desde la web o gh cli)
gh repo create g360-signature --public --source=. --push

# crear tag
git tag v1.0.0
git push origin v1.0.0
```

## publicar en npm (opcional)

```bash
npm login
npm publish --access public
```

luego instalar en proyectos:

```bash
npm install g360-signature
```
