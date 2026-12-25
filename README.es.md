# En qué punto están hoy los «10000 problemas científicos»

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md)

*10000 problemas científicos* (《10000 个科学难题》, *10000 Selected Problems in Sciences*, Science Press, Pekín, publicada por volúmenes desde 2009) es una colección en la que investigadores de cada campo expusieron los problemas que estaban abiertos en ese momento. El 10000 es el nombre de la colección, no una cifra real: los 11 volúmenes tratados aquí suman 3177 artículos (el volumen de biología aún no está incluido). Más de una década después, ¿cuáles se han resuelto, cuáles tienen una respuesta aún sin confirmar y cuáles siguen abiertos?

Este repositorio responde a esa pregunta artículo por artículo. A cada artículo le corresponde una ficha: su estado actual, quién lo resolvió, cuándo y cómo, o hasta dónde se ha llegado. Cada afirmación lleva un enlace a la fuente y una cita literal que se puede comprobar.

**Está sin terminar. Lo publicamos para que podamos terminarlo entre todos.** Hay 492 artículos con ficha (toda la física y los primeros 188 de matemáticas). De los demás volúmenes solo hay una lista de títulos.

## Dos cosas que pedimos

1. **Revisar las fichas.** Las escribió una IA y ningún especialista las ha repasado línea por línea, así que algunas están mal. Lea las de los temas que conozca. Un veredicto equivocado, un artículo clave que falta, una afirmación que va demasiado lejos: todo ello merece un aviso. Los artículos aún sin revisar se pueden solicitar.
2. **Resolver lo que está sin resolver.** Si usted (o su IA) resuelve un problema marcado como sin resolver, publique el artículo, el preprint o la demostración formal en un issue y la ficha se actualizará con las mismas reglas. Las 86 entradas marcadas como «Solución anunciada, sin confirmar» son las que más necesitan que alguien del campo las confirme o encuentre el fallo: véase [有解决声称索引.md](有解决声称索引.md).

Cómo enviar contribuciones: [CONTRIBUTING.es.md](CONTRIBUTING.es.md).

## Resultados hasta ahora

| Volumen | Revisados | Resuelto | Solución anunciada, sin confirmar | Parcialmente resuelto | Sin resolver | Línea abierta | Indeterminado |
|---|---|---|---|---|---|---|---|
| [数学](数学/README.md) Mathematics | 188 | 7 | 28 | 41 | 98 | 13 | 1 |
| [物理学](物理学/README.md) Physics | 304 | 11 | 3 | 44 | 184 | 62 | 0 |

Solo índice de títulos, sin empezar: [化学](化学/README.md) Chemistry, [天文学](天文学/README.md) Astronomy, [地球科学](地球科学/README.md) Earth science, [海洋科学](海洋科学/README.md) Marine science, [交通运输科学](交通运输科学/README.md) Transportation science, [制造科学](制造科学/README.md) Manufacturing science, [信息科学](信息科学/README.md) Information science, [医学](医学/README.md) Medicine, [农业科学](农业科学/README.md) Agricultural science.

- [已解决索引.md](已解决索引.md): las 89 entradas en las que está resuelto un artículo o uno de sus subproblemas, con el método.
- [有解决声称索引.md](有解决声称索引.md): las 86 entradas en las que se ha propuesto una solución completa que los especialistas aún no han confirmado.

## Los estados

| Estado | En las fichas | Significado |
|---|---|---|
| Resuelto | `solved` 已解决 | El problema, tal como lo plantea el artículo, se ha demostrado o refutado, o se ha alcanzado el objetivo indicado, y el resultado está publicado en un medio con revisión por pares o aceptado por la comunidad |
| Solución anunciada, sin confirmar | `claimed` 有解决声称，待确认 | Alguien ha dado públicamente una solución completa y responde de ella, pero solo hay un preprint o un manuscrito, solo hay una verificación formal, o está publicada y aun así los artículos panorámicos recientes siguen considerando abierto el problema |
| Parcialmente resuelto | `partially_solved` 部分解决 | Está resuelto un subproblema que el artículo nombra, o un caso particular o una forma más débil que la literatura considera importante; el problema original no está cerrado |
| Sin resolver | `unsolved` 未解决 | Sigue abierto (incluidas las mejoras de cotas que no cierran ningún problema planteado) |
| Línea abierta | `open_direction` 开放方向 | El artículo describe una línea de investigación sin un punto final decidible; solo se registran los avances |
| Indeterminado | `undetermined` 未能判定 | No se encontraron pruebas suficientes |

Un artículo suele contener varios problemas. La ficha los enumera como subproblemas, juzga cada uno y obtiene de ellos el estado del artículo mediante una regla fija. Las reglas completas están en [docs/核查规程.md](docs/核查规程.md) (en chino).

## Qué hay en el repositorio

- `<volume>/README.md`: todos los artículos del volumen con su estado.
- `<volume>/NNN-title.md`: una página legible por cada artículo revisado, generada a partir de su ficha. No la edite a mano.
- `data/status/<volume>/NNN.json`: la ficha de cada artículo, única fuente de referencia. Los campos se describen al principio de `tools/check_status.py`.
- `docs/核查规程.md`: cómo revisar y cómo juzgar. `docs/子代理任务书.md`: los pasos para escribir una ficha (redactado como instrucciones para subagentes de IA; también puede seguirlo una persona).
- `tools/check_status.py`: el control que debe pasar cada ficha. `tools/lit.py`: búsqueda bibliográfica y caché de páginas.
- `data/second_opinion.tsv`: el veredicto independiente de otros modelos sobre cada ficha y cómo se trataron los desacuerdos.

Las fichas, las reglas y las páginas generadas están en chino. Los issues y los pull requests son bienvenidos en cualquier idioma.

## Cómo se hicieron las fichas y hasta qué punto fiarse de ellas

- Las fichas las escribió Claude, de Anthropic: unos subagentes buscaron en la literatura y redactaron cada ficha, y una sesión principal las leyó enteras antes de aceptarlas. Los datos proceden sobre todo de las búsquedas de los subagentes; la sesión principal no volvió a la literatura primaria en cada caso.
- Todas las citas de respaldo se cotejaron mediante un script con la página descargada: son fragmentos continuos del texto de esa página, no están escritas de memoria. Que una cita sea auténtica no hace que la conclusión sea correcta.
- Parte de las fichas se enviaron también a Gemini, GPT, Kimi y GLM para obtener un veredicto independiente (sin mostrarles el nuestro), y cada desacuerdo se trató por separado; véase `data/second_opinion.tsv`. Muchas fichas no se han revisado de este modo, o no se han procesado todas las opiniones.
- En 2025–2026 aparecieron muchas demostraciones producidas por IA o con su ayuda. Se juzgan con rigor. Un manuscrito firmado solo por una institución, sin una persona identificada que responda de él y sin formalización completa, no se registra como «solución anunciada». Uno con una formalización completa que un tercero ha vuelto a comprobar se registra como «solución anunciada», no como «resuelto».
- Conflicto de intereses: quien revisa es Claude. Cuando una entrada involucra trabajos de Anthropic u OpenAI, el campo `notes` de la ficha lo dice.
- La fecha de revisión es en torno al 25 de diciembre de 2026. No se incluyen los avances posteriores.

## Reglas aún por decidir

Estas reglas se fueron fijando sobre la marcha, y los otros modelos discreparon de ellas más de una vez. Se agradece el debate.

- Si mantener «Solución anunciada, sin confirmar» como estado o integrarlo en «Sin resolver».
- Una cuestión que el artículo da por no aclarada, pero cuya respuesta en realidad existía antes del libro: por ahora se registra como sin resolver, ya que no es un avance posterior al libro.
- Un preprint solo de texto publicado en las últimas semanas: por ahora no se registra como «solución anunciada»; se volverá a mirar unas semanas después.
- Un resultado sin artículo revisado por pares, pero con varias demostraciones independientes y una formalización completa: ¿puede ser «resuelto»? (Ejemplo: una métrica de curvatura seccional positiva en S²×S², math-085.)
- Un caso particular que el artículo no nombra pero la literatura sí, ya demostrado: ¿está el artículo «parcialmente resuelto»? (math-068, 167, 169 y 175 se juzgan actualmente de forma incoherente.)
- Cuando la definición del propio artículo es más estrecha que su título, ¿cuál de los dos decide? (Ejemplo: physics-286, pentaquarks.)
- En los descubrimientos observacionales y experimentales, dónde acaba «solución anunciada» y dónde empieza «resuelto».

## Derechos de autor

El texto de los artículos pertenece a Science Press y a los autores. **No está en este repositorio.** Lo que hay aquí: los títulos de los artículos, las fichas que hemos escrito y frases sueltas citadas de los artículos para identificar cada problema (el campo `posed`). Para leer un artículo hay que acudir al libro.

**Licencia.** Las fichas, los índices, los documentos y las traducciones que hemos escrito se dedican al dominio público bajo [CC0 1.0](LICENSE): cualquiera puede usarlos, adaptarlos e incorporarlos sin pedir permiso. Si los usa, le agradecemos que cite la fuente (véase [CITATION.cff](CITATION.cff)); es una petición, no una condición. El código de `tools/` está bajo la [licencia MIT](tools/LICENSE).

**No cubierto.** Los títulos de los artículos del libro y su organización en volúmenes (figuran aquí solo para identificar los problemas; los derechos que existan siguen siendo de sus titulares); las frases citadas literalmente del libro, de artículos y de páginas web (pertenecen a sus autores o editores y se citan aquí solo para verificación y comentario); y el contenido al que apuntan los enlaces.

Este proyecto no tiene relación con Science Press ni con los comités editoriales de la colección, y no es un proyecto oficial. Si usted es titular de derechos sobre algo que aparece aquí y cree que no debería estar, abra un issue y lo atenderemos con prontitud.

*Esta página es una traducción. La versión de referencia es el [README en chino](README.md).*
