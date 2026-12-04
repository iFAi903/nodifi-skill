<sub>🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <b>Español</b></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi

### Entiende cualquier tema — y demuéstratelo a ti mismo

> No es «explicaciones más bonitas». Convierte *«creo que lo entendí»* en *«pasé la puerta»*.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

Una habilidad de agente que parte cualquier tema difícil en cinco artefactos **verificables** — y trae un comando que revisa si te está contando cuentos.

```bash
# coloca SKILL.md + references/ + tools/ + templates/ en tu directorio de skills
python3 tools/adapt.py --name "tu tema" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## Primero, el resultado

No son videos promocionales. El mismo motor de animación, dos temas distintos, 121 segundos cada uno. **Haz clic en una imagen para ver el video completo; en un enlace para el desglose paso a paso.**

| [Caso 1 · Dos hipótesis científicas](examples/case-1-science-hypotheses/walkthrough.md) | [Caso 2 · La hipótesis de Riemann](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![Animación del caso 1](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![Animación del caso 2](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| Contraejemplo del subespacio invariante ＋ migración a criptografía post-cuántica | La hipótesis de Riemann ＋ una prueba de 17 millones de líneas sin un solo comentario |
| **Dónde se puso difícil**: por qué estos dos temas van juntos | **Dónde se puso difícil**: el propio autor dice que no sabe explicarlo |
| [Video completo 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [Desglose](examples/case-1-science-hypotheses/walkthrough.md) | [Video completo 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [Desglose](examples/case-2-riemann/walkthrough.md) |

> **Por qué los casos van primero**: por buena que sea la método, hay que ver el resultado antes de creer en ella.

---

## Cuándo lo necesitas

- Terminas un artículo de 5.000 palabras, cierras la pestaña y no sabes decir de qué iba.
- Asientes en una reunión y al volver a tu escritorio no sabes qué preguntar.
- Quieres aprender un campo nuevo, pero la carpeta de marcadores ya tiene 40 «lecturas imprescindibles».
- Tienes que explicarle a alguien algo que tú mismo no dominas del todo.

Cuándo no hace falta: buscar una definición, instalar una librería, construir algo. Hazlo directamente — no ejecutes cinco etapas.

---

## Qué entrega

Una carpeta, cinco artefactos:

| Etapa | Artefacto | Puerta de salida |
|---|---|---|
| ① | Animación de 2 minutos en archivo único (subtítulos por acto, barra de progreso, geometría 2D sobria) | Poder explicar «qué es, por qué importa» sin apuntes |
| ② | Experimento interactivo de tres niveles (HTML único) | Cada nivel debe hacer **fallar una intuición equivocada** antes de dejarte pasar |
| ③ | Grafo causal SVG animado (10–15 nodos, fuentes al hacer clic) | Poder narrar cada hilo en orden y señalar la causalidad falsa |
| ④ | Ficha llana (ASD-STE100, metáforas prohibidas) | Poder comprimirla a una frase y responder «qué tiene que ver conmigo» |
| ⑤ | Cuestionario a libro cerrado (5 salas, lo fallado va primero) | Acierto ≥80 % |

Más `index.md`: la tesis, qué cambié del método, conclusiones de verificación, lo que aún falta.

---

## Inicio rápido

```bash
# 1. copia SKILL.md, references/, tools/, templates/ a tu directorio de skills

# 2. sondea el tema primero — eso decide la forma de esta ejecución
python3 tools/adapt.py --name "tu tema" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. al terminar, no confíes en ti — pasa la verificación
python3 tools/verify_artifacts.py ./learn/tu-tema
```

Cero dependencias de terceros; basta con `python3` (3.8+). Los artefactos son HTML offline de archivo único — doble clic, sin red.

---

## Por qué puedes confiar en él

Esto es lo que lo separa de cualquier otra habilidad de explicación: **tiene puertas, y las puertas se pueden comprobar por máquina.**

Ejecución real, dos temas, cinco artefactos cada uno:

```
✔ PASS ① actos         5
✔ PASS ② fallar primero rutas de fallo presentes
✔ PASS ③ causalidad falsa etiquetada
✔ PASS ④ sin metáforas  ninguna encontrada
✔ PASS ⑤ respuestas ≤3 frases
---
18 PASS / 0 WARN / 0 FAIL
puerta: pasada
```

Lo que se pilló a sí mismo (real):

```
✘ FAIL ④ sin metáforas  encontrado {'candado': 1}
puerta: no pasada — corrige los FAIL antes de entregar
```

El autor había fijado la regla «nada de metáforas en la etapa ④» — y luego tituló ese mismo archivo «ficha: los dos candados». Tres revisiones humanas no lo vieron. El script lo encontró a la primera. **Esa violación es hoy una entrada permanente de la tabla de trampas: «autoinfracción».**

El verificador también imprime tres cosas que **no** puede comprobar y que debe pasar una persona: la fuerza de las afirmaciones, si el «fallar primero» es real, y las metáforas ligeras. No finge ser completo.

---

## No es una tubería fija

Antes de cada ejecución, una sonda de seis dimensiones (claridad / demostrabilidad / acceso a fuentes primarias / ¿puede el autor explicarlo? / densidad de desinformación / extensión temporal) decide la forma. La misma habilidad, dos temas, dos formas:

|  | Tema A | Tema B |
|---|---|---|
| Sonda | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Etapa ④ | añade «correcciones» | añade «**límites**» + «correcciones» |
| Etapa ⑤ | 4 salas, 16 preguntas | **5 salas, 20 preguntas** (+ una sala «límites») |

`e0` significa *el propio autor dice que no sabe explicarlo*. En un tema así, no trazar una frontera explícita en ④ ni poner una pregunta dedicada en ⑤ equivaldría a reclamar comprensión en nombre del autor. **Ese es el juicio más valioso de esta habilidad, y lo manejan parámetros, no plantillas.**

---

## Está hecho para que lo cambies

Los valores por defecto no importan. Las cinco etapas protegen las puertas; todo lo demás es ajustable, y ajustarlo se anima:

- **Cambia la sonda**: `DIM` en `tools/adapt.py` es un diccionario de seis líneas. Añade una dimensión, cambia un umbral.
- **Cambia la puerta**: ¿80 % te parece flojo? Cámbialo — **y cambia también `tools/verify_artifacts.py`**. Una regla que solo vive en la prosa es un eslogan.
- **Añade convenciones**: crea `references/local.md` con tus rutas, tu sistema de notas, tus preferencias de entrega. La habilidad lo lee, el verificador lo ignora, el empaquetador lo excluye.
- **Cambia los motores**: los cuatro motores HTML de `templates/` son un punto de partida, no un techo. Trae tu sistema visual, Remotion o markdown plano — mientras los artefactos sigan pasando las 18 comprobaciones.
- **Ejecuta una sola etapa**: «usa la etapa 3 de nodifi en esta cronología» es válido. Saltarse la tubería se permite; saltarse la puerta no.

Registra cada ejecución en `runs/ledger.md`. **Una habilidad que nadie puede cambiar se esquiva tras dos usos; una que se puede cambiar y deja registro de lo cambiado crece con quien la usa.**

---

## En qué se diferencia

| | La mayoría de habilidades de explicación | nodifi |
|---|---|---|
| Entrega | una página HTML bonita / un video | cinco artefactos, cada uno con estándar de salida |
| Verificación | ninguna | 18 comprobaciones estructurales + 3 puntos humanos obligatorios |
| La dificultad se adapta | al tono del público | a las **propiedades del tema** |
| Fracaso | silencioso (todo parece correcto) | ruidoso (FAIL, código de salida distinto de cero) |
| Retención | normalmente ausente | cuestionario a libro cerrado, lo fallado primero |

---

## Seguridad

- Sin red, sin APIs externas, sin subidas. Los artefactos son HTML local.
- El verificador es de solo lectura. Nunca escribe ni borra.
- `tools/pack_public.sh` busca rutas privadas al empaquetar y sale con error si encuentra alguna — confía en la puerta, no en el autor.
- Nunca envía nada en tu nombre. Publicar, hacer push o desplegar siempre requiere tu permiso explícito.

---

## Estructura de archivos

```
SKILL.md                 flujo principal: tesis → sonda → cinco etapas → controles → entrega → retrospectiva
references/
  adaptive.md            rúbrica de la sonda, diales por etapa, preguntas de autocorrección, líneas rojas
  prompts.md             los cinco prompts (con las restricciones que no se borran)
  build-notes.md         implementación de los motores y notas de depuración
  local.md               (opcional, privado, nunca se publica) tus rutas y convenciones
tools/
  adapt.py               sonda del tema → forma de esta ejecución
  verify_artifacts.py    18 comprobaciones + 3 puntos humanos obligatorios
  pack_public.sh         construye el paquete de release (excluye lo privado, renombra, grep)
  check_i18n.py          comprueba que los 7 README sigan sincronizados
templates/
  01-animation.html      motor de la etapa ① (línea de tiempo en canvas)
  02-interactive.html    motor de la etapa ② (máquina de estados + doble canvas)
  03-graph.html          motor de la etapa ③ (grafo SVG + cajón)
  04-quiz.html           motor de la etapa ⑤ (salas + recorrido a libro cerrado)
examples/                dos ejecuciones reales: desglose + razonamiento + salida ④ + medios
runs/ledger.md           bitácora de ejecuciones (local, nunca se publica)
test-prompts.json        casos de regresión
```

---

## Dos ejecuciones, una habilidad

| | Caso 1 | Caso 2 |
|---|---|---|
| Tema | Dos hipótesis científicas | La hipótesis de Riemann y la prueba por máquina |
| Dificultad | Por qué estos dos temas van juntos | El propio autor no sabe explicarlo |
| Sonda | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Forma | dos carriles (teoría / ingeniería) | dos carriles (derivación / verificación) + sección límites + sala límites |
| Control | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

Cada caso tiene un `walkthrough.md`: un desglose etapa por etapa con imágenes, el grafo causal y el estándar de salida de cada etapa.

Lee la sección «qué cambié del método» de cada `index.md` — **ahí vive el criterio.**

---

## Una sola regla

Si una puerta no se pasa, no se avanza a la siguiente etapa, y no se finge que se pasó. Si un hecho no se puede verificar, se marca; no se inventa.

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## Traducciones

| Idioma | Archivo |
|---|---|
| English | [`README.md`](README.md) *(fuente de verdad)* |
| 中文 | [`README.zh-CN.md`](README.zh-CN.md) |
| 日本語 | [`README.ja.md`](README.ja.md) |
| 한국어 | [`README.ko.md`](README.ko.md) |
| Français | [`README.fr.md`](README.fr.md) |
| Deutsch | [`README.de.md`](README.de.md) |
| Español | `README.es.md` |

Las traducciones se mantienen a mano y las revisa `tools/check_i18n.py` (misma etiqueta de sincronización, mismo número de secciones, los 7 enlaces presentes). Si una traducción se queda atrás, el verificador lo dice — no falla en silencio.

**`SKILL.md` está en chino.** Los agentes lo leen sin problema; un duplicado en inglés doblaría el mantenimiento sin ganar un lector. Si quieres un SKILL.md en inglés, abre un issue — es una omisión deliberada, no un descuido.
