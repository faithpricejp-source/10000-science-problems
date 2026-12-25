# Comment participer

[中文](CONTRIBUTING.md) · [English](CONTRIBUTING.en.md) · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md) · [Español](CONTRIBUTING.es.md) · **Français** · [Deutsch](CONTRIBUTING.de.md) · [Русский](CONTRIBUTING.ru.md)

Deux sortes de contributions sont les bienvenues : vérifier les fiches et résoudre les problèmes. Une issue suffit ; il n'est pas nécessaire de connaître git. Si vous préférez modifier une fiche directement, envoyez une pull request. Toutes les langues conviennent.

Ce que vous soumettez est publié sous les licences du dépôt : le code de `tools/` sous MIT, tout le reste sous CC0 1.0 (voir la section « Droits d'auteur » du [README](README.fr.md)). Merci de ne pas coller le texte du livre ni de longs passages de tiers.

## 1. Vous n'êtes pas d'accord avec une fiche

Ouvrez une issue avec l'identifiant de l'article dans le titre (par exemple `math-085`) et indiquez :

- Ce qui ne va pas : le statut, le découpage en sous-problèmes, un article manquant, une citation mal lue, une affirmation trop forte ou trop prudente.
- Sur quoi vous vous appuyez : un lien vers un article, une prépublication, un article de synthèse ou une liste de problèmes, si possible jusqu'au théorème ou à la phrase en question.

Une confirmation du type « c'est mon domaine et cette fiche est juste » est tout aussi utile. N'hésitez pas à en laisser une.

## 2. Prendre en charge un article qui n'a pas été vérifié

Tout article marqué 尚未核查 (pas encore vérifié) dans le `README.md` d'un volume peut être pris en charge. Les articles ne sont pas dans le dépôt, il vous faut donc le livre ; retrouvez l'article par son numéro et son titre dans l'index du volume.

1. Lisez [docs/核查规程.md](docs/核查规程.md) et [docs/子代理任务书.md](docs/子代理任务书.md) (en chinois ; une traduction automatique suffit pour travailler).
2. Rédigez `data/status/<volume>/NNN.json` sur le modèle des fiches existantes. De bons exemples à suivre : mathématiques 005, 059, 071, 083, 107, 125, 148 ; physique 025, 157, 228.
3. Lancez `python3 tools/check_status.py --shape --id <id>`. La commande contrôle les champs, les valeurs autorisées et la façon dont le statut de l'article est déduit.
4. Envoyez une pull request. Les pages lisibles et les index sont régénérés à partir des fiches par les responsables du dépôt ; ne les modifiez pas.

Le contrôle complet (sans `--shape`) vérifie deux choses de plus. Il ne peut pas être exécuté dans le dépôt public ; les responsables le lancent donc avant la fusion : chaque citation servant de preuve doit être un passage continu du texte de la page citée (vous pouvez le vérifier vous-même une fois que `tools/lit.py fetch <url>` a placé la page dans le cache), et `posed` doit reprendre les termes mêmes de l'article.

Une pull request n'est pas fusionnée avec le bouton : les pages et les index sont générés à partir des fiches ; les responsables vérifient donc la modification, l'intègrent, régénèrent, puis ferment la pull request en indiquant le commit qui l'a reprise. Ce commit vous crédite comme co-auteur.

Les fiches sont actuellement rédigées en chinois. Si vous ne pouvez pas écrire en chinois, rédigez la fiche en anglais et signalez-le ; les responsables la traduiront.

Rédiger des fiches avec une IA ne pose pas de problème ; c'est ainsi que celles-ci ont été faites. Indiquez quel modèle vous avez utilisé et assurez-vous que chaque citation figure réellement sur la page citée.

## 3. Vous avez résolu un problème

Ouvrez une issue avec l'identifiant de l'article et « solution annoncée » dans le titre, et donnez :

- L'énoncé exact du résultat, et le sous-problème de la fiche auquel il répond.
- Un lien vers l'article, la prépublication ou le dépôt de la preuve formelle.
- Qui en répond (des personnes nommées), si quelqu'un d'autre l'a vérifié, et si une IA a été utilisée dans la preuve.

La fiche est alors mise à jour selon l'étape 3 de [docs/核查规程.md](docs/核查规程.md) :

- Une solution complète donnée publiquement par des auteurs nommés qui en répondent est enregistrée comme « Solution annoncée, non confirmée ». Un manuscrit uniquement textuel datant de quelques semaines à peine est d'abord enregistré comme un progrès, puis réexaminé plus tard ; s'il est accompagné d'une formalisation complète vérifiée par machine, ce délai ne s'applique pas.
- Une fois qu'elle est publiée après évaluation par les pairs, ou utilisée comme résultat établi dans l'article évalué par les pairs de quelqu'un d'autre, ou qu'un article de synthèse du domaine dit le problème résolu, elle est enregistrée comme « Résolu ».
- Un cas particulier, un résultat sous hypothèses supplémentaires ou une borne améliorée vont dans les notes de progrès, et les règles déterminent s'ils comptent comme « Partiellement résolu ».

Ce dépôt enregistre des statuts. Il n'évalue pas les preuves ; c'est aux spécialistes du domaine de dire si une preuve est juste.

## 4. Vous n'êtes pas d'accord avec les règles

Le README énumère les règles qui ne sont pas encore tranchées. Pour discuter de l'une d'elles, ouvrez une issue dont le titre commence par « Règles : ».

## Les champs d'une fiche

`id`, `checked_at`, `kind` (conjecture / question / direction), `status`, `confidence`, `summary` (l'état des choses, rédigé pour des non-spécialistes), `searches` (ce qui a été cherché), `evidence` (`url`, `title`, `year`, `quote`, `supports`), `subproblems` (`name`, `statement`, `posed`, `status`, `progress`), `solution` (en cas de statut résolu ou de solution annoncée : `result`, `authors`, `year`, `method`), `frontier` (jusqu'où l'on est allé), `notes` (remarques sur le verdict, l'autre lecture possible, ce qui n'a pas été vérifié, conflits d'intérêts). Les détails sont au début de `tools/check_status.py`.

*Cette page est une traduction. La version de référence est la [version chinoise](CONTRIBUTING.md).*
