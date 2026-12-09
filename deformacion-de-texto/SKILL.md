---
name: deformacion-de-texto
summary: "Deformar texto como oficio de diseño: la letra es material que se dobla pa' rellenar huecos, cerrar un logotipo y dar el toque hecho a mano que la IA no da. Trae el mapa de rutas: Photoshop (Warp Text), código abierto verificado (ImageMagick -distort, GIMP, Inkscape, repos chicos) y la web WarpImage con los 17 estilos."
description: "Skill de deformación de texto: qué es deformar diseñando (jugar con las letras, rellenar el espacio, lettering con mano), los 15 estilos de Photoshop y su equivalente abierto, y las rutas pa' deformar y exportar imagen sin depender de un solo programa. Trigger: \"deforma este texto\", \"quiero unas letras así\", \"dobla el título\", \"rellena este hueco con letras\". NO para generar texto 3D (usa /promtnanobanana) ni para modelar letras en 3D."
when_to_use: >
  Cuando se diseña lettering: un logotipo en blanco y negro, el nombre de una canción en un cover, un título que debe seguir una forma o rellenar un hueco de la composición. También cuando se pregunte con qué herramienta abierta se deforma texto y se exporta la imagen, sin Photoshop.
license: MIT
compatibility: "Agent Skills. Rutas: Photoshop, ImageMagick/GIMP/Inkscape (código abierto, CLI o GUI), web WarpImage."
metadata:
  workflow: "text-deformation-design"
  audience: "designers"
  domain: "typography-lettering"
  version: "2.2.0"
---

# Deformación de Texto — la letra se dobla a mano

## Qué es deformar, diseñando
Deformar no es un efecto: es **jugar con las letras**. El diseñador rellena huecos con tipografía, estira una letra pa' que cierre el bloque, arquea el título pa' que abrace la composición, y en ese doblar a mano sale lo que la generación automática no da: **la pieza se ve hecha por alguien**. Un logotipo en blanco y negro vive o muere por esto — sin color ni foto que lo salven, solo letra bien jugada.
Por eso el cierre es manual: la IA genera y deforma sin control (deforma toros y letras sola, y mal); el diseñador deforma CON intención, letra donde va y curva donde pide la forma.

## La historia de la letra que se dobla

La deformación no nació con ningún programa: es un oficio viejo que cada época vuelve a inventar con su herramienta.

- **La tecnopaegnia griega:** los primeros poemas figurados de Occidente — versos de longitud calculada que, apilados, recortan la silueta de lo que nombran: un hacha, un huevo, unas alas. Ahí nace la idea entera: el poema se vuelve la cosa que nombra.
- **Los carmina figurata medievales:** retículas de letras donde ciertos caracteres, realzados con color, dibujan una segunda figura escondida dentro del texto. La letra ya trabajaba dos veces: se leía y se miraba.
- **El caligrama:** la vanguardia le pone nombre, uniendo caligrafía e ideograma — la disposición tipográfica dibuja la figura de aquello que el texto trata. En México lo trabaja Tablada. Del caligrama sale toda la poesía visual y la poesía concreta: la forma también significa.
- **La tipografía expresiva:** el diseño gráfico lo convierte en método de logotipo — la palabra no es la etiqueta de la imagen, la palabra ES la imagen: ligaduras hechas a mano, letras que chocan a propósito, la forma de la palabra actuando su significado.
- **La era digital:** el Warp Text de Photoshop empaqueta el oficio en estilos con nombre y tres controles — curva y distorsión horizontal y vertical — y la letra deformada sigue viva y editable. Lo que el programa automatiza es la geometría; el criterio de qué doblar, cuánto y pa' qué sigue siendo del diseñador, como en la tecnopaegnia.

## La estructura mental detrás: la palabra que se mira

Detrás de deformar hay una sola idea, con tres consecuencias:

1. **Doble lectura.** La palabra se lee y se mira a la vez, y las dos lecturas se refuerzan: lo que dice y la forma que toma dicen lo mismo. Si la forma no aporta al significado, es adorno; si destruye la lectura, ya no es letra, es dibujo.
2. **La forma actúa el significado (tipografía expresiva y semántica).** La deformación fuerte no curva la palabra en abstracto: la convierte en lo que nombra. La palabra que nombra un ojo se curva como un ojo; la que nombra una ola se ondula; la que nombra peso se abulta. La técnica se llama deformación semántica o palabra-imagen: se deforma el contorno de las letras mismas — no se pega un icono al lado ni una imagen encima — y la letra intervenida sigue siendo letra de su fuente.
3. **El blanco también dibuja.** El hueco dentro y entre las letras es parte de la figura: el contorno se traza con texto o se rellena la silueta con texto, y en ambos casos el vacío decide la forma tanto como la tinta.

Regla de tensión: toda deformación semántica vive entre dos fallas — tan poca que no se nota la figura, tanta que se pierde la palabra. El punto bueno es donde la figura se descubre un instante después de leer la palabra.

## El diccionario del cliente: sus palabras → la operación

El cliente pide las deformaciones EN PALABRAS, no con nombres de técnica. Antes de tocar cualquier herramienta, su frase se traduce a la operación que la cumple:

- **«Que se vea humano» / «hecho a mano»:** curva orgánica e irregularidad deliberada — línea base viva que sube y baja sin patrón, deformación desigual letra a letra, nada de arco perfecto y simétrico de máquina. Lo humano se lee en la imperfección controlada: si la curva se puede describir con una sola fórmula limpia, no es humana.
- **«Que las letras formen algo» / «que se parezca a lo que dice»:** deformación semántica — la palabra adopta la forma de lo que nombra, por contorno o por relleno de la silueta, y puede llevar una letra-icono: una letra que se fusiona con el objeto, la insignia o el banner del tema sin dejar de leerse como letra.
- **«Juega con los iconos / con los banners»:** las letras se componen CON los elementos del tema — ligaduras, choques deliberados entre letras, una letra que abraza o sostiene el banner — en vez de texto plano flotando encima de la escena.
- **«Rellena este hueco»:** deformación por envolvente — la palabra crece, se comprime o se curva hasta cerrar la forma exacta del espacio dado.

La traducción se declara antes de ejecutar: la frase → operación → técnica con nombre → ruta. Si la frase no se puede traducir a una operación concreta, se pregunta con la traducción propuesta, no se deforma a ciegas.

## Cuándo se deforma
1. **Logotipos y lettering**: la palabra se ajusta a una forma (arco de sello, bloque compacto, insignia).
2. **Rellenar un hueco real** de la composición: el texto crece, se comprime o se curva hasta cerrar el espacio sin dejar aire muerto.
3. **Seguir un elemento**: el borde de un río, un camino, el lomo de una forma, el contorno de una foto.
4. **Cover arts**: el nombre de la canción entra AL FINAL y se dobla según la escena ya resuelta: plano, arco leve o acostado en la perspectiva del piso.

## Los estilos (el diálogo Deformar texto de Photoshop)
Ninguno · Arco · Arc Lower · Arc Upper · Arco inferior · Abultamiento · Concha inferior · Concha superior · Bandera · Onda · Pez · Ascenso · Ojo de pez · Inflar · Compresión · Torsión — cada uno con Bend + distorsión horizontal + distorsión vertical.
Regla de lectura: la deformación se nota en la forma, no en el esfuerzo — si el nombre no se lee en 3 segundos y en miniatura, sobra curva.

## El código abierto que lo hace como Photoshop — y lo que su código enseña

Sí existe un proyecto abierto que replica los estilos de Photoshop con su misma matemática: `@warpimage/core`, el motor tras warpimage.com — sin dependencias, licencia MIT, corre en navegador o en servidor. Su código se leyó aquí completo, junto con el de `csswarp.js` (texto sobre trayectorias Bézier) y el de las mallas tipo parche de Coons (`warp-grid`). Lo que el código enseña, y esto manda sobre cualquier descripción de revista:

1. **Toda deformación es una sola cosa: una función que mueve puntos.** Cada punto del bloque de texto tiene una posición (u, v) dentro de su cuadrado — u de izquierda a derecha, v de arriba abajo — y la deformación es la regla que dice dónde cae cada punto. Cambia la regla y cambia el estilo; todo lo demás es interfaz.
2. **Los contornos se aplanan a puntos, se deforman y se reconstruyen.** La letra llega como curvas Bézier, se convierte en muchos puntos, la función los mueve, y el resultado se simplifica de vuelta a curvas. Por eso una deformación se puede aplicar igual a texto, a un trazo SVG o a una malla de imagen: pa' la función, todo son puntos.
3. **Los dos deslizadores de Photoshop son un paso compartido, no parte de cada estilo.** La distorsión horizontal y la vertical se aplican DESPUÉS de la forma principal, como un adelgazamiento en perspectiva: un lado del bloque se encoge respecto al otro. Estilo = forma + ese paso final opcional.
4. **La envolvente que conserva la lectura tiene truco, y el código lo declara:** bordes superior e inferior curvos, lados rectos, y toda línea vertical del diseño corriendo recta de la curva de arriba a la de abajo. La envolvente libre de cuatro lados curvos (parche de Coons completo) vuelve la letra inestable rápido; la envolvente legible es la restringida.
5. **La malla libre es la generalización:** una rejilla de puntos de control con interpolación suave — mover un punto dobla su vecindad sin pliegues y los bordes se quedan quietos.

## La lista completa, leída del código

Cada estilo, en su receta geométrica exacta — qué se mueve, cómo y dónde es máximo:

- **Arco (Arc):** el bloque entero se mapea sobre un arco de círculo verdadero y las letras ROTAN con él; por eso se lee «texto sobre una curva» y no «texto más alto en medio». La geometría se calcula en unidades de ancho pa' que el círculo sea círculo aunque el bloque sea muy ancho y bajo.
- **Arch:** solo la línea base se curva en una joroba senoidal; las letras conservan su altura. El look universitario/deportivo.
- **Arco inferior / Arco superior (Arc Lower / Upper):** curva un solo borde — el de abajo o el de arriba — y el desplazamiento crece hacia ese borde; el borde contrario queda plano.
- **Abultamiento (Bulge):** la escala vertical se infla al centro con perfil de seno y cae a los lados.
- **Concha inferior / superior (Shell Lower / Upper):** un borde se empuja hacia fuera en joroba y el otro se queda.
- **Bandera (Flag):** una onda senoidal de un período completo corre por todo el bloque.
- **Onda (Wave):** onda senoidal de frecuencia variable — el control de curva decide cuántas ondas — con los extremos anclados pa' que no se despegue.
- **Pez (Fish):** la escala vertical crece al centro y se pellizca en los extremos: silueta de cuerpo de pez.
- **Ascenso (Rise):** pendiente cuadrática — el bloque sube hacia la derecha cada vez más rápido.
- **Ojo de pez (Fisheye):** expansión radial desde el centro que se debilita con la distancia al centro, como lente.
- **Inflar (Inflate):** empuje hacia fuera en ambos ejes, máximo en el centro.
- **Compresión (Squeeze):** el inverso del abultamiento — el centro se acorta y los extremos quedan altos, con un pellizco horizontal leve.
- **Torsión (Twist):** el ángulo de rotación crece conforme avanza el bloque: cada rebanada vertical gira un poco más que la anterior.
- **Perspectiva:** adelgazamiento planar hacia un lado, como si el bloque se alejara hacia un punto de fuga.
- **Sesgo (Skew):** cizalla horizontal — cada fila se desplaza en proporción a su altura.
- **Envolvente:** bordes de arriba y abajo como curvas libres con anclas, lados rectos, verticales rectas (la receta de legibilidad del punto 4).
- **Malla:** rejilla libre de puntos de control; la deformación sin nombre propio, pa' formas que ningún estilo trae.

## Deformaciones nuevas: las que se inventan desde la misma gramática

Como todo estilo es una función de puntos, los estilos nuevos no se esperan: se componen. Combinar dos funciones, invertir una, cambiar su perfil o mover su centro crea un estilo que no existe en ningún menú — y se describe con la misma receta geométrica pa' poder repetirlo:

- **Serpiente:** arco + onda — el bloque se curva en arco mientras su línea base serpentea.
- **Hamaca:** el Arch invertido y pesado al centro — el bloque cuelga de sus extremos.
- **Derretido:** el estiramiento vertical crece hacia abajo, como material que cede con calor y gravedad.
- **Cilindro:** compresión horizontal senoidal — el texto se lee como etiqueta pegada en una botella.
- **Abanico:** rotación de cada rebanada desde un pivote bajo el bloque — las letras se abren como varillas.
- **Escalera:** la línea base cuantizada en escalones en vez de curva continua.
- **Latido:** la onda con perfil triangular en vez de senoidal — quiebres secos, ritmo de máquina.
- **Pliegue creciente:** la bandera cuya amplitud crece de un extremo al otro — tela que el viento agarra al final.
- **Espiral:** torsión + escala radial — el bloque gira y se abre a la vez.
- **Arco en perspectiva:** arco + adelgazamiento — el sello curvo que además se aleja.

Lo que NO cabe en esta gramática y no se debe prometer como deformación: ecos, fantasmas, cortes y duplicados — eso ya es otra operación sobre copias, no una función de puntos.

## Del código al texto: describir la deformación y el logotipo pa' que una IA lo entienda

El código convierte la deformación en función; el texto la convierte en descripción. Una IA entiende una deformación cuando se le describe con el vocabulario de la receta, en este orden:

1. **Qué se mueve:** el bloque entero, solo la línea base, un solo borde, el centro, o radial desde un punto.
2. **Hacia dónde y con qué perfil:** arco de círculo, joroba senoidal, pendiente, expansión radial — la figura geométrica nombrada, no un adjetivo.
3. **Dónde es máximo y dónde es cero:** «máximo al centro, cero en los extremos» vale más que «muy curvado».
4. **Qué queda fijo:** los extremos anclados, un borde plano, las verticales rectas — lo que no se mueve es lo que conserva la lectura.
5. **La magnitud en palabras de proporción:** leve, media, extrema, dicha contra el tamaño del bloque.

Y un logotipo, descrito en texto pa' que una IA lo entienda, se fija con estas líneas — porque un logotipo no es una imagen: es una marca que debe leerse en miniatura, en una sola tinta y sin explicación:

1. **El tipo de marca:** palabra sola (wordmark), emblema, monograma, mascota o símbolo.
2. **Una sola idea:** el concepto único que la marca expresa; tres ideas son tres logotipos peleando.
3. **Un sustantivo concreto de su mundo:** el objeto, material o lugar real del negocio — eso es lo que nadie más de su giro nombra, y de ahí salen las formas que nadie más tiene.
4. **El lenguaje de formas:** geométrico o redondeado, simétrico o no, trazo uniforme o con contraste — y el espacio negativo nombrado como una segunda forma, porque el hueco también significa.
5. **La deformación, si la lleva, con la receta de arriba:** en un wordmark la deformación no es efecto añadido, es parte de la identidad — la palabra actuando lo que nombra.
6. **Los colores contados y planos, y las exclusiones dichas:** sin degradados, sin sombra, sin detalle fino que muera en chico, y dónde debe funcionar más duro: sello, avatar, letrero o papel.

## Rutas pa' hacerlo (verificadas en la web)
### 0. `@warpimage/core` — el motor abierto idéntico a Photoshop (código leído)
Paquete TypeScript MIT, sin dependencias: trae los estilos de Photoshop como funciones listas, la envolvente legible y la malla libre, y exporta SVG (también DXF y PDF). Es la ruta que replica el diálogo Deformar texto sin abrir Photoshop, operable por código desde cualquier máquina.
### 1. ImageMagick — LA ruta abierta seria (CLI, texto → deformado → JPG)
Código abierto, corre local, por comando: ideal pa' operarlo sin abrir ningún programa.
- **Arco real** (el texto se dobla en círculo): `magick -font <fuente> -pointsize 72 -fill white -background none label:"TEXTO" -virtual-pixel background -distort Arc 120 salida.jpg` (documentado en los ejemplos oficiales, usage.imagemagick.org/fonts/).
- **Arqueado/onda** sin doblar en círculo: `-wave -50x640` sobre el texto renderizado.
- **Perspectiva y libre**: `-distort Perspective`, `Bilinear`, `Shepards` (malla por puntos de control: el equivalente abierto del Warp libre) y `Polar`/`Depolar` pa' sellos circulares.
- Exporta JPG/PNG directo. Lo que NO trae: los 15 estilos con nombre de Photoshop — cada estilo se construye con su distort y sus parámetros; la tabla estilo→comando se va llenando aquí con el uso.
### 2. Editores abiertos grandes (GUI, la función vive adentro)
- **GIMP**: Filters > Distorts > **Curve Bend** (curva libre arriba/abajo), Warp Transform (pincel que empuja la letra) y Polar Coordinates; exporta JPG. Automatizable por Script-Fu en lote.
- **Inkscape**: Path Effects > **Envelope Deformation** (la envolvente de 4 curvas, lo más cercano al Warp de Photoshop) y texto en trazado; exporta PNG por CLI.
### 3. Repos chicos de código abierto (solo esa función; chicos, auditar antes de adoptar)
- `vlazic/savijeni-natpis` (2026-11, ★0): generador de lettering en bloque doblado → SVG o PNG transparente. Exactamente la función buscada; recién nacido, sin comunidad.
- `dirkweber/csswarp.js` (★239, 2015): dobla texto HTML sobre un trazo arbitrario (web, viejo, licencia sin declarar en el repo).
- `benmorris44/EnvelopeDistortion` (MIT, 2013, ★6): distorsión por envolvente en canvas.
- `sgasse/perspectives` (Rust/WASM, ★0): texto deformado en perspectiva.
### 4. WarpImage (web, NO es código abierto — referencia y atajo)
warpimage.com: trae los **17 estilos con los nombres de Photoshop** y sliders de Bend, exporta PNG/JPG (gratis con límite de 1,600 px; más resolución es de paga). Sirve de referencia visual de qué hace cada estilo y de atajo sin instalar nada; NO es la ruta soberana.
### 5. Photoshop
Warp Text sobre texto vivo o Transform/Warp sobre Smart Object — nunca rasterizar antes de deformar; deformar es el último paso, con la escena ya montada.

## Veredicto asentado
ACTUALIZADO tras leer el código: sí existe un proyecto abierto dedicado a deformar con los estilos de Photoshop — `@warpimage/core` (MIT, sin dependencias, el motor de warpimage.com), con los estilos implementados como funciones de puntos y salida a SVG listo pa' corte e impresión. La función, fuera de él, vive repartida: seria en ImageMagick (CLI), completa en GIMP/Inkscape (editores), y en repos chicos sin comunidad. La ruta propia viable: ese motor operado por código + esta skill como el criterio de diseño. Si un día se forja herramienta propia, nace de aquí, no de cero.
