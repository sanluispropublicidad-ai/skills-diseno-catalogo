---
name: testing-validacion
description: "Valida con evidencia que un entregable funciona: qué se probó, en qué entorno y qué regresiones se buscaron. Trigger: \"prueba esto a ver si funciona\", \"no rompí nada\". NO para calidad editorial (usa /revision-calidad)."
when_to_use: >
  Cuando una skill dice "terminado" y hay que demostrarlo: "prueba esto a ver si funciona", "valida que haya quedado bien", "hazle QA funcional", "corre el build y dime si jaló", "confírmame que no rompí nada", "necesito evidencia de que funciona". Exige qué se probó, en qué entorno, qué se esperaba, qué ocurrió y qué regresiones se buscaron. NO se usa para evaluar claridad, completitud, coherencia o mantenibilidad (usa /revision-calidad) ni para diagnosticar fallas reproducibles o decidir qué construir (usa /descubrimiento-requisitos).
license: MIT
compatibility: "Agent Skills. Aplicable a código, scripts, sitios, documentos, datos, archivos convertidos, diseños e investigaciones según las herramientas disponibles."
metadata:
  workflow: "evidence-based-validation"
  version: "1.0.0"
  scope: "cross-project"
---

# Testing y validación

## Objetivo

Demostrar, mediante pruebas observables y reproducibles, que un entregable satisface sus criterios funcionales y no ha roto capacidades existentes.

Esta skill no acepta “terminado”, “parece bien” o “debería funcionar” como evidencia.

Su trabajo es responder:

- ¿Qué se probó?; ¿En qué entorno?; ¿Qué resultado se esperaba?.
- ¿Qué ocurrió realmente?; ¿Dónde está la evidencia?; ¿Qué no pudo probarse?.
- ¿Qué regresiones se buscaron?; ¿Cuál es el estado final verificable?.

## Protocolo de activación

### Activa esta skill cuando

- una skill terminal afirma haber creado o modificado un entregable;; se generó código, script, HTML, aplicación, extensión, configuración o automatización;; se convirtió, exportó o procesó un archivo;.
- se produjo JSON, CSV, YAML, base de datos u otra salida estructurada;; se elaboró un diseño con dimensiones, formato o restricciones técnicas;; se completó una investigación con afirmaciones verificables;.
- se modificó una función existente;; el usuario pide probar, validar, comprobar, verificar, ejecutar o confirmar;; debe decidirse si algo puede marcarse como listo;.
- `debugging-recuperacion` afirma haber corregido una falla.

### No actives esta skill cuando

- todavía se están definiendo requisitos;; no existe entregable ni cambio que probar;; hay una falla conocida que requiere diagnóstico causal: usa `debugging-recuperacion`;.
- el objetivo es evaluar claridad, completitud, coherencia o calidad editorial: usa `revision-calidad`;; el usuario sólo pide una explicación conceptual;; el resultado depende exclusivamente de una preferencia subjetiva sin criterio verificable.

### Relación con otras skills

- `debugging-recuperacion` encuentra y corrige la causa de una falla.
- `testing-validacion` demuestra si el comportamiento esperado se cumple.
- `revision-calidad` evalúa si el entregable está bien hecho, completo y coherente.

Orden recomendado al cerrar un trabajo:

1. producción del entregable;
2. `testing-validacion`;
3. `debugging-recuperacion` si algo falla;
4. nueva ejecución de `testing-validacion`;
5. `revision-calidad`;
6. entrega.

## Principios de validación

### Evidencia sobre declaración

Una afirmación de éxito necesita evidencia concreta:

- salida de comando;; código de salida;; archivo existente y legible;.
- comparación de esquema;; captura o render;; hash, dimensiones o metadatos;.
- resultado de prueba automatizada;; inspección reproducible;; fuentes que respaldan una afirmación;.
- comparación antes/después;; registro de comportamiento.

### Prueba proporcional al riesgo

A mayor impacto potencial, mayor cobertura:

- cambio local pequeño: prueba focal + regresión cercana;; cambio transversal: pruebas focales, integración y regresión;; datos, seguridad o producción: respaldo, entorno aislado, pruebas negativas y rollback;.
- conversión de archivos: integridad, apertura, contenido y reproducibilidad;; investigación: trazabilidad de afirmaciones, actualidad y contradicción.

### No confundir verificaciones

- existencia no demuestra integridad;; parseo no demuestra semántica;; ejecución sin error no demuestra resultado correcto;.
- una captura no demuestra interacción;; una prueba unitaria no demuestra integración;; un render correcto no demuestra dimensiones finales;.
- una fuente no demuestra consenso;; un caso feliz no demuestra resistencia a entradas inválidas.

## Entradas mínimas

Recopila:

- objetivo del entregable;; criterios de aceptación explícitos;; comportamiento previo que debe preservarse;.
- archivos y componentes creados o modificados;; comandos de ejecución o prueba;; entorno, versiones y dependencias;.
- entradas representativas;; casos límite conocidos;; restricciones de formato, dimensiones, esquema o compatibilidad;.
- riesgos;; evidencia generada por la skill productora;; definición observable de éxito.

Si no existe criterio de aceptación, deriva uno mínimo desde la petición original y márcalo como inferido.

No inventes requisitos no solicitados para hacer fallar el entregable.

## Estados de validación

Usa sólo estos estados:

- `PASS`: todos los criterios críticos probados pasaron; `PASS_CONDICIONAL`: lo probado pasó, pero quedan validaciones no críticas o dependientes de otro entorno; `FAIL`: al menos un criterio crítico produjo resultado incorrecto.
- `BLOQUEADO`: falta acceso, herramienta, entorno, credencial o entrada indispensable; `NO_EJECUTADO`: no se realizó una prueba; debe incluir causa concreta; `NO_APLICA`: prueba justificadamente irrelevante para el entregable.

No uses `PASS` cuando exista una prueba crítica `NO_EJECUTADO`.

## Proceso obligatorio

### Fase 0 — Congelar el objeto de prueba

Antes de probar:

1. identifica la versión exacta;
2. registra ruta, archivos y estado del repositorio;
3. evita que el entregable cambie durante la validación;
4. conserva una copia o diff cuando sea necesario;
5. distingue artefacto fuente de artefacto generado;
6. identifica si las pruebas pueden modificar datos;
7. usa un entorno seguro para acciones destructivas.

La evidencia debe corresponder exactamente al objeto evaluado.

### Fase 1 — Extraer criterios de aceptación

Convierte la petición en criterios verificables.

Cada criterio debe incluir:

- identificador;; requisito;; método de prueba;.
- evidencia esperada;; severidad;; estado.

Ejemplo:

```text
AC-01
Requisito: el archivo HTML abre sin errores críticos.
Método: abrir/renderizar y revisar consola.
Evidencia: render + consola sin error bloqueante.
Severidad: crítica.
```

Separa:

- criterios funcionales;; integridad de archivos;; formato y esquema;.
- compatibilidad;; regresión;; seguridad básica;.
- reproducibilidad;; trazabilidad documental.

### Fase 2 — Inventariar el entregable

Comprueba:

- archivos esperados;; archivos realmente presentes;; tamaño no vacío;.
- extensiones;; rutas y nombres;; referencias internas;.
- dependencias;; recursos enlazados;; archivos temporales o basura;.
- permisos relevantes;; versiones.

Marca cualquier archivo faltante o inesperado.

No asumas que una carpeta creada contiene todo lo necesario.

### Fase 3 — Diseñar la matriz de pruebas

Para cada criterio selecciona una o más:

- prueba estática;; prueba de parseo;; prueba unitaria;.
- prueba de integración;; prueba end-to-end;; prueba de apertura/render;.
- prueba de esquema;; prueba de conversión;; prueba de regresión;.
- prueba negativa;; prueba de límites;; prueba manual guiada;.
- verificación de fuentes;; comparación antes/después.

Incluye primero las pruebas más baratas que puedan invalidar el entregable. Evita ejecutar suites costosas cuando una comprobación básica ya demuestra que el artefacto está roto.

### Fase 4 — Preparar entorno reproducible

Registra:

- sistema operativo;; shell;; runtime;.
- versiones;; dependencias;; variables relevantes sin revelar secretos;.
- directorio de trabajo;; comando exacto;; datos de prueba;.
- precondiciones.

Si no puedes reproducir el entorno, limita el veredicto y marca `PASS_CONDICIONAL` o `BLOQUEADO`.

### Fase 5 — Ejecutar smoke test

Realiza una comprobación mínima de vida:

- el archivo abre;; el programa inicia;; el script ejecuta;.
- el formato parsea;; el recurso principal carga;; la salida se produce;.
- no aparece un error bloqueante inmediato.

Si falla el smoke test:

1. registra evidencia;
2. no continúes pruebas dependientes;
3. marca `FAIL`;
4. deriva a `debugging-recuperacion`.

### Fase 6 — Validar por tipo de entregable

#### Código, script o CLI

Comprueba:

- sintaxis o compilación;; código de salida;; salida esperada;.
- manejo de entradas válidas;; manejo de entradas inválidas;; rutas con espacios;.
- archivos inexistentes;; idempotencia cuando corresponda;; mensajes de error útiles;.
- efectos secundarios;; pruebas existentes;; regresión de funciones vecinas.

No consideres éxito sólo porque el proceso devuelve `0`; valida el resultado producido.

#### HTML, sitio o interfaz

Comprueba:

- apertura y render;; consola;; recursos faltantes;.
- enlaces y rutas;; interacción principal;; estados vacíos y error;.
- responsive cuando sea requisito;; accesibilidad básica cuando aplique;; persistencia;.
- formularios;; compatibilidad objetivo;; ausencia de errores bloqueantes.

Una captura estática no valida interacción.

#### JSON, YAML, CSV o datos estructurados

Comprueba:

- parseo;; esquema;; tipos;.
- campos requeridos;; claves no esperadas;; codificación;.
- duplicados;; relaciones;; valores nulos;.
- precisión;; conservación de orden sólo si es requisito;; round-trip cuando aplique.

No reformatees ni “arregles” datos durante la prueba sin registrar el cambio.

#### Conversión o procesamiento de archivos

Comprueba:

- archivo de salida presente;; apertura real;; tamaño razonable;.
- contenido no vacío;; duración, dimensiones o páginas;; metadatos relevantes;.
- correspondencia con la entrada;; ausencia de truncamiento;; reproducibilidad con el mismo comando;.
- preservación del original;; degradación aceptable.

No confundas extensión correcta con formato válido.

#### Diseño, imagen o multimedia

Comprueba técnicamente:

- dimensiones;; relación de aspecto;; formato;.
- resolución;; duración;; audio/canales cuando aplique;.
- área segura;; elementos requeridos;; texto no cortado;.
- ausencia de recursos faltantes;; compatibilidad con el destino;; archivo exportado real.

La evaluación estética profunda corresponde a `revision-calidad`, no a esta skill.

#### Documento o entregable textual

Comprueba:

- archivo abre;; no está vacío;; secciones obligatorias presentes;.
- referencias internas válidas;; formato de entrega;; codificación;.
- tablas, imágenes o enlaces presentes;; ausencia de placeholders;; versión final identificable.

La calidad de redacción y coherencia profunda corresponde a `revision-calidad`.

#### Investigación o informe

Comprueba:

- cada afirmación importante tiene respaldo;; las fuentes existen y son accesibles;; las fechas y versiones corresponden;.
- la fuente realmente sostiene la afirmación;; existe diferenciación entre hecho e inferencia;; se consideraron contradicciones relevantes;.
- no hay citas fabricadas;; los enlaces o referencias apuntan al recurso correcto;; las conclusiones no exceden la evidencia.

No valides una afirmación sólo porque varias páginas se copian entre sí.

#### Skill de agente

Comprueba:

- carpeta y `SKILL.md`;; frontmatter parseable;; `name` idéntico a la carpeta;.
- `description` no vacía y dentro del límite;; referencias existentes;; ausencia de placeholders;.
- triggers positivos y negativos;; no duplicación obvia;; cuerpo dentro de límites razonables;.
- prueba de activación cuando sea posible.

Una validación YAML no demuestra calidad funcional.

### Fase 7 — Ejecutar casos positivos

Prueba entradas representativas que deben funcionar.

Para cada caso registra:

- entrada;; acción;; esperado;.
- observado;; evidencia;; estado.

Incluye al menos un caso realista, no sólo un ejemplo artificial.

### Fase 8 — Ejecutar casos negativos y de límite

Prueba proporcionalmente:

- entrada vacía;; formato incorrecto;; archivo faltante;.
- valor máximo o mínimo;; caracteres especiales;; ruta con espacios;.
- repetición;; interrupción;; dato parcial;.
- dependencia no disponible;; conflicto de versión.

El objetivo no es romper por deporte, sino confirmar que el sistema falla de forma segura y comprensible.

### Fase 9 — Validar regresión

Identifica comportamiento previo relacionado y comprueba:

- funciones no modificadas pero cercanas;; interfaces consumidas por otros componentes;; formatos de salida anteriores;.
- compatibilidad;; pruebas históricas;; datos existentes;.
- rendimiento crítico;; permisos.

Si no existe baseline, declara esa limitación. No inventes que “nada se rompió”.

### Fase 10 — Comprobar reproducibilidad

Cuando corresponda:

1. limpia sólo artefactos temporales seguros;
2. repite el proceso desde condiciones documentadas;
3. usa el mismo comando;
4. compara salidas;
5. registra diferencias;
6. confirma que el resultado no dependía de estado oculto.

Para salidas no deterministas, compara invariantes en lugar de bytes exactos.

### Fase 11 — Capturar evidencia

La evidencia debe ser suficiente para que otra persona pueda verificar el veredicto.

Puede incluir:

- comando exacto;; salida relevante;; código de salida;.
- ruta;; hash;; diff;.
- captura;; log;; reporte de pruebas;.
- metadatos;; conteo;; dimensiones;.
- consulta;; fuente.

Evita pegar logs enormes. Conserva la sección que prueba el resultado y señala dónde está el registro completo.

### Fase 12 — Clasificar discrepancias

Para cada fallo:

- criterio afectado;; severidad;; esperado;.
- observado;; evidencia;; reproducibilidad;.
- impacto;; si bloquea entrega;; siguiente acción.

Severidades:

- `CRÍTICA`: pérdida de datos, seguridad, corrupción o función central inutilizable;; `ALTA`: criterio esencial incumplido;; `MEDIA`: función parcial, compatibilidad o caso relevante;.
- `BAJA`: defecto no bloqueante;; `INFORMATIVA`: observación sin incumplimiento.

No diagnostiques la causa profunda dentro de esta fase. Deriva a `debugging-recuperacion`.

### Fase 13 — Emitir veredicto

Reglas:

- cualquier discrepancia crítica o alta en criterio obligatorio produce `FAIL`;; una validación crítica no ejecutada produce `BLOQUEADO` o `PASS_CONDICIONAL`, nunca `PASS`;; todas las pruebas críticas y requeridas pasando permiten `PASS`;.
- pruebas opcionales pendientes permiten `PASS_CONDICIONAL` si no ocultan riesgo material;; ausencia de herramientas no convierte automáticamente el entregable en fallido: produce `BLOQUEADO`.

### Fase 14 — Derivar el siguiente paso

- Si hay fallo reproducible: `debugging-recuperacion`; Si funciona pero necesita evaluación de calidad: `revision-calidad`; Si todo pasa y la calidad ya fue revisada: listo para entrega.
- Si falta entorno: especifica exactamente cómo completar la validación; Si el criterio era ambiguo: devuelve la discrepancia a descubrimiento de requisitos.

## Reglas y restricciones

### Debe hacer

- probar el artefacto real;; identificar la versión evaluada;; usar criterios explícitos;.
- registrar esperado y observado;; aportar evidencia;; ejecutar regresión proporcional;.
- declarar pruebas no ejecutadas;; separar fallo observado de causa inferida;; conservar entradas y comandos de reproducción;.
- proteger datos y secretos;; derivar fallas a `debugging-recuperacion`.

### No debe hacer

- aceptar “terminado” sin pruebas;; dar `PASS` porque el archivo existe;; dar `PASS` por una sola captura;.
- inventar que ejecutó herramientas no disponibles;; corregir silenciosamente durante la validación;; borrar datos para preparar pruebas;.
- probar en producción sin autorización;; exponer credenciales;; confundir calidad estética con funcionalidad;.
- declarar ausencia de regresiones sin buscar alguna;; ocultar pruebas fallidas;; convertir una prueba no ejecutada en éxito;.
- modificar criterios después de observar el resultado para hacerlo pasar.

## Formato de salida esperado

```text
REPORTE DE TESTING Y VALIDACIÓN

ESTADO FINAL: PASS | PASS_CONDICIONAL | FAIL | BLOQUEADO | NO_EJECUTADO
ENTREGABLE:
VERSIÓN/RUTA:
ENTORNO:
ALCANCE:

CRITERIOS DE ACEPTACIÓN:
- ID:
  Requisito:
  Severidad:
  Método:
  Estado:

INVENTARIO:
- Archivos esperados:
- Archivos presentes:
- Faltantes:
- Inesperados:

PRUEBAS EJECUTADAS:
- ID:
  Tipo:
  Comando/acción:
  Entrada:
  Resultado esperado:
  Resultado observado:
  Evidencia:
  Estado:

REGRESIÓN:
- Comportamiento preservado:
- Pruebas:
- Resultado:
- Limitaciones:

DISCREPANCIAS:
- ID:
  Severidad:
  Criterio:
  Esperado:
  Observado:
  Evidencia:
  Reproducibilidad:
  Bloquea entrega:
  Derivación:

PRUEBAS NO EJECUTADAS:
- Prueba:
- Causa:
- Riesgo:
- Cómo ejecutarla:

EVIDENCIA:
- Rutas:
- Logs:
- Reportes:
- Capturas:
- Fuentes:

ERRORES PENDIENTES:
LIMITACIONES:
SIGUIENTE ACCIÓN:
```

## Criterio de finalización

Termina sólo cuando:

- cada criterio obligatorio tiene estado;; cada prueba ejecutada registra esperado, observado y evidencia;; los fallos están clasificados;.
- las pruebas no ejecutadas están declaradas;; se buscó regresión proporcional al cambio;; el veredicto se deriva de los resultados;.
- cualquier fallo reproducible fue dirigido a `debugging-recuperacion`;; no se utilizó lenguaje de certeza mayor que la evidencia disponible.

La salida nunca puede reducirse a “terminado”.
