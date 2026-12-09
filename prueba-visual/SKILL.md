---
name: prueba-visual
description: "Genera la evidencia de lo construido o probado: captura cada paso con hora y veredicto y arma un EVIDENCIA.html autocontenido — el par antes/después arriba, la secuencia de pasos y el video de muestra cuando el flujo es de clics. Trigger: construir, cambiar, probar, diagnosticar, pruébalo, mándame la evidencia. NO para leer archivos ni datos."
when_to_use: >
  Siempre. No hay excepción. Se usa al construir, modificar, probar, depurar o
  diagnosticar cualquier cosa que produzca una salida observable: interfaz web,
  app de escritorio, CLI, API, script, dato, diseño, PDF, video. También cuando
  el usuario dice "pruébalo", "¿ya jala?", "enséñame", "mándame la evidencia",
  "verifica que sirva", "cómo quedó". No se usa para responder preguntas de
  información ni para leer archivos: eso no cambia nada, no hay nada que probar.
metadata:
  version: "1.2.0"
  domain: "visual-evidence"
---

# Prueba Visual — sin imagen no pasó

Quien recibe el trabajo no lee código. Lee imágenes. Por eso la única prueba
que vale es una que se pueda **mirar**: captura numerada, con hora y con
veredicto escrito encima.

Esta skill no es un extra de calidad. Es el canal por el que el trabajo llega a
sus ojos.

## El axioma

> Un cambio sin captura es una opinión con buena redacción.

No hay "ya lo probé" sin archivo. No hay "funciona" sin paso 01, 02, 03. Si el
paso no se capturó, se escribe **NO PROBADO** y se sigue. Nunca se rellena.

## Cuándo se ejecuta

Siempre que la tarea produzca algo observable. Tabla de traducción:

| Lo que se hizo | Qué se captura |
|---|---|
| Interfaz web / PWA / landing | URL con Playwright a 1280×800 |
| App de escritorio, APK, .exe | pantalla del estado antes y después |
| CLI o script | la salida de terminal renderizada a imagen |
| API o endpoint | la petición y la respuesta, como texto en imagen |
| Dato o análisis | la tabla o la gráfica ya renderizada |
| Diseño, flyer, PDF | el archivo abierto, no el código fuente |
| Bug reportado | primero la falla, después el arreglo |

La regla es una: **si no se puede ver, no cuenta.**

## Dónde vive la evidencia

Dentro del mismo proyecto, en el repo. No en /tmp, no en un chat, no en un link
que caduca.

```
<proyecto>/evidencia/<AAAA-MM-DD>-<slug>/
├── 01-<slug>.png
├── 02-<slug>.png
├── 03-<slug>.png
├── demo.webm           el video de muestra, si el flujo es de clics
├── evidencia.json      estado interno (no se edita a mano)
└── EVIDENCIA.html      la evidencia completa, en un solo archivo
```

`EVIDENCIA.html` es el protagonista y la puerta de entrada: un solo archivo
autocontenido que se abre en cualquier navegador, sin depender de que GitHub
renderice nada. Arriba va el par antes/después, en grande; abajo, la secuencia
de pasos con su veredicto; y el video de muestra cuando el flujo se mueve.
Eso es "cómo se fue construyendo", sin abrir una terminal.

Nombres en español, minúsculas, sin acentos y con guiones. La fecha va en la
carpeta, no en el nombre de cada archivo.

## Cómo se ejecuta

El motor está en `scripts/evidencia.py`. Tres comandos.

**1. Abrir la sesión de evidencia**

```bash
python3 <carpeta-de-la-skill>/scripts/evidencia.py init \
  --dir <proyecto>/evidencia/2026-10-21-<slug> \
  --titulo "Qué se está probando, en una línea"
```

**2. Capturar cada paso, en el momento**

```bash
# página o app web
... shot --dir <carpeta> --paso "Abri el panel de ajustes" --url http://localhost:3000

# comando, build, tests
... shot --dir <carpeta> --paso "Corri el build" --cmd "npm run build" --estado ok

# imagen que ya existe (screenshot manual, captura del celular, render)
... shot --dir <carpeta> --paso "Estado final" --archivo /tmp/final.png

# falla declarada, con nota
... shot --dir <carpeta> --paso "Login con correo inválido" \
  --url http://localhost:3000/login --estado falla --nota "acepta correo sin arroba"
```

`--estado` acepta `ok`, `falla` o `no-probado`. El color de la banda inferior
lo dice sin leer nada: verde, rojo, gris.

**3. Registrar el video de muestra, si el flujo es de clics**

```bash
... video --dir <carpeta> --archivo /tmp/demo.webm --paso "Recorrido completo"
```

**4. Reindexar si hubo edición manual**

```bash
... index --dir <carpeta>
```

## Antes de capturar: el resultado esperado se escribe primero

El veredicto no nace mirando la captura: nace comparándola contra una frase
escrita ANTES de ejecutar el paso — qué debe verse si la cosa jala. Quien
construye y se califica a sí mismo tiende a decir que sí quedó; la frase previa
es el juez externo que no se deja convencer. Paso sin resultado esperado
declarado no se captura: se escribe la frase, se corre el paso, se compara.

## Higiene de captura: el estado determinista

Una captura que cambia sola entre corridas no prueba nada. Antes de disparar:

- **Esperar a que todo cargue:** red en reposo y fuentes ya cargadas — capturar
  a media carga es capturar otra cosa.
- **Congelar el movimiento:** animaciones y transiciones detenidas; el cuadro
  atrapado a mitad de un desvanecido no es el estado, es un accidente.
- **Datos y hora fijos:** lo que la pantalla muestra de prueba es el mismo dato
  en cada corrida; la hora real de la captura va en la banda, no dentro de la
  escena fingiendo ser contenido.
- **Tapar lo que se mueve solo:** relojes, contadores, avisos y cualquier zona
  que cambie sin que el paso la toque se cubre antes de capturar — la regla de
  tapar lo sensible ya lo hacía por privacidad; esto lo hace por verdad.
- **El tamaño que importa:** lo que se usa en celular se captura en tamaño de
  celular y lo de escritorio en escritorio; una sola vista ancha esconde los
  quiebres del tamaño real.

## El par antes/después y su diferencia

La captura 0 y la captura del resultado forman un par, y el par se mira junto,
no en turnos separados: el cambio se juzga por lo que difiere entre las dos.
Donde la herramienta lo permita, se genera además la imagen de diferencia —
los píxeles que cambiaron — y esa imagen también es evidencia: un cambio que
tocó lo que no debía se ve ahí antes de que se vea en la pieza. Si el cambio
fue intencional y la diferencia lo confirma, el par pasa a ser la nueva base
pa' la próxima vez.

## El video de muestra: la foto prueba el estado, el video prueba el movimiento

Hay cosas que ninguna captura quieta prueba: que el clic responde, que el
panel abre sin brincar, que el flujo llega al final sin atorarse. Eso se
prueba en movimiento o no se prueba.

- **Cuándo va:** cuando el cambio es un flujo de clics, una transición o una
  interacción. Si el cambio es un estado quieto, el par de fotos basta y el
  video sobra.
- **Los mismos pasos, dos veces:** primero el recorrido sobre la versión con
  la falla, después el recorrido idéntico sobre la versión corregida. Mismos
  clics, mismos datos: la única diferencia entre los dos videos es el arreglo.
- **Que se pueda mirar:** cada estado se sostiene un momento antes de seguir;
  el puntero se dibuja visible, porque el cursor real no sale en la grabación;
  cada acción lleva su rótulo. Un video que pasa volando no prueba nada.
- **Formato universal:** el clip va en un formato que cualquier navegador
  reproduzca, corto y sin nada sensible en pantalla — la misma higiene de
  tapar que rige pa' las capturas.
- **El video no sustituye al par:** el antes/después quieto sigue abriendo el
  HTML. El video va debajo, como la prueba del recorrido completo.

## Ejercer como usuario, no mirar como turista

La evidencia de un comportamiento no es la foto de la pantalla quieta: es
recorrer el camino que el cambio toca, desde un estado conocido, como lo
recorre quien lo usa — entrar, hacer la acción, llegar al resultado. Y si la
pieza vive publicada, la última captura es del lugar vivo tras el despliegue:
lo local probado y lo publicado sin confirmar son dos cosas, y solo cuenta la
segunda.

## Anatomía de una captura

```
┌──────────────────────────────────────────────┐
│ PASO 03   2026-10-21 13:45   Correr pruebas  │  ← negro, siempre
├──────────────────────────────────────────────┤
│                                              │
│            lo que se está probando           │  ← 1280 de ancho
│                                              │
├──────────────────────────────────────────────┤
│ FALLA    1 de 13 falló, no se oculta         │  ← verde / rojo / gris
└──────────────────────────────────────────────┘
```

Todo lo que hace falta saber está dentro de la imagen. Si hay que explicarla en
el chat, la imagen falló.

## Reglas duras

1. **Captura 0 obligatoria.** El estado inicial antes de tocar nada. Sin punto
   de partida no hay comparación, solo afirmación.
2. **Una captura por paso.** No una al final. El valor está en la secuencia.
3. **Anotar mientras, no después.** La hora que aparece es la real del momento.
4. **NO PROBADO se escribe.** Si un paso no se pudo capturar, va con estado
   `no-probado` y una nota de por qué. Eso es honestidad, no fracaso.
5. **Máximo 20 pasos por sesión.** Más de eso no se mira, se hojea.
6. **Máximo 400 KB por imagen.** Si se pasa, se recorta o se baja la calidad.
7. **Nada sensible en pantalla.** Correos, claves, teléfonos y rutas privadas se
   tapan antes de capturar. La evidencia se sube a un repo.
8. **La evidencia no se borra.** Es historial, no basura temporal.

## Cierre de la tarea

Al entregar, el mensaje lleva:

- el archivo `EVIDENCIA.html` adjunto — es la entrega, no un enlace,
- cuántos pasos se capturaron y cuántos quedaron NO PROBADOS,
- una línea de qué **no** se probó.

Nada más. Sin resumen del proceso, sin "quedó increíble".

## Lo que esta skill no es

- No es un documental. El video de muestra es un clip corto del recorrido,
  sin narración ni producción: los clics y el resultado, nada más.
- No es un reporte bonito para el cliente. Es el registro de que la cosa jala.
- No sustituye las pruebas automáticas: las **muestra**. Si no hay tests, la
  captura del comando es la prueba.

## Ejemplo mínimo completo

```bash
D=<proyecto>/evidencia/2026-10-21-descarga-zip
S=<carpeta-de-la-skill>/scripts/evidencia.py
python3 $S init --dir $D --titulo "Descarga del zip en movil"
python3 $S shot --dir $D --paso "Antes: el boton no aparece" --url http://localhost:3000
python3 $S shot --dir $D --paso "Despues: boton verde visible" --url http://localhost:3000
python3 $S shot --dir $D --paso "Corri las pruebas" --cmd "pnpm test" --estado ok
```

Salida: tres PNG anotados y un `EVIDENCIA.html` que se abre en cualquier
navegador y se entiende sin leer una línea de código.
