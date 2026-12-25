# Où en sont aujourd'hui les « 10000 problèmes scientifiques »

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Русский](README.ru.md)

*10000 problèmes scientifiques* (《10000 个科学难题》, *10000 Selected Problems in Sciences*, Science Press, Pékin, publiée volume par volume à partir de 2009) est une collection dans laquelle des chercheurs de chaque discipline ont exposé les problèmes alors ouverts. Le « 10000 » est le nom de la collection, pas un décompte : les 11 volumes traités ici réunissent 3177 articles (le volume de biologie n'est pas encore inclus). Plus de dix ans après, lesquels ont été résolus, lesquels ont une réponse qui n'est pas encore confirmée, et lesquels restent ouverts ?

Ce dépôt répond à cette question article par article. À chaque article correspond une fiche : son statut actuel, qui l'a résolu, quand et comment, ou jusqu'où l'on est allé. Chaque affirmation est accompagnée d'un lien vers la source et d'une citation littérale vérifiable.

**Le travail n'est pas terminé. Nous le publions pour que nous puissions le terminer ensemble.** 492 articles ont une fiche (toute la physique et les 188 premiers de mathématiques). Pour les autres volumes, il n'y a qu'une liste de titres.

## Deux choses que nous demandons

1. **Vérifier les fiches.** Elles ont été rédigées par une IA et aucun spécialiste ne les a relues ligne à ligne ; certaines sont donc fausses. Lisez celles des sujets que vous connaissez. Un verdict erroné, un article important oublié, une affirmation excessive : tout cela mérite d'être signalé. Les articles pas encore vérifiés peuvent être pris en charge.
2. **Résoudre ce qui ne l'est pas.** Si vous (ou votre IA) résolvez un problème marqué comme non résolu, publiez l'article, la prépublication ou la preuve formelle dans une issue, et la fiche sera mise à jour selon les mêmes règles. Les 86 entrées marquées « Solution annoncée, non confirmée » sont celles qui ont le plus besoin qu'un spécialiste les confirme ou trouve la faille : voir [有解决声称索引.md](有解决声称索引.md).

Comment contribuer : [CONTRIBUTING.fr.md](CONTRIBUTING.fr.md).

## Résultats à ce jour

| Volume | Vérifiés | Résolu | Solution annoncée, non confirmée | Partiellement résolu | Non résolu | Direction ouverte | Indéterminé |
|---|---|---|---|---|---|---|---|
| [数学](数学/README.md) Mathematics | 188 | 7 | 28 | 41 | 98 | 13 | 1 |
| [物理学](物理学/README.md) Physics | 304 | 11 | 3 | 44 | 184 | 62 | 0 |

Liste des titres seulement, pas encore commencé : [化学](化学/README.md) Chemistry, [天文学](天文学/README.md) Astronomy, [地球科学](地球科学/README.md) Earth science, [海洋科学](海洋科学/README.md) Marine science, [交通运输科学](交通运输科学/README.md) Transportation science, [制造科学](制造科学/README.md) Manufacturing science, [信息科学](信息科学/README.md) Information science, [医学](医学/README.md) Medicine, [农业科学](农业科学/README.md) Agricultural science.

- [已解决索引.md](已解决索引.md) : les 89 entrées pour lesquelles un article ou l'un de ses sous-problèmes est résolu, avec la méthode.
- [有解决声称索引.md](有解决声称索引.md) : les 86 entrées pour lesquelles une solution complète a été proposée mais pas encore confirmée par les pairs.

## Les statuts

| Statut | Dans les fiches | Signification |
|---|---|---|
| Résolu | `solved` 已解决 | Le problème tel que l'article l'énonce a été démontré ou réfuté, ou l'objectif indiqué a été atteint, et le résultat est publié dans une revue ou un support à comité de lecture, ou admis par la communauté |
| Solution annoncée, non confirmée | `claimed` 有解决声称，待确认 | Quelqu'un a donné publiquement une solution complète et en répond, mais il n'existe qu'une prépublication ou un manuscrit, ou qu'une vérification formelle, ou bien elle est publiée alors que des articles de synthèse récents considèrent encore le problème comme ouvert |
| Partiellement résolu | `partially_solved` 部分解决 | Un sous-problème nommé par l'article, ou un cas particulier ou une forme affaiblie que la littérature juge importants, est résolu ; le problème d'origine n'est pas clos |
| Non résolu | `unsolved` 未解决 | Toujours ouvert (y compris lorsque des bornes ont été améliorées sans clore aucun problème énoncé) |
| Direction ouverte | `open_direction` 开放方向 | L'article décrit une direction de recherche sans point d'arrivée décidable ; seuls les progrès sont consignés |
| Indéterminé | `undetermined` 未能判定 | Pas assez d'éléments probants trouvés |

Un article contient souvent plusieurs problèmes. La fiche les énumère comme sous-problèmes, juge chacun d'eux et en déduit le statut de l'article par une règle fixe. Les règles complètes se trouvent dans [docs/核查规程.md](docs/核查规程.md) (en chinois).

## Ce que contient le dépôt

- `<volume>/README.md` : tous les articles du volume avec leur statut.
- `<volume>/NNN-title.md` : une page lisible pour chaque article vérifié, générée à partir de sa fiche. Ne pas la modifier à la main.
- `data/status/<volume>/NNN.json` : la fiche de chaque article, seule source de référence. Les champs sont décrits au début de `tools/check_status.py`.
- `docs/核查规程.md` : comment vérifier et comment juger. `docs/子代理任务书.md` : les étapes pour rédiger une fiche (écrit comme une consigne pour des sous-agents IA ; une personne peut aussi la suivre).
- `tools/check_status.py` : le contrôle que chaque fiche doit passer. `tools/lit.py` : recherche bibliographique et cache des pages.
- `data/second_opinion.tsv` : le verdict indépendant d'autres modèles sur chaque fiche, et la façon dont les désaccords ont été traités.

Les fiches, les règles et les pages générées sont en chinois. Les issues et les pull requests sont les bienvenues dans toutes les langues.

## Comment les fiches ont été faites, et jusqu'où s'y fier

- Les fiches ont été rédigées par Claude, d'Anthropic : des sous-agents ont cherché dans la littérature et rédigé chaque fiche, et une session principale les a lues en entier avant de les accepter. Les faits proviennent surtout des recherches des sous-agents ; la session principale n'est pas revenue à la littérature primaire pour chacun d'eux.
- Chaque citation servant de preuve a été comparée par script à la page récupérée : c'est un passage continu du texte de cette page, et non une phrase écrite de mémoire. Une citation authentique ne rend pas la conclusion juste.
- Une partie des fiches a aussi été soumise à Gemini, GPT, Kimi et GLM pour un verdict indépendant (sans leur montrer le nôtre), et les désaccords ont été traités un par un ; voir `data/second_opinion.tsv`. Beaucoup de fiches n'ont pas été relues ainsi, ou les avis n'ont pas tous été traités.
- En 2025–2026 sont apparues de nombreuses preuves produites par une IA ou avec son aide. Elles sont jugées strictement. Un manuscrit signé seulement par une institution, sans personne nommée qui en réponde et sans formalisation complète, n'est pas enregistré comme « solution annoncée ». Un manuscrit doté d'une formalisation complète qu'un tiers a revérifiée est enregistré comme « solution annoncée », et non comme « résolu ».
- Conflit d'intérêts : le vérificateur est Claude. Lorsqu'une entrée concerne des travaux d'Anthropic ou d'OpenAI, le champ `notes` de la fiche le dit.
- La vérification date des environs du 25 décembre 2026. Les développements ultérieurs ne sont pas pris en compte.

## Règles encore à trancher

Ces règles ont été établies en cours de route, et les autres modèles les ont contestées plus d'une fois. La discussion est bienvenue.

- Faut-il garder « Solution annoncée, non confirmée » comme statut ou le fondre dans « Non résolu » ?
- Une question que l'article dit mal élucidée, mais dont la réponse existait en fait avant le livre : elle est actuellement enregistrée comme non résolue, puisqu'il ne s'agit pas d'un progrès postérieur au livre.
- Une prépublication uniquement textuelle mise en ligne ces dernières semaines : elle n'est actuellement pas enregistrée comme « solution annoncée » ; elle sera réexaminée quelques semaines plus tard.
- Un résultat sans article évalué par les pairs, mais avec plusieurs preuves indépendantes et une formalisation complète : peut-il être « résolu » ? (Exemple : une métrique à courbure sectionnelle positive sur S²×S², math-085.)
- Un cas particulier que l'article ne nomme pas mais que la littérature nomme, désormais démontré : l'article est-il « partiellement résolu » ? (math-068, 167, 169 et 175 sont actuellement jugés de façon incohérente.)
- Quand la définition donnée par l'article est plus étroite que son titre, lequel des deux l'emporte ? (Exemple : physics-286, les pentaquarks.)
- Pour les découvertes observationnelles et expérimentales, où s'arrête « solution annoncée » et où commence « résolu » ?

## Droits d'auteur

Le texte des articles appartient à Science Press et aux auteurs. **Il n'est pas dans ce dépôt.** On trouve ici les titres des articles, les fiches que nous avons rédigées et des phrases isolées citées des articles pour identifier chaque problème (le champ `posed`). Pour lire un article, reportez-vous au livre.

**Licence.** Les fiches, les index, les documents et les traductions que nous avons rédigés sont versés au domaine public sous [CC0 1.0](LICENSE) : chacun peut les utiliser, les adapter et les intégrer sans demander d'autorisation. Si vous les utilisez, merci de citer la source (voir [CITATION.cff](CITATION.cff)) ; c'est une demande, pas une condition. Le code du dossier `tools/` est sous [licence MIT](tools/LICENSE).

**Non couvert.** Les titres des articles du livre et leur répartition en volumes (ils figurent ici uniquement pour identifier les problèmes ; les droits éventuels restent à leurs titulaires) ; les phrases citées mot pour mot du livre, d'articles et de pages web (elles appartiennent à leurs auteurs ou éditeurs et ne sont citées ici qu'à des fins de vérification et de commentaire) ; et les contenus vers lesquels pointent les liens.

Ce projet n'a aucun lien avec Science Press ni avec les comités de rédaction de la collection, et n'est pas un projet officiel. Si vous détenez des droits sur un élément présent ici et estimez qu'il ne devrait pas s'y trouver, ouvrez une issue : nous la traiterons rapidement.

*Cette page est une traduction. La version de référence est le [README chinois](README.md).*
