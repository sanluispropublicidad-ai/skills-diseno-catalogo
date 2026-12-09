---
name: revision-calidad
description: "Revisa un entregable terminado y detecta errores, omisiones, contradicciones, deuda técnica y afirmaciones sin respaldo. Trigger: \"haz un code review\", \"control de calidad\". NO para probar que funciona (usa /testing-validacion)."
when_to_use: >
  Cuando el entregable ya existe y toca el filtro final antes de mandarlo: "haz un code review", "esto ya quedó, revísalo a fondo", "audita lo que te entregué", "pásame control de calidad", "esto está bien construido o no", "revísame el documento antes de mandarlo". Evalúa calidad, completitud, coherencia, mantenibilidad y respaldo de las afirmaciones, con hallazgos accionables y priorizados. NO se usa para demostrar que abre, ejecuta o no rompe funcionalidad (usa /testing-validacion) ni para diagnosticar fallas reproducibles (usa /testing-validacion).
license: MIT
compatibility: "Agent Skills. Revisión transversal de entregables; no sustituye pruebas funcionales, análisis de seguridad especializado ni asesoría legal."
metadata:
  workflow: "final-quality-review"
  version: "1.0.0"
  scope: "cross-project"
---

# Revisión de calidad

## Objetivo

Evaluar si un entregable terminado está bien construido, completo, coherente, mantenible, correctamente presentado y respaldado por evidencia suficiente.

Esta skill no pregunta únicamente “¿funciona?”. Pregunta:

- ¿Resuelve realmente el objetivo?; ¿Está completo?; ¿Es internamente coherente?.
- ¿Tiene errores ocultos o ambigüedades?; ¿Introduce deuda técnica evitable?; ¿Respeta convenciones, formato y alcance?.
- ¿Las afirmaciones están respaldadas?; ¿Puede mantenerse, entenderse y entregarse?; ¿Qué defectos bloquean la entrega y cuáles son mejoras?.

## Frontera con otras skills

- `testing-validacion` prueba comportamiento, integridad y regresión.
- `debugging-recuperacion` diagnostica y corrige fallas observadas.
- `revision-calidad` juzga calidad, completitud, coherencia y mantenibilidad.

Ejemplos:

- “El script corre”: testing.
- “El script falla en Windows”: debugging.
- “El script corre, pero duplica lógica, oculta errores y carece de documentación”: revisión de calidad.

Esta skill no debe apropiarse de las funciones anteriores.

## Protocolo de activación

### Activa esta skill cuando

- existe un entregable suficientemente completo para ser revisado;; las pruebas funcionales ya pasaron o están documentadas;; el usuario pide revisar, auditar, criticar, evaluar calidad o hacer code review;.
- se requiere un último filtro antes de entrega;; debe buscarse deuda técnica, omisiones o contradicciones;; se necesita verificar alineación con requisitos y convenciones;.
- se revisa una investigación, contrato, documento, diseño, configuración o paquete;; hay que priorizar correcciones antes de publicar, desplegar o enviar.

### No actives esta skill cuando

- todavía no se conocen los requisitos;; sólo existe una idea o borrador inicial no destinado a revisión final;; debe demostrarse que el entregable abre o ejecuta: usa `testing-validacion`;.
- existe un error reproducible que requiere diagnóstico: usa `debugging-recuperacion`;; el usuario pide crear el entregable desde cero;; se requiere una auditoría legal o de seguridad especializada fuera del alcance general;.
- el objetivo es únicamente cambiar tono o estilo sin evaluar calidad integral.

### Condición previa recomendada

Busca un reporte de `testing-validacion`.

Si no existe:

- realiza sólo inspección estática;
- marca la calidad funcional como `SIN_VERIFICAR`;
- no declares el entregable listo;
- recomienda validación antes de entrega.

## Principios de revisión

### Revisar contra el objetivo, no contra preferencias personales

Distingue:

- incumplimiento del requisito;; defecto técnico;; riesgo;.
- inconsistencia;; recomendación;; preferencia subjetiva.

No presentes una preferencia como error.

### Hallazgos accionables

Cada hallazgo debe indicar:

- ubicación;; evidencia;; impacto;.
- severidad;; corrección recomendada;; criterio para verificar la corrección.

Evita comentarios vagos como “mejorar código”, “hacerlo más profesional” o “falta optimizar”.

### Priorizar señal sobre volumen

Una revisión útil no es la que produce más observaciones.

Agrupa duplicados, identifica causas comunes y destaca primero lo que:

- bloquea el objetivo;; puede causar daño;; genera contradicción;.
- dificulta mantenimiento;; produce resultados engañosos;; incumple el formato de entrega.

### No reescribir silenciosamente

Por defecto, revisa y reporta.

Sólo modifica el entregable cuando el usuario lo pida o el flujo autorizado incluya corrección. Si corriges:

1. conserva respaldo o diff;
2. limita cambios al hallazgo;
3. vuelve a validar;
4. registra qué cambió.

## Entradas mínimas

Obtén:

- petición u objetivo original;; criterios de aceptación;; audiencia;.
- formato y destino;; entregable final;; archivos relacionados;.
- convenciones del proyecto;; restricciones;; reporte de testing;.
- fuentes o referencias;; cambios realizados;; alcance excluido;.
- definición de “listo”.

Si no existe información suficiente para juzgar una dimensión, marca `SIN_VERIFICAR`.

## Dimensiones de calidad

Evalúa sólo las que apliquen.

### 1. Alineación con el objetivo

- resuelve la petición real;; no cambia el alcance;; incluye entregables solicitados;.
- respeta restricciones;; evita funciones o contenido no pedidos;; prioriza al usuario y contexto correctos.

### 2. Completitud

- no faltan secciones, archivos, rutas o pasos;; no quedan placeholders;; dependencias y precondiciones están declaradas;.
- casos importantes están cubiertos;; excepciones y limitaciones aparecen;; el entregable puede usarse sin reconstruir intención perdida.

### 3. Corrección interna

- afirmaciones no se contradicen;; nombres, variables, rutas y versiones coinciden;; ejemplos corresponden a las reglas;.
- cálculos y relaciones son coherentes;; conclusiones se derivan del contenido;; no existen instrucciones incompatibles.

### 4. Claridad y precisión

- lenguaje específico;; términos definidos;; instrucciones ejecutables;.
- ausencia de ambigüedad material;; estructura fácil de seguir;; jerarquía visual o documental adecuada;.
- distinción entre obligación, recomendación y ejemplo.

### 5. Mantenibilidad

- responsabilidades claras;; acoplamiento razonable;; duplicación limitada;.
- convenciones consistentes;; nombres expresivos;; configuración separada de lógica;.
- documentación cerca de decisiones no obvias;; cambios futuros localizables;; complejidad proporcional.

### 6. Robustez

- errores previsibles contemplados;; entradas inválidas no causan daño;; estados parciales se manejan;.
- existen defaults razonables;; rollback o recuperación cuando aplica;; fallos son visibles;.
- no depende de estado oculto innecesario.

### 7. Seguridad y privacidad básicas

- no contiene secretos;; no amplía permisos sin razón;; no ejecuta entradas no confiables sin control;.
- no registra datos sensibles;; evita comandos destructivos;; valida rutas y entradas;.
- minimiza exposición.

Esta revisión es básica. Si hay riesgo material, deriva a una auditoría de seguridad especializada.

### 8. Evidencia y trazabilidad

- hechos importantes tienen fuentes;; fuentes sostienen realmente las afirmaciones;; fechas y versiones son correctas;.
- inferencias están marcadas;; decisiones técnicas tienen razón;; cambios tienen diff o registro;.
- limitaciones están declaradas.

### 9. Formato y presentación

- estructura solicitada;; nombres correctos;; codificación;.
- consistencia de títulos;; tablas y listas útiles;; enlaces válidos;.
- dimensiones y formatos;; ausencia de artefactos temporales;; versión final claramente identificada.

### 10. Eficiencia

- evita trabajo redundante;; no carga contexto innecesario;; no repite instrucciones;.
- no usa procesos costosos sin valor;; la solución es proporcional;; no sacrifica claridad por microoptimización.

### 11. Compatibilidad

- respeta plataformas objetivo;; versiones declaradas;; rutas portables o justificadas;.
- interfaces estables;; migraciones documentadas;; dependencias disponibles;.
- formatos consumibles por el destino.

### 12. Calidad del dominio

Aplica criterios específicos según el entregable:

- código: arquitectura, errores, interfaces, pruebas, deuda;; documentación: precisión, navegabilidad, ejemplos, audiencia;; investigación: fuentes, contradicción, actualidad, límites;.
- diseño: jerarquía, legibilidad, consistencia, objetivo comunicativo;; datos: esquema, procedencia, integridad, semántica;; contrato: consistencia, partes, fechas, obligaciones, huecos; sin sustituir revisión jurídica;.
- skill: trigger, frontera, progresive disclosure, no duplicación y criterio de finalización.

## Severidad de hallazgos

Usa:

- `BLOQUEANTE`: impide entregar o contradice el objetivo esencial; `ALTA`: riesgo serio de error, mantenimiento, seguridad o interpretación; `MEDIA`: defecto relevante que reduce calidad pero tiene alternativa.
- `BAJA`: mejora localizada, no bloqueante; `INFORMATIVA`: contexto, oportunidad futura o preferencia explícitamente marcada.

No infles severidad.

La severidad se determina por impacto y probabilidad, no por gusto.

## Proceso obligatorio

### Fase 0 — Confirmar objeto y versión

1. identifica archivos y versión exacta;
2. registra ruta y estado;
3. separa fuente de exportación;
4. verifica que sea el entregable final o el candidato correcto;
5. identifica archivos fuera de alcance;
6. evita revisar una copia obsoleta.

### Fase 1 — Reconstruir el contrato de trabajo

Extrae:

- objetivo;; audiencia;; entradas;.
- salidas;; restricciones;; formato;.
- criterios;; exclusiones;; riesgos;.
- definición de listo.

Distingue requisitos explícitos e inferidos.

No penalices por requisitos inventados.

### Fase 2 — Revisar evidencia funcional existente

Lee el reporte de testing si existe.

Clasifica:

- pruebas pasadas;; pruebas fallidas;; pruebas no ejecutadas;.
- regresiones;; limitaciones.

Si hay fallo funcional crítico, detén el veredicto de calidad final y deriva a `debugging-recuperacion`.

La revisión puede continuar para encontrar defectos adicionales, pero el estado no puede ser `APROBADO`.

### Fase 3 — Hacer revisión panorámica

Antes de comentar detalles:

- entiende la estructura;; identifica componentes;; localiza decisiones principales;.
- observa patrones repetidos;; detecta zonas de mayor riesgo;; encuentra fronteras del sistema;.
- compara con el objetivo.

No empieces corrigiendo estilo línea por línea sin comprender el conjunto.

### Fase 4 — Construir mapa de trazabilidad

Relaciona:

```text
Requisito → implementación/contenido → evidencia → estado
```

Para cada requisito:

- ubicación;; cobertura;; evidencia;.
- hueco;; estado.

Esto permite detectar omisiones aunque el entregable “se vea completo”.

### Fase 5 — Inspeccionar estructura y arquitectura

Comprueba:

- separación de responsabilidades;; jerarquía;; dependencias;.
- duplicación;; acoplamiento;; nombres;.
- puntos únicos de fallo;; archivos demasiado grandes o fragmentados;; contenido cargado sin necesidad;.
- coherencia entre módulos.

No propongas una arquitectura más compleja sólo porque es posible.

### Fase 6 — Inspeccionar detalle

Revisa elementos concretos:

- errores;; omisiones;; contradicciones;.
- lógica;; rutas;; nombres;.
- versiones;; tipos;; ejemplos;.
- mensajes;; formato;; referencias;.
- comentarios;; manejo de errores;; residuos temporales;.
- contenido obsoleto.

Cada observación debe citar ubicación exacta cuando sea posible.

### Fase 7 — Buscar contradicciones

Compara:

- título frente a contenido;; frontmatter frente a cuerpo;; requisitos frente a implementación;.
- ejemplos frente a reglas;; README frente a código;; nombres de carpeta frente a referencias;.
- versión declarada frente a dependencia;; conclusión frente a fuentes;; una sección frente a otra;.
- salida final frente a formato pedido.

Una contradicción relevante tiene prioridad sobre mejoras cosméticas.

### Fase 8 — Buscar omisiones

Pregunta:

- ¿qué necesita el usuario para usar esto?; ¿qué paso se da por supuesto?; ¿qué archivo o dato no se entrega?.
- ¿qué caso falla sin explicación?; ¿qué decisión no tiene criterio?; ¿qué riesgo no está documentado?.
- ¿qué ocurre al cancelar, repetir o fallar?; ¿qué depende de un entorno no declarado?; ¿qué quedó fuera sin decirlo?.

No confundas brevedad con omisión; exige sólo lo necesario para el objetivo.

### Fase 9 — Evaluar deuda técnica

Identifica deuda concreta:

- duplicación;; dependencia obsoleta;; código muerto;.
- configuración rígida;; acoplamiento;; nombres engañosos;.
- funciones demasiado amplias;; falta de pruebas;; excepciones silenciadas;.
- comentarios desactualizados;; formato inconsistente;; pasos manuales frágiles;.
- conocimiento no documentado.

Para cada deuda señala costo futuro y prioridad.

No marques toda solución simple como deuda.

### Fase 10 — Evaluar afirmaciones y fuentes

Para documentos e investigación:

1. extrae afirmaciones de alto impacto;
2. identifica su respaldo;
3. comprueba autoridad, fecha y pertinencia;
4. busca contradicción;
5. marca inferencia;
6. detecta citas que no sostienen el texto;
7. identifica datos cambiantes sin fecha;
8. evita dependencia de una sola fuente cuando el riesgo lo amerite.

Clasifica:

- `RESPALDADA`;; `PARCIALMENTE_RESPALDADA`;; `INFERENCIA`;.
- `SIN_RESPALDO`;; `CONTRADICHA`.

### Fase 11 — Revisar formato de entrega

Comprueba:

- nombre exacto;; ubicación;; extensión;.
- estructura;; frontmatter;; codificación;.
- enlaces;; recursos;; dimensiones;.
- metadatos;; ausencia de placeholders;; archivos auxiliares;.
- instrucciones de uso;; limpieza.

Un contenido excelente en el formato equivocado no está listo.

### Fase 12 — Consolidar hallazgos

Agrupa hallazgos por causa.

Elimina:

- duplicados;; preferencias no justificadas;; observaciones sin impacto;.
- críticas sin ubicación;; recomendaciones imposibles de verificar.

Ordena:

1. bloqueantes;
2. altas;
3. medias;
4. bajas;
5. informativas.

### Fase 13 — Proponer correcciones

Cada corrección debe contener:

- hallazgo;; ubicación;; cambio mínimo recomendado;.
- razón;; riesgo;; cómo verificar;.
- si requiere testing posterior.

No reescribas todo cuando basta una corrección localizada.

Cuando varios hallazgos comparten causa, propone una solución sistémica y lista sus efectos.

### Fase 14 — Emitir veredicto

Estados:

- `APROBADO`: sin hallazgos bloqueantes o altos, testing crítico pasado; `APROBADO_CON_CAMBIOS_MENORES`: sólo hallazgos medios/bajos no bloqueantes; `REQUIERE_CORRECCIONES`: existe al menos un hallazgo alto o varias omisiones materiales.
- `RECHAZADO`: contradice el objetivo, contiene fallas críticas o no es entregable; `SIN_VERIFICAR`: falta acceso, testing o contexto esencial.

No uses `APROBADO` cuando la funcionalidad crítica esté sin probar.

### Fase 15 — Revisión posterior a correcciones

Si se autorizó corregir:

1. aplica cambios mínimos;
2. genera diff;
3. relee desde disco;
4. verifica que cada hallazgo esté resuelto;
5. ejecuta pruebas afectadas;
6. comprueba que no aparezcan nuevas contradicciones;
7. actualiza el veredicto.

No cierres hallazgos por intención; ciérralos por evidencia.

## Reglas y restricciones

### Debe hacer

- revisar contra requisitos;; distinguir hecho, inferencia y preferencia;; localizar hallazgos;.
- explicar impacto;; priorizar;; proponer corrección verificable;.
- considerar deuda y mantenimiento;; revisar contradicciones y omisiones;; declarar dimensiones no verificadas;.
- respetar alcance;; derivar fallas funcionales a testing o debugging.

### No debe hacer

- declarar que algo funciona sin pruebas;; convertir revisión en reescritura total;; modificar archivos sin autorización;.
- llenar el reporte con nitpicks;; presentar preferencias como defectos;; inventar estándares no aplicables;.
- penalizar decisiones deliberadas sin entender contexto;; afirmar una vulnerabilidad sin evidencia;; sustituir revisión legal o de seguridad especializada;.
- aprobar con hallazgos bloqueantes;; ocultar incertidumbre;; exigir perfección infinita;.
- confundir longitud con calidad.

## Formato de salida esperado

```text
REPORTE DE REVISIÓN DE CALIDAD

VEREDICTO: APROBADO | APROBADO_CON_CAMBIOS_MENORES | REQUIERE_CORRECCIONES | RECHAZADO | SIN_VERIFICAR
ENTREGABLE:
VERSIÓN/RUTA:
OBJETIVO:
ALCANCE REVISADO:
FUERA DE ALCANCE:
ESTADO DE TESTING:

RESUMEN EJECUTIVO:
- Fortalezas:
- Riesgos principales:
- Bloqueadores:

TRAZABILIDAD:
- Requisito:
  Ubicación:
  Evidencia:
  Estado:
  Hueco:

HALLAZGOS:
- ID:
  Severidad:
  Categoría:
  Ubicación:
  Evidencia:
  Problema:
  Impacto:
  Corrección recomendada:
  Cómo verificar:
  Requiere nueva prueba:

CONTRADICCIONES:
OMISIONES:
DEUDA TÉCNICA:
AFIRMACIONES SIN RESPALDO:
INCONSISTENCIAS DE FORMATO:
RIESGOS:

DIMENSIONES EVALUADAS:
- Alineación:
- Completitud:
- Corrección interna:
- Claridad:
- Mantenibilidad:
- Robustez:
- Seguridad básica:
- Evidencia:
- Formato:
- Compatibilidad:

DIMENSIONES SIN VERIFICAR:
CORRECCIONES PRIORITARIAS:
1.
2.
3.

LIMITACIONES:
SIGUIENTE ACCIÓN:
```

## Criterio de finalización

Termina sólo cuando:

- el objeto revisado está identificado;; el contrato de trabajo fue reconstruido;; la cobertura de requisitos está trazada;.
- hallazgos tienen evidencia, ubicación e impacto;; contradicciones y omisiones fueron buscadas;; severidades están justificadas;.
- preferencias están separadas de defectos;; el estado funcional está citado o marcado como no verificado;; las correcciones son accionables;.
- el veredicto corresponde a los hallazgos;; cualquier cambio aplicado fue revalidado.

La revisión termina cuando el usuario puede decidir con precisión qué entregar, qué corregir y qué riesgo aceptar.
