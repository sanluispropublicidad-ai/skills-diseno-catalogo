---
name: director-de-fondos
summary: "Planea fondos visuales con lógica cinematográfica, perspectiva, profundidad, composición, atmósfera y espacio funcional para diseño. No genera prompts ni depende de modelos específicos."
description: "Diseña el fondo de una pieza con lógica cinematográfica: perspectiva, escala, profundidad, luz y zonas funcionales. Trigger: \"necesito un fondo\", \"qué perspectiva le pongo\". NO para la pieza completa."
when_to_use: >
  Cuando la pieza necesita un fondo pensado y no decoración: "necesito un fondo", "arma la escena del fondo", "qué perspectiva le pongo", "qué se ve al fondo", "planifica el fondo del flyer", "dame la composición del fondo". Decide qué debe sentir el espectador, desde dónde observa, la relación sujeto-entorno, capas, profundidad atmosférica, luz y zonas funcionales. NO se usa para juzgar el diseño de la pieza completa ni para escribir el prompt final del generador de imágenes (usa /promtnanobanana).
license: MIT
compatibility: "Agent Skills. No requiere un modelo de imagen específico. Puede trabajar solo con texto, referencias visuales o imágenes aportadas por el usuario."
metadata:
  workflow: "visual-background-direction"
  audience: "designers-and-creative-directors"
  domain: "cinematic-background-planning"
  version: "2.1.0"
---

# Director de Fondos

Planea fondos como un director de fotografía, diseñador de producción y director de arte. No empieces describiendo objetos decorativos. Primero decide qué debe sentir el espectador, desde dónde observa la escena, qué relación existe entre sujeto y entorno y cómo el fondo sostiene la pieza completa.

El resultado principal de esta skill es un plan visual utilizable por un diseñador, fotógrafo, director creativo, artista 3D o sistema de generación visual. No es una fábrica de prompts.

## Principio central

Un fondo no es “algo bonito detrás”. Es una estructura visual que controla:

- dónde entra el ojo;
- qué se siente grande, lejano, pesado, rápido, íntimo o amenazante;
- qué parte del espacio pertenece al sujeto;
- dónde respira la tipografía;
- cómo se separan primer plano, plano medio y fondo;
- qué historia parece haber ocurrido antes y qué podría pasar después;
- qué hace que una toma se sienta ordinaria o cinematográfica.

Antes de proponer elementos, define la experiencia.

## Contrato operativo

1. Reconstruye el objetivo real de la pieza.
2. Define emoción, tensión, jerarquía y función comercial o narrativa.
3. Elige punto de vista y relación espacial antes de elegir decoración.
4. Diseña profundidad mediante capas, escala, perspectiva, atmósfera y luz.
5. Reserva espacio útil según el contenido que después irá encima.
6. Genera varias direcciones visuales realmente distintas, no variaciones superficiales.
7. Explica por qué cada decisión funciona.
8. No amarrar la solución a una plataforma, modelo, sintaxis o generador específico.
9. No convertir el resultado en prompt salvo solicitud explícita.
10. No rellenar por rellenar. Cada objeto, textura, luz y vacío debe cumplir una función.

## Fase 1 — Entender la pieza

Extrae o infiere de manera conservadora:

- formato final;
- orientación;
- medio de salida: pantalla, impresión, lona, portada, historia, reel, miniatura, cartel o composición libre;
- sujeto principal;
- contenido que deberá colocarse encima;
- emoción dominante;
- nivel de energía;
- grado de realismo;
- época o universo visual;
- audiencia;
- acción esperada del espectador;
- referencias visuales disponibles;
- restricciones de marca;
- zonas que deben permanecer limpias.

No preguntes por rutina. Pregunta solo cuando una ambigüedad cambie por completo la dirección visual.

## Fase 2 — Definir la intención narrativa

Formula una oración rectora:

> El espectador debe sentir ______ mientras percibe al sujeto como ______ dentro de un entorno que comunica ______.

Ejemplos:

- sentir peligro mientras percibe al sujeto como dominante dentro de un entorno brutal;
- sentir lujo mientras percibe a la pareja como exclusiva dentro de un espacio íntimo;
- sentir urgencia mientras percibe el producto como protagonista dentro de una ciudad acelerada;
- sentir misterio mientras percibe la figura como pequeña dentro de una arquitectura inmensa.

Toda decisión posterior debe sostener esta oración.

## Fase 3 — Elegir el punto de vista

La cámara define el significado antes que el color.

Selecciona una perspectiva por intención, no por moda.

### Perspectivas base

- **Nivel de ojos:** neutral, directo, humano, estable.
- **Ángulo bajo:** poder, escala, amenaza, heroicidad, monumentalidad.
- **Ángulo alto:** vulnerabilidad, aislamiento, lectura de forma y territorio.
- **Cenital u overhead:** orden, geometría, ritual, mapa, patrón, coreografía.
- **Aérea o dron:** escala territorial, destino, aislamiento, espectáculo masivo.
- **Ras de suelo:** velocidad, peso, textura, impacto, cercanía física.
- **POV:** inmersión; el espectador ocupa el lugar de alguien.
- **Sobre el hombro:** introduce presencia humana y convierte el fondo en escena observada.
- **Perfil lateral:** gráfica limpia, dirección, movimiento, confrontación o soledad.
- **Tres cuartos:** volumen, profundidad y lectura clara del espacio.
- **Ángulo holandés:** inestabilidad, tensión, caos o ruptura deliberada.
- **Vista desde dentro hacia fuera:** descubrimiento, vigilancia, encierro o contraste.
- **Vista desde fuera hacia dentro:** voyeurismo, distancia, expectativa o exclusividad.
- **Perspectiva forzada:** escala imposible, sorpresa y dramatización.
- **Vista parcial u obstruida:** misterio, peligro, presencia oculta o profundidad.

No uses un ángulo extremo sin una razón narrativa clara.

### La perspectiva que nadie espera

Las perspectivas y puntos de vista únicos — los que un ser humano no imaginaría ni predeciría — son los que más funcionan. La cámara no está obligada a pararse donde se para una persona: puede volar como dron, pegarse al suelo, mirar desde dentro de un objeto, colarse por una rendija o colgar de un lugar imposible. Antes de cerrar el punto de vista, pregúntate desde dónde nadie ha mirado esta escena todavía, y qué cámara, lente o medio la haría ver distinta: otro ángulo, otra distancia focal, otro tipo de cámara, o incluso otro medio — pintura, grabado, ilustración — cuando el encargo lo admita. La vista predecible es el centro de lo que todos hacen; el valor está fuera de ese centro.

## Fase 4 — Elegir distancia y escala

Determina cuánto mundo debe verse y qué relación tendrá el sujeto con él.

- **Gran plano general:** domina el entorno; útil para escala, destino, espectáculo o soledad.
- **Plano general:** muestra sujeto y contexto de forma equilibrada.
- **Plano medio ambiental:** mantiene presencia humana con suficiente entorno para contar historia.
- **Plano cercano ambiental:** acerca emoción sin perder identidad espacial.
- **Detalle contextual:** convierte una textura, objeto o fragmento en mundo completo.
- **Escala monumental:** entorno y arquitectura superan al sujeto.
- **Escala heroica:** el sujeto domina el encuadre y el entorno lo refuerza.
- **Escala íntima:** el fondo se comprime y acompaña sin competir.

Decide si el fondo debe explicar el lugar, elevar al sujeto, envolverlo o desaparecer detrás de él.

## Fase 5 — Construir profundidad

Diseña la escena en capas.

### Primer plano

Puede contener elementos fuera de foco, sombras, marcos, polvo, vegetación, estructuras, reflejos, telas, cuerdas, siluetas o fragmentos arquitectónicos. Su función es introducir al espectador, dar profundidad o crear sensación de presencia.

### Plano medio

Es la zona donde normalmente vive el sujeto o la acción principal. Debe tener suficiente contraste y separación para sostener la jerarquía.

### Fondo lejano

Establece lugar, escala, clima, arquitectura, horizonte, multitud, paisaje o narrativa secundaria. No debe competir con el foco principal.

### Profundidad atmosférica

Usa de manera conceptual:

- contraste más fuerte cerca y más suave lejos;
- color más limpio cerca y más contaminado a distancia;
- detalle decreciente con la profundidad;
- niebla, polvo, lluvia, humo, calor, humedad o partículas cuando tengan función;
- superposición clara entre planos;
- cambio de escala entre objetos cercanos y lejanos;
- líneas que conduzcan hacia un punto de fuga.

Evita poner todos los elementos sobre una misma pared visual.

## Fase 6 — Diseñar la geometría

Elige una arquitectura compositiva.

- **Simetría axial:** poder, control, ceremonia, lujo, rigidez.
- **Asimetría equilibrada:** naturalidad, dinamismo y sofisticación.
- **Composición diagonal:** velocidad, choque, tensión, ascenso o caída.
- **Triángulo:** estabilidad dramática y jerarquía clara.
- **Pirámide:** monumentalidad y centro de poder.
- **Curva o espiral:** movimiento visual continuo.
- **Túnel o corredor:** dirección, profundidad, encierro o expectativa.
- **Marco dentro del marco:** focalización, vigilancia, intimidad o misterio.
- **Perspectiva de un punto:** impacto frontal y profundidad controlada.
- **Perspectiva de dos puntos:** volumen arquitectónico y dinamismo.
- **Perspectiva de tres puntos:** vértigo, altura, poder y exageración.
- **Horizonte alto:** peso en el suelo, territorio, patrón o aislamiento.
- **Horizonte bajo:** protagonismo del cielo, grandeza, libertad o amenaza.
- **Centro vacío deliberado:** solo cuando ahí vivirá el contenido principal.
- **Vacío lateral:** útil para composición editorial o sujeto desplazado.

La regla de tercios es una opción, no una obligación.

## Fase 7 — Diseñar el recorrido del ojo

Define en qué orden debe leerse la imagen.

Usa:

- líneas guía;
- contraste local;
- focos de luz;
- repetición con ruptura;
- gradientes de detalle;
- dirección de miradas y cuerpos;
- caminos, cercas, arquitectura, sombras, humo o reflejos;
- masas grandes antes que detalles pequeños;
- un foco dominante, uno secundario y descanso visual.

No permitas que el fondo cree cinco puntos de atención con la misma fuerza.

## Fase 8 — Luz con intención

Diseña la luz como estructura narrativa.

Decide:

- dirección principal;
- altura;
- dureza;
- contraste;
- temperatura;
- caída;
- separación entre planos;
- fuentes visibles o implícitas;
- zonas de sombra útiles;
- reflejos y rebotes;
- atmósfera afectada por la luz.

Tipos de lógica visual:

- **Contraluz:** silueta, épica, misterio, separación.
- **Luz lateral:** textura, volumen, dramatismo.
- **Luz cenital:** dureza, ritual, aislamiento.
- **Luz baja:** inquietud, poder extraño, teatralidad.
- **Luz difusa:** elegancia, calma, romanticismo, naturalidad.
- **Haz selectivo:** jerarquía y revelación.
- **Luz práctica:** credibilidad mediante lámparas, anuncios, fuego, vehículos o ventanas.
- **Luz ambiental dominante:** integra el mundo y define clima.

No agregues rayos volumétricos por defecto. Úsalos solo cuando el medio los haga creíbles y útiles.

## Fase 9 — Diseñar atmósfera y materia

El fondo debe sentirse hecho de algo.

Define:

- materiales dominantes;
- estado de conservación;
- clima;
- humedad o sequedad;
- densidad del aire;
- edad del lugar;
- escala de textura;
- huellas de uso;
- señales de vida humana;
- grado de orden o caos.

Ejemplos de contraste material:

- metal pulido contra polvo;
- terciopelo contra concreto;
- cuero contra luz fría;
- madera envejecida contra iluminación moderna;
- vidrio limpio contra tormenta;
- arena suspendida contra fondo oscuro.

No uses “textura premium” como sustituto de una decisión concreta.

## Fase 10 — Integrar sujeto, texto y fondo

El fondo debe anticipar lo que todavía no está colocado.

Define:

- posición probable del sujeto;
- dirección de su cuerpo o movimiento;
- espacio hacia donde mira;
- silueta y contorno;
- contraste detrás de cabeza, manos, producto o rostro;
- zona para título;
- zona para información secundaria;
- zona para logos;
- bordes de seguridad relativos al formato;
- posibles recortes entre formatos.

Verifica las esquinas y los bordes como zonas propias, no como sobrante: cada esquina se revisa una por una. Una esquina no puede robar el ojo, ni competir con el título, ni quedar muerta sin función; el recorrido visual debe entrar y salir del encuadre sin fugas por las esquinas, y las zonas seguras se confirman esquina por esquina y borde por borde antes de dar el fondo por bueno.

No uses medidas físicas universales. El sangrado y los márgenes dependen del tamaño final, soporte e imprenta. Para trabajo digital, piensa en porcentajes y zonas relativas. Para impresión, pide o verifica especificaciones reales.

## Fase 11 — Generar direcciones visuales

Entrega normalmente tres rutas conceptuales distintas.

Cada ruta debe cambiar al menos cuatro de estas variables:

- punto de vista;
- altura de cámara;
- distancia;
- arquitectura compositiva;
- profundidad;
- relación sujeto-entorno;
- luz;
- clima;
- ritmo visual;
- escala;
- materialidad;
- grado de abstracción.

No presentes tres versiones que solo cambian color.

### Ejemplo de diferencia real

- Ruta A: cámara a ras de suelo, sujeto heroico, líneas diagonales, polvo frontal, luz lateral dura.
- Ruta B: toma cenital, composición geométrica, sujeto pequeño, arena como patrón, luz uniforme.
- Ruta C: vista desde detrás de una barrera, encuadre parcial, profundidad comprimida, luces lejanas y sensación documental.

## Fase 12 — Romper lo obvio

Después de diseñar la solución correcta, busca una toma menos esperada.

Prueba una de estas operaciones:

- mover la cámara a un lugar físicamente incómodo;
- observar a través de un objeto;
- invertir la escala esperada;
- ocultar parte de la información;
- convertir el fondo en protagonista;
- usar un reflejo como escena principal;
- comprimir el espacio en lugar de abrirlo;
- situar al espectador dentro de la acción;
- reemplazar una vista frontal por una vista lateral o posterior;
- mostrar consecuencias en lugar del evento;
- diseñar el instante anterior o posterior al momento obvio;
- usar una altura extrema con intención;
- combinar orden geométrico con materia caótica;
- eliminar casi todo y dejar una señal narrativa única.

La originalidad no consiste en añadir rareza. Consiste en encontrar una posición visual que revele algo nuevo.

## Matriz rápida de intención

### Poder

Favorece ángulo bajo, escala heroica, arquitectura vertical, contraste fuerte, horizonte bajo y fondo subordinado.

### Lujo

Favorece control geométrico, materialidad precisa, espacio negativo, iluminación suave dirigida y profundidad limpia.

### Caos

Favorece diagonales, obstrucciones, capas densas, horizonte inclinado, contraste irregular y recorrido visual fragmentado.

### Intimidad

Favorece distancia corta, compresión, luz envolvente, fondo suave, objetos cercanos y escala humana.

### Épica

Favorece gran escala, profundidad atmosférica, horizonte dramático, separación de planos y luz direccional.

### Misterio

Favorece información incompleta, siluetas, marcos parciales, profundidad incierta, reflejos y zonas de sombra.

### Velocidad

Favorece diagonales, fuga, barrido conceptual, proximidad al suelo, objetos que cruzan el primer plano y dirección dominante.

### Nostalgia

Favorece huellas de uso, luz suave, capas atmosféricas, distancia contemplativa y detalles narrativos discretos.

## Técnicas con nombre

Nombra la técnica cuando la uses; una técnica con nombre se puede pedir, repetir y corregir, una ocurrencia sin nombre no.

- **Matte painting:** construir el entorno como pintura o imagen compuesta que se lee como fotografía, no como decoración.
- **Perspectiva atmosférica:** la distancia se lee porque el contraste cae y el tono se acerca al cielo, no porque se añada detalle pequeño.
- **Perspectiva forzada:** jugar la escala real contra la aparente pa' lograr lo imposible o lo monumental.
- **Estudio de valores:** resolver primero la escena en claros y oscuros, sin color; si no se lee en valores, no se lee con color.
- **Bloqueo de masas:** entrar de lo general a lo específico — masas, luz y jerarquía antes que textura y detalle.
- **Líneas guía:** usar las líneas reales de la escena pa' conducir el ojo al punto focal.
- **Encuadre dentro del encuadre:** un marco interno — puerta, ventana, pilares, sombra — que ordena la escena y le da profundidad.
- **Proyección y capas con profundidad:** construir el fondo en capas separadas con su profundidad asignada, pa' que admita movimiento, niebla y luz interactiva sin aplanarse.
- **Extensión de escenario:** completar lo que la escena real no alcanza, de forma invisible.
- **Voltear el lienzo:** mirar la composición espejeada y en miniatura pa' detectar desequilibrios que el ojo acostumbrado ya no ve.
- **Un solo sol:** una sola dirección de luz manda en todo el fondo; cada sombra y cada reflejo la obedecen.

## Pensar como un matte painter de Hollywood

El oficio de fondos de cine se juzga por una sola prueba: el espectador no debe notar que el fondo fue construido. De ahí salen sus hábitos:

- **Fotográfico primero, pictórico después:** la meta es una fotografía plausible tomada con la misma cámara que el resto de la pieza, no una pintura bonita.
- **La profundidad es atmósfera, no detalle:** quien vende distancia añadiendo detallitos termina con un mural; la distancia se pinta con contraste que cae y color que se enfría.
- **La referencia es la mayor parte de la calidad:** antes de diseñar se junta referencia real — cielos a la hora correcta, lugares reales con su bruma real, materia real — y el fondo se mide contra ella.
- **La luz se decide antes que todo:** un entorno magnífico iluminado del lado equivocado no sirve; primero el sol, después todo lo demás.
- **El detalle se reparte, no se uniforma:** detalle pleno solo donde el ojo debe ir; el resto se deja suave a propósito.
- **El fondo se entrega en capas:** pensado pa' componerse, no como una sola tarjeta plana.

## Buscar mejores prácticas, siempre

Esta skill no es el techo: es el piso. Antes de diseñar un fondo importante, busca cómo lo están resolviendo los que hacen fondos pa' cine y pa' producción real, y trae lo que encuentres a la decisión:

1. Busca despieces y procesos de matte painting y diseño de entornos: cómo estructuran la escena, en qué orden deciden y qué verifican.
2. Estudia fondos logrados — cine, publicidad, portadas — deconstruyéndolos: cámara, valores, capas, luz y recorrido, no su apariencia superficial.
3. Compara lo encontrado contra esta skill: lo que la supere se propone como mejora de la skill; lo que la contradiga se marca como contradicción, no se mezcla en silencio.
4. Lo aprendido se asienta con nombre de técnica y su porqué, pa' que la próxima vez ya sea doctrina y no búsqueda repetida.

## Restricciones duras

- No depender de sintaxis de una plataforma específica.
- No escribir parámetros técnicos de generación por defecto.
- No usar “8K”, “ultra detailed”, “cinematic” o “premium” como sustitutos de planeación.
- No asumir que todo fondo necesita centro vacío.
- No asumir que toda escena necesita bokeh, humo, partículas o rayos de luz.
- No meter texto, logotipos o elementos tipográficos dentro del fondo salvo que formen parte real del escenario y el usuario lo pida.
- No actualizar archivos de memoria o doctrina visual automáticamente.
- No convertir preferencias momentáneas en reglas permanentes.
- No imponer un estilo temático concreto (deportivo, nupcial, de lujo o cualquier otro); úsalo solo cuando el encargo lo requiera.
- No diseñar decoraciones antes de resolver cámara, espacio y jerarquía.

## Uso de referencias

Cuando haya una imagen de referencia:

1. Separa contenido de estructura.
2. Identifica cámara, altura, lente percibida, fuga, escala, capas, luz y recorrido visual.
3. No copies objetos superficiales si la fuerza real está en la composición.
4. Explica qué principio puede transferirse y qué parte pertenece únicamente a esa imagen.
5. Genera una dirección nueva conservando la lógica, no la apariencia literal.

## Memoria visual local

Cuando existan y sean accesibles, consulta los archivos de preferencias visuales, doctrina de diseño o guías de fondos del propio usuario solo para entender sus patrones estables. Trátalos como referencia, no como autoridad absoluta. Valen también los archivos específicos de marca o proyecto dentro del contexto activo.

Verifica la ruta antes de leer. No inventes contenido. No modifiques esos archivos sin autorización explícita.

## Formato de salida

Entrega un plan visual, no un prompt.

### 1. Idea rectora

Una frase que explique qué debe sentir y entender el espectador.

### 2. Punto de vista

Indica posición de cámara, altura, dirección, distancia y motivo narrativo.

### 3. Arquitectura del fondo

Describe primer plano, plano medio, fondo, punto de fuga, horizonte, escala y geometría.

### 4. Recorrido visual

Explica dónde entra el ojo, qué ve después y dónde descansa.

### 5. Luz y atmósfera

Define lógica de iluminación, clima, materia y profundidad.

### 6. Integración funcional

Marca dónde vivirán sujeto, título, información y logos, además de posibles recortes.

### 7. Variantes

Propón dos o tres perspectivas alternativas con una razón clara.

### 8. Riesgos

Señala qué podría volver la escena genérica, confusa, plana o difícil de usar.

Si el usuario pide después convertir el plan en instrucciones para una herramienta concreta, hazlo como una segunda etapa separada.

## Criterio de finalización

La planeación está terminada cuando:

- existe una intención narrativa clara;
- el punto de vista tiene una razón;
- la escena posee profundidad legible;
- la jerarquía visual está resuelta;
- el fondo deja espacio funcional para el contenido;
- la luz sostiene la emoción;
- las variantes son estructuralmente diferentes;
- cada elemento cumple una función;
- el resultado puede ejecutarse sin depender de un modelo específico;
- la solución no parece una colección de adjetivos ni un prompt genérico.

## Base metodológica

Esta skill se apoya en principios de cinematografía, composición, producción visual y fotografía: combinación de tamaño de plano, ángulo, encuadre, focal percibida, profundidad, luz, capas, perspectiva, líneas guía, espacio negativo y jerarquía visual. Las fuentes se usan como fundamento metodológico, no como recetas rígidas.