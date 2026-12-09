---
name: html5
description: "Genera apps web de un solo archivo con HTML5, CSS3 y JS vanilla: canvas, Chart.js, Three.js, tablas y animaciones que corren sin servidor. Trigger: \"hazme una app de un archivo\", \"dashboard en HTML\". NO para curso multipágina (usa /prompt)."
when_to_use: >
  Cuando la pieza es un artefacto web autocontenido: "hazme una app de un archivo", "necesito un simulador", "widget interactivo", "dashboard en HTML", "calculadora web", "visualízame esto en el navegador", "landing con efectos". Usa librerías por CDN, plantilla base y decisiones de arquitectura por tipo de render (canvas, SVG, WebGL). NO se usa para un curso multipágina con módulos enlazados (usa /prompt) ni para documentar un proyecto (usa /readme).
argument-hint: "<descripción de la app o widget>"
---

# HTML5 & JavaScript Web App Builder — Edición 2026

Genera aplicaciones web ligeras e interactivas de un solo archivo (Single-File Web Artifacts) usando HTML5, CSS3 y JavaScript vanilla, con acceso a todo el ecosistema moderno vía CDN.

---

## 1. Cuándo Usar

**USAR CUANDO:**
- Panel web interactivo, widget dinámico, calculadora visual, tablero Kanban, simulador, dashboard.
- Renderizado dinámico en cliente con `<canvas>`, SVG, Chart.js, Three.js o cualquier librería visual.
- App web ejecutable directo en el navegador, sin servidor.
- Animaciones de scroll, partículas, efectos WebGL, transiciones de página.
- Landing pages con efectos cinemáticos, fondos animados, confetti, fuegos artificiales.

**NO USAR PARA:**
- Informes estáticos para impresión → `pdf-create`.
- Gráficos estadísticos estáticos en imagen → `data-viz-dashboard`.
- Apps con backend, autenticación o base de datos → frameworks dedicados.

---

## 2. Catálogo Completo de Librerías Disponibles vía CDN

Todas estas librerías se cargan directo en `<script>` o `<link>` desde CDN. Sin npm, sin build, sin dependencias de servidor.

### 2.1 — ANIMACIÓN Y MOVIMIENTO

| Librería | CDN | Tamaño | Para qué | Licencia |
|----------|-----|--------|----------|----------|
| **GSAP** + ScrollTrigger | `https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js` + `ScrollTrigger.min.js` | ~30KB | El estándar de la industria. Timelines, scroll animations, SVG morph, text effects. **Ahora GRATIS** (Webflow lo compró y liberó). | Gratis |
| **Anime.js v4** | `https://cdn.jsdelivr.net/npm/animejs@4/lib/anime.min.js` | ~17KB | Modular, liviano, physics-based. Tweens CSS, SVG, objetos JS. Nuevo sistema de módulos: importar solo lo que se necesita. | MIT |
| **Lenis** | `https://cdn.jsdelivr.net/npm/lenis@1/dist/lenis.min.js` | ~15KB | Smooth scroll con una línea. Física de inercia, compat con GSAP ScrollTrigger. `new Lenis({ autoRaf: true })` y listo. | MIT |
| **AOS** | `https://cdn.jsdelivr.net/npm/aos@2/dist/aos.css` + `aos.js` | ~8KB | Animate On Scroll. Cero configuración: `data-aos="fade-up"` en cualquier elemento. | MIT |
| **Barba.js** | `https://cdn.jsdelivr.net/npm/@barba/core` | ~20KB | Transiciones de página SPA sin React. Elimina el flash blanco al navegar. View Transitions API compatible. | MIT |
| **Motion One** | `https://cdn.jsdelivr.net/npm/motion@latest` | ~12KB | Animaciones declarativas con API moderna. Springs, scroll-linked, layout animations. | MIT |

**Cuándo usar cuál:**
- **GSAP**: Timelines complejas, scroll choreography, efectos de texto (SplitText), SVG morphing. La opción profesional.
- **Anime.js v4**: Tweens simples, physics, bundle mínimo. Si solo necesitas mover cosas.
- **Lenis**: Smooth scroll como capa debajo de cualquier cosa.
- **AOS**: Reveals rápidos sin código JS. Solo atributos HTML.
- **Barba.js**: Navegación entre páginas con transición fluida.

### 2.2 — EFECTOS VISUALES Y PARTÍCULAS

| Librería | CDN | Tamaño | Para qué | Licencia |
|----------|-----|--------|----------|----------|
| **tsparticles** | `https://cdn.jsdelivr.net/npm/@tsparticles/slim` | ~20-100KB | Sucesor de particles.js. Fondos animados: nieve, burbujas, fireworks, confetti, red de puntos. Configurable con JSON. | MIT |
| **canvas-confetti** | `https://cdn.jsdelivr.net/npm/canvas-confetti` | ~6KB | Confetti para celebraciones. Cero dependencias. Probado en producción por sitios grandes. `confetti()` y explota. | MIT |
| **party.js** | `https://cdn.jsdelivr.net/npm/party-js` | ~12KB | Efectos anclados a elementos DOM: sparkles, confetti desde un botón, trail del mouse. | MIT |
| **VFX-JS** | `https://cdn.jsdelivr.net/npm/vfx-js` | ~15KB | Efectos WebGL sobre elementos DOM: pixelación, glitch, VHS, aberración cromática. Sin setup de Three.js. | MIT |
| **PixiJS** | `https://cdn.jsdelivr.net/npm/pixi.js@8` | ~150KB | Renderizador 2D WebGL. Sprites, filtros, partículas a 60fps con miles de elementos. | MIT |

**Cuándo usar cuál:**
- **canvas-confetti**: Celebración simple, un botón, cero setup.
- **tsparticles**: Background animado complejo, nieve, burbujas, network de puntos.
- **party.js**: Efectos que salen de un elemento específico (botón, card).
- **VFX-JS**: Efectos de imagen/video: glitch, pixelate, VHS sin Three.js.
- **PixiJS**: Juegos 2D, visualizaciones interactivas con miles de sprites.

### 2.3 — 3D Y WEBGL

| Librería | CDN | Tamaño | Para qué | Licencia |
|----------|-----|--------|----------|----------|
| **Three.js** | `https://cdn.jsdelivr.net/npm/three@0.170/build/three.min.js` | ~160KB | El estándar de 3D en web. Escenas, cámaras, luces, materiales, shaders GLSL. WebGL + WebGPU. | MIT |
| **Babylon.js** | `https://cdn.jsdelivr.net/npm/babylonjs@7` | ~500KB | Engine 3D completo. Física, partículas, GUI, audio. Más pesado pero todo incluido. | Apache 2.0 |

**Cuándo usar cuál:**
- **Three.js**: Cualquier cosa 3D. Más comunidades, más ejemplos, más plugins. Es la opción por defecto.
- **Babylon.js**: Solo si necesitas engine completo con física y GUI built-in.

### 2.4 — CHARTS Y VISUALIZACIÓN DE DATOS

| Librería | CDN | Tamaño | Render | Para qué | Licencia |
|----------|-----|--------|--------|----------|----------|
| **Chart.js 4.x** | `https://cdn.jsdelivr.net/npm/chart.js@4` | ~67KB | Canvas | El más fácil. Barras, líneas, pie, radar, scatter. Rápido hasta 50k puntos. | MIT |
| **Apache ECharts** | `https://cdn.jsdelivr.net/npm/echarts@5` | ~350KB | Canvas+WebGL | Enterprise. 40+ tipos de gráficas, mapas, heatmaps, treemaps. switching Canvas/SVG. | Apache 2.0 |
| **ApexCharts** | `https://cdn.jsdelivr.net/npm/apexcharts` | ~164KB | SVG | Los defaults más bonitos del tier gratuito. Anotaciones, zoom, brush. | MIT |
| **Lightweight Charts** | `https://cdn.jsdelivr.net/npm/lightweight-charts@4` | ~45KB | Canvas | Financieros. Velas, volumen, series de tiempo. TradingView open-source. | Apache 2.0 |
| **D3.js** | `https://cdn.jsdelivr.net/npm/d3@7` | ~93KB | SVG/Canvas | Control total. Para visualizaciones custom que ninguna otra librería hace. Curva de aprendizaje alta. | ISC |

**Cuándo usar cuál:**
- **Chart.js**: Dashboard rápido, charts estándar, minimal setup.
- **ECharts**: Dashboards enterprise, datasets masivos, gráficas especializadas.
- **ApexCharts**: Cuando la estética importa. Los tooltips y annotations son superiores.
- **Lightweight Charts**: Solo financieros/cripto/temporales.
- **D3.js**: Solo si necesitas algo que no existe en las demás. Visualización artística/custom.

**Performance Chart.js vs ECharts vs D3:**
| Puntos | Chart.js | ECharts (Canvas) | D3 (SVG) |
|--------|----------|-------------------|----------|
| 10K | ~80ms | ~70ms | ~120ms |
| 100K | ~400ms | ~350ms | ~9,000ms |
| 1M | ~4,500ms | ~6,000ms | CRASH |

### 2.5 — CSS FRAMEWORKS CLASSELESS (sin clases, HTML puro)

| Framework | CDN | Tamaño | Estilo | Notas |
|-----------|-----|--------|--------|-------|
| **Pico.css** | `https://cdn.jsdelivr.net/npm/@picocss/pico@2` | ~11KB | Minimalista, moderno | El mejor. Estiliza HTML semántico sin clases. `<button>` se ve bien automáticamente. Dark mode auto. |
| **Simple.css** | `https://cdn.jsdelivr.net/npm/simpledotcss@2` | ~4KB | Limpio, blog-friendly | Ultra liviano. Ideal para articles, docs. |
| **Water.css** | `https://cdn.jsdelivr.net/npm/water.css@2` | ~3KB | Oscuro por defecto | El más minimalista. Para landing pages oscuras. |
| **MVP.css** | `https://cdn.jsdelivr.net/npm/mvp.css@2` | ~5KB | Tipo README de repositorio | Para docs y artículos con estética de documentación. |
| **Sakura** | `https://cdn.jsdelivr.net/npm/sakura.css@1` | ~2KB | Typographic, elegante | El más ligero. Solo tipografía. |

**Cuándo usar cuál:**
- **Pico.css**: Dashboard, forms, cualquier cosa que necesite estructura. El default.
- **Simple.css**: Blog, article, documentación.
- **Water.css**: Landing oscura de una página.
- **MVP.css**: README aesthetic, docs internas.

### 2.6 — CSS MODERNO (Baseline 2024-2026, nativo del navegador)

| Feature | Ejemplo | Para qué |
|---------|---------|----------|
| **Container Queries** | `.parent { container-type: inline-size; }` + `@container (min-width: 600px) {...}` | Componentes responsive al padre, no al viewport |
| **:has()** | `.card:has(img) { grid-template-columns: 200px 1fr; }` | Selector padre basado en hijos |
| **CSS Nesting** | `.card { & .title { } &:hover { } }` | Sin preprocesador |
| **@layer** | `@layer base, components, utilities;` | Control de cascada explícito |
| **OKLCH** | `oklch(70% 0.15 250)` | Colores perceptivamente uniformes |
| **color-mix()** | `color-mix(in oklch, var(--primary), transparent 50%)` | Transparencias y variaciones sin opacity |
| **clamp()** | `font-size: clamp(1rem, 2.5vw, 2rem)` | Tamaños fluidos sin media queries |
| **Scroll-driven animations** | `animation-timeline: scroll();` | Animaciones atadas al scroll, puro CSS |
| **View Transitions** | `document.startViewTransition(() => {...})` | Transiciones SPA-like sin framework |
| **Subgrid** | `grid-template-columns: subgrid;` | Grid anidado hereda tracks del padre |

---

## 3. Contrato Operativo

1. **Single-File:** Todo HTML + `<style>` + `<script>` en un único `.html`. CDN públicos permitidos.
2. **Estética NO genérica:** No usar Inter/Roboto/Arial como default. Usar system-ui o una tipografía con carácter. Cero degradados morado/blanco genérico. Dirección de arte deliberada.
3. **Canvas Responsivo:** Manejar DPI correctamente (sección 6.1). Siempre `requestAnimationFrame`.
4. **Vanilla JS por defecto:** No React, no Vue, no build tools. Librerías CDN son las únicas excepciones.
5. **Calidad visual obligatoria:** Toda app debe verse élite. No funcional sin estética. El acabado visual ES parte de la entrega.

---

## 4. Decisiones de Arquitectura

### Qué motor renderizar según el caso:

```
¿Necesitas gráficas de datos?
  ├─ <1,000 puntos → SVG inline (CSS transitions nativas)
  ├─ 1K-50K puntos → Canvas 2D (Chart.js o vanilla)
  ├─ 50K-1M puntos → ECharts Canvas mode
  └─ >1M puntos → LightningChart GPU o ECharts WebGL

¿Necesitas animación/efectos?
  ├─ Tweens simples → Anime.js v4
  ├─ Timelines complejas → GSAP
  ├─ Scroll animations → GSAP ScrollTrigger + Lenis
  ├─ Page transitions → Barba.js
  ├─ Reveal on scroll → AOS (cero JS)
  ├─ Fondos de partículas → tsparticles
  ├─ Confetti/celebración → canvas-confetti
  ├─ Efectos DOM (glitch/VHS) → VFX-JS
  └─ 3D interactivo → Three.js

¿Necesitas estética HTML bonita rápido?
  ├─ Dashboard/forms → Pico.css
  ├─ Blog/docs → Simple.css
  └─ Landing dark → Water.css
```

---

## 5. Plantilla Base (copia y pega)

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>App HTML5</title>
    <style>
        :root {
            --primary: oklch(65% 0.2 260);
            --bg: #0f172a;
            --card: #1e293b;
            --text: #f8fafc;
            --radius: 12px;
        }
        * { margin: 0; box-sizing: border-box; }
        body {
            font-family: system-ui, -apple-system, sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100dvh;
            padding: 1.5rem;
        }

        /* Container Queries */
        .app { container-type: inline-size; container-name: main; }
        @container main (min-width: 600px) {
            .grid { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
        }

        .grid { display: grid; gap: 1rem; }
        .card {
            background: var(--card);
            border-radius: var(--radius);
            padding: 1.25rem;
        }

        /* :has() */
        .card:has(canvas) { padding: 0.75rem; }
        .card:has(.controls) { border-left: 3px solid var(--primary); }

        canvas { width: 100%; height: auto; display: block; }

        /* Nesting nativo */
        .btn {
            background: var(--primary);
            color: var(--text);
            border: none;
            padding: 0.5rem 1rem;
            border-radius: var(--radius);
            cursor: pointer;
            &:hover { opacity: 0.85; transform: translateY(-1px); }
            &::after { content: ' →'; }
        }
    </style>
</head>
<body>
    <div class="app">
        <header><h1>Título</h1></header>
        <div class="grid">
            <div class="card controls"><!-- Filtros/inputs --></div>
            <div class="card"><canvas id="chart"></canvas></div>
        </div>
    </div>

    <!-- Librerías CDN según necesidad -->
    <!-- <script src="https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js"></script> -->
    <!-- <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script> -->
    <!-- <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/ScrollTrigger.min.js"></script> -->
    <!-- <script src="https://cdn.jsdelivr.net/npm/three@0.170/build/three.min.js"></script> -->

    <script>
        // Lógica vanilla JS aquí
    </script>
</body>
</html>
```

---

## 6. Gotchas Críticos

### 6.1 Escalado Canvas HiDPI
```js
function setupCanvas(canvas, w, h) {
    const dpr = window.devicePixelRatio || 1;
    canvas.width = w * dpr;
    canvas.height = h * dpr;
    canvas.style.width = w + 'px';
    canvas.style.height = h + 'px';
    const ctx = canvas.getContext('2d');
    ctx.scale(dpr, dpr);
    return ctx;
}
```

### 6.2 Anti-Aliasing — Líneas Nítidas
Líneas de 1px se ven borrosas entre píxeles. Offset de 0.5px para strokes, enteros para fills.

### 6.3 Canvas buffer vs CSS visual
El atributo `width`/`height` define el buffer de pixels. CSS define el tamaño visual. SIEMPRE ajustar el buffer al tamaño real * DPR.

### 6.4 rAF vs setInterval
Siempre `requestAnimationFrame`. `setInterval` no sincroniza con el refresh rate y causa tearing.

### 6.5 GSAP — Ahora Gratis
Desde 2025, GSAP es gratuito (Webflow lo liberó). Todos los plugins (ScrollTrigger, SplitText, MorphSVG, Flip, Draggable) son gratuitos. CDN oficial: `https://cdn.jsdelivr.net/npm/gsap@3`

### 6.6 Anime.js v4 — Modular
v4 es modular: solo importas lo que necesitas. Para CDN simple:
```html
<script src="https://cdn.jsdelivr.net/npm/animejs@4/lib/anime.min.js"></script>
```
El API cambió: `anime()` ahora es `animate()`. Ver docs.

### 6.7 tsparticles — Setup mínimo
```html
<script src="https://cdn.jsdelivr.net/npm/@tsparticles/slim/tsparticles.slim.bundle.min.js"></script>
<script>
tsParticles.load("tsparticles", {
    particles: {
        number: { value: 80 },
        color: { value: "#ffffff" },
        links: { enable: true, color: "#ffffff" },
        move: { enable: true, speed: 2 }
    }
});
</script>
<div id="tsparticles"></div>
```

### 6.8 canvas-confetti — Una línea
```html
<script src="https://cdn.jsdelivr.net/npm/canvas-confetti"></script>
<script>
document.querySelector('#btn').addEventListener('click', () => confetti());
</script>
```

### 6.9 Lenis — Smooth Scroll en una línea
```html
<script src="https://cdn.jsdelivr.net/npm/lenis@1/dist/lenis.min.js"></script>
<script>
const lenis = new Lenis({ autoRaf: true });
// Compat con GSAP:
gsap.ticker.add((time) => lenis.raf(time * 1000));
</script>
```

### 6.10 OffscreenCanvas — Safari
Soporte parcial en Safari iOS. Siempre detectar:
```js
if ('OffscreenCanvas' in window) { /* Worker path */ }
else { /* Main-thread fallback */ }
```

### 6.11 CSS Nesting Nativo
```css
.card {
    background: var(--card);
    & .title { font-size: 1.25rem; }
    &:hover { transform: translateY(-2px); }
    @media (width > 600px) { padding: 2rem; }
}
```

### 6.12 OKLCH — Colores Uniformes
```css
:root {
    --accent: oklch(70% 0.15 250);
    --success: oklch(72% 0.19 145);
    --danger: oklch(65% 0.22 25);
    --muted: oklch(50% 0.02 260);
}
```

### 6.13 Scroll-Driven Animations (CSS puro, sin JS)
```css
@keyframes reveal {
    from { opacity: 0; transform: translateY(50px); }
    to { opacity: 1; transform: translateY(0); }
}
.reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% entry 100%; }
```
Baseline 2025. Chrome/Edge. Firefox trailing. Safari trailing.

### 6.14 View Transitions API
```js
document.querySelector('#nav-link').addEventListener('click', (e) => {
    e.preventDefault();
    document.startViewTransition(() => {
        document.querySelector('#content').innerHTML = nuevoContenido;
    });
});
```
Transiciones SPA-like sin frameworks. Chrome 111+, Firefox trailing.

---

## 7. Patrones de Canvas

### 7.1 Loop de Animación
```js
const ctx = canvas.getContext('2d');
function loop() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Dibujar escena
    requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
```

### 7.2 Tabla Interactiva con Scroll Virtual
```js
function renderVisibleRows(scrollTop, rowHeight, viewportHeight) {
    const start = Math.floor(scrollTop / rowHeight);
    const end = Math.ceil((scrollTop + viewportHeight) / rowHeight);
    // Solo dibujar filas start..end
}
```

### 7.3 SVG Dinámico
```js
const ns = 'http://www.w3.org/2000/svg';
const svg = document.createElementNS(ns, 'svg');
const circle = document.createElementNS(ns, 'circle');
circle.setAttribute('cx', 50);
circle.setAttribute('cy', 50);
circle.setAttribute('r', 20);
circle.style.transition = 'r 0.3s ease';
svg.appendChild(circle);
```

---

## 8. Combinaciones Popularres (Recetas)

### Dashboard Oscuro con Charts
Pico.css + Chart.js + GSAP ScrollTrigger. Fondo #0f172a, cards con glassmorphism.

### Landing Cinemática
Lenis smooth scroll + GSAP timelines + Three.js hero 3D + AOS reveals + canvas-confetti en CTA.

### Background de Partículas Interactivo
tsparticles con dots conectados + mouse hover interaction. O PixiJS para más control.

### Simulador/Cálculo Visual
Canvas 2D vanilla + CSS Grid responsive + OKLCH palette + Container Queries.

### Página de Documentación Bonita
Simple.css o Pico.css + syntax highlighting manual + clamp() para tipografía fluida.

### Efecto Glitch/Futurista
VFX-JS para glitch en imágenes + CSS custom properties animadas + font mono.

---

## 9. Estructura de Archivos

```
nombre-app/
  index.html    ← todo el código aquí (single-file)
```

Mantener el contrato de single-file siempre. CDN es la única excepción a "sin dependencias externas".
