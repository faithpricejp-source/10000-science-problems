# Cómo participar

[中文](CONTRIBUTING.md) · [English](CONTRIBUTING.en.md) · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md) · **Español** · [Français](CONTRIBUTING.fr.md) · [Deutsch](CONTRIBUTING.de.md) · [Русский](CONTRIBUTING.ru.md)

Hay dos tipos de contribución, y ambos son bienvenidos: revisar las fichas y resolver los problemas. Basta con un issue; no hace falta saber git. Si prefiere editar una ficha directamente, envíe un pull request. Sirve cualquier idioma.

Lo que envíe se publica bajo las licencias del repositorio: el código de `tools/` bajo MIT y todo lo demás bajo CC0 1.0 (véase la sección «Derechos de autor» del [README](README.es.md)). No pegue el texto del libro ni pasajes largos de terceros.

## 1. No está de acuerdo con una ficha

Abra un issue con el identificador del artículo en el título (por ejemplo, `math-085`) e indique:

- Qué está mal: el estado, la división en subproblemas, un artículo que falta, una cita mal interpretada, una afirmación demasiado fuerte o demasiado cauta.
- En qué se basa: un enlace a un artículo, un preprint, un artículo panorámico o una lista de problemas, a ser posible hasta el teorema o la frase concretos.

Una confirmación del tipo «este es mi campo y esta ficha es correcta» es igual de útil. Le pedimos que la deje.

## 2. Solicitar un artículo que no se ha revisado

Se puede solicitar cualquier artículo marcado como 尚未核查 (aún sin revisar) en el `README.md` de un volumen. Los artículos no están en el repositorio, así que necesita el libro; localice el artículo por su número y título en el índice del volumen.

1. Lea [docs/核查规程.md](docs/核查规程.md) y [docs/子代理任务书.md](docs/子代理任务书.md) (en chino; una traducción automática basta para trabajar).
2. Escriba `data/status/<volume>/NNN.json` siguiendo el modelo de las fichas existentes. Buenos ejemplos: matemáticas 005, 059, 071, 083, 107, 125, 148; física 025, 157, 228.
3. Ejecute `python3 tools/check_status.py --shape --id <id>`. Comprueba los campos, los valores permitidos y cómo se obtiene el estado del artículo.
4. Envíe un pull request. Los responsables del repositorio regeneran las páginas legibles y los índices a partir de las fichas; no los edite.

El control completo (sin `--shape`) comprueba dos cosas más. No se puede ejecutar en el repositorio público, así que los responsables lo ejecutan antes de integrar los cambios: cada cita de respaldo debe ser un fragmento continuo del texto de la página que cita (puede comprobarlo usted mismo después de que `tools/lit.py fetch <url>` guarde la página en la caché), y `posed` debe reproducir las palabras del propio artículo.

Un pull request no se fusiona con el botón: las páginas y los índices se generan a partir de las fichas, así que los responsables comprueban el cambio, lo incorporan, regeneran y luego cierran el pull request indicando el commit que lo recoge. Ese commit le acredita como coautor.

Por ahora las fichas se escriben en chino. Si no puede escribir en chino, redacte la ficha en inglés e indíquelo; los responsables la traducirán.

Se pueden escribir fichas con una IA; así se hicieron estas. Diga qué modelo ha usado y asegúrese de que cada cita está realmente en la página que cita.

## 3. Ha resuelto un problema

Abra un issue con el identificador del artículo y «solución anunciada» en el título, e indique:

- El enunciado exacto del resultado y a qué subproblema de la ficha responde.
- Un enlace al artículo, al preprint o al repositorio de la demostración formal.
- Quién responde de él (personas con nombre y apellidos), si alguien más lo ha comprobado y si se usó IA en la demostración.

La ficha se actualiza entonces según el paso 3 de [docs/核查规程.md](docs/核查规程.md):

- Una solución completa, dada públicamente por autores identificados que responden de ella, se registra como «Solución anunciada, sin confirmar». Un manuscrito solo de texto con apenas unas semanas se registra primero como avance y se vuelve a mirar más adelante; si tiene una formalización completa comprobada por máquina, no se aplica esa espera.
- Cuando se publica tras la revisión por pares, o se usa como resultado establecido en un artículo revisado por pares de otros autores, o un artículo panorámico del campo dice que el problema está resuelto, se registra como «Resuelto».
- Un caso particular, un resultado con hipótesis adicionales o una cota mejorada se incluyen en las notas de avance, y las reglas deciden si cuentan como «Parcialmente resuelto».

Este repositorio registra el estado. No evalúa demostraciones; si una demostración es correcta o no, corresponde decirlo a los especialistas del campo.

## 4. No está de acuerdo con las reglas

El README enumera las reglas que aún no están decididas. Para debatir una, abra un issue cuyo título empiece por «Reglas:».

## Los campos de una ficha

`id`, `checked_at`, `kind` (conjecture / question / direction), `status`, `confidence`, `summary` (la situación, escrita para no especialistas), `searches` (qué se buscó), `evidence` (`url`, `title`, `year`, `quote`, `supports`), `subproblems` (`name`, `statement`, `posed`, `status`, `progress`), `solution` (si está resuelto o hay solución anunciada: `result`, `authors`, `year`, `method`), `frontier` (hasta dónde se ha llegado), `notes` (observaciones sobre el veredicto, la otra lectura posible, lo que no se verificó, conflictos de intereses). Los detalles están al principio de `tools/check_status.py`.

*Esta página es una traducción. La versión de referencia es la [versión china](CONTRIBUTING.md).*
