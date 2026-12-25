# Mitmachen

[中文](CONTRIBUTING.md) · [English](CONTRIBUTING.en.md) · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md) · [Español](CONTRIBUTING.es.md) · [Français](CONTRIBUTING.fr.md) · **Deutsch** · [Русский](CONTRIBUTING.ru.md)

Zwei Arten von Beiträgen sind willkommen: Einträge prüfen und die Probleme lösen. Ein Issue genügt, Git ist nicht nötig. Wer einen Eintrag lieber direkt bearbeitet, schickt einen Pull Request. Jede Sprache ist in Ordnung.

Was Sie einreichen, wird unter den Lizenzen des Repositorys veröffentlicht: Code unter `tools/` unter MIT, alles Übrige unter CC0 1.0 (siehe den Abschnitt „Urheberrecht“ der [README](README.de.md)). Bitte fügen Sie weder den Text des Buches noch längere Passagen Dritter ein.

## 1. Sie sind mit einem Eintrag nicht einverstanden

Eröffnen Sie ein Issue mit der Artikel-ID im Titel (zum Beispiel `math-085`) und schreiben Sie:

- Was falsch ist: der Status, die Aufteilung in Teilprobleme, eine fehlende Arbeit, ein missverstandenes Zitat, eine zu starke oder zu vorsichtige Aussage.
- Worauf Sie sich stützen: ein Link zu einer Arbeit, einem Preprint, einer Übersichtsarbeit oder einer Problemliste, möglichst mit Angabe des Satzes oder der Textstelle.

Eine Bestätigung wie „Das ist mein Fachgebiet, und dieser Eintrag stimmt“ ist genauso nützlich. Bitte hinterlassen Sie auch so etwas.

## 2. Einen noch nicht geprüften Artikel übernehmen

Jeder Artikel, der in der `README.md` eines Bandes mit 尚未核查 (noch nicht geprüft) gekennzeichnet ist, kann übernommen werden. Die Artikel selbst liegen nicht im Repository, Sie brauchen also das Buch; den Artikel finden Sie über Nummer und Titel im Verzeichnis des Bandes.

1. Lesen Sie [docs/核查规程.md](docs/核查规程.md) und [docs/子代理任务书.md](docs/子代理任务书.md) (auf Chinesisch; eine maschinelle Übersetzung reicht zum Arbeiten aus).
2. Schreiben Sie `data/status/<volume>/NNN.json` nach dem Muster der vorhandenen Einträge. Gute Vorlagen: Mathematik 005, 059, 071, 083, 107, 125, 148; Physik 025, 157, 228.
3. Führen Sie `python3 tools/check_status.py --shape --id <id>` aus. Geprüft werden die Felder, die zulässigen Werte und die Ableitung des Artikelstatus.
4. Schicken Sie einen Pull Request. Die lesbaren Seiten und die Verzeichnisse werden von den Betreuern aus den Einträgen neu erzeugt; bitte nicht bearbeiten.

Die vollständige Prüfung (ohne `--shape`) kontrolliert zwei weitere Punkte. Sie kann im öffentlichen Repository nicht laufen, deshalb führen die Betreuer sie vor dem Merge aus: Jedes als Beleg angeführte Zitat muss ein zusammenhängendes Textstück der angegebenen Seite sein (das können Sie selbst kontrollieren, nachdem `tools/lit.py fetch <url>` die Seite in den Cache gelegt hat), und `posed` muss der Wortlaut des Artikels sein.

Ein Pull Request wird nicht per Knopfdruck zusammengeführt: Die Seiten und Verzeichnisse werden aus den Eintragsdateien erzeugt. Die Betreuer prüfen daher die Änderung, übernehmen sie, erzeugen alles neu und schließen dann den Pull Request mit einem Hinweis auf den Commit, der sie übernommen hat. Dieser Commit nennt Sie als Mitautorin oder Mitautor.

Die Einträge werden derzeit auf Chinesisch geschrieben. Wenn Sie kein Chinesisch schreiben, verfassen Sie den Eintrag auf Englisch und weisen Sie darauf hin; die Betreuer übersetzen ihn.

Einträge mit einer KI zu schreiben ist in Ordnung; so sind auch die vorhandenen entstanden. Geben Sie an, welches Modell Sie verwendet haben, und stellen Sie sicher, dass jedes Zitat wirklich auf der angegebenen Seite steht.

## 3. Sie haben ein Problem gelöst

Eröffnen Sie ein Issue mit der Artikel-ID und „Lösung behauptet“ im Titel und geben Sie an:

- Die genaue Formulierung des Ergebnisses und welches Teilproblem des Eintrags es beantwortet.
- Einen Link zur Arbeit, zum Preprint oder zum Repository mit dem formalen Beweis.
- Wer dafür einsteht (namentlich genannte Personen), ob jemand anderes es geprüft hat und ob beim Beweis KI eingesetzt wurde.

Der Eintrag wird dann nach Schritt 3 von [docs/核查规程.md](docs/核查规程.md) aktualisiert:

- Eine vollständige Lösung, die namentlich genannte Autoren öffentlich vorgelegt haben und für die sie einstehen, wird als „Lösung behauptet, unbestätigt“ geführt. Ein reines Textmanuskript, das erst wenige Wochen alt ist, wird zunächst als Fortschritt vermerkt und später erneut angesehen; für eines mit vollständiger, maschinell geprüfter Formalisierung gilt diese Wartezeit nicht.
- Sobald die Lösung nach Peer-Review veröffentlicht ist, in einer begutachteten Arbeit anderer als gesichertes Ergebnis verwendet wird oder eine Übersichtsarbeit des Fachs das Problem als gelöst bezeichnet, wird sie als „Gelöst“ geführt.
- Ein Spezialfall, ein Ergebnis unter zusätzlichen Voraussetzungen oder eine verbesserte Schranke kommt in die Angaben zum Fortschritt; ob das als „Teilweise gelöst“ zählt, entscheiden die Regeln.

Dieses Repository hält den Stand fest. Es begutachtet keine Beweise; ob ein Beweis richtig ist, hat das Fach zu entscheiden.

## 4. Sie sind mit den Regeln nicht einverstanden

In der README stehen die Regeln, die noch nicht festgelegt sind. Um eine davon zu diskutieren, eröffnen Sie ein Issue, dessen Titel mit „Regeln:“ beginnt.

## Die Felder eines Eintrags

`id`, `checked_at`, `kind` (conjecture / question / direction), `status`, `confidence`, `summary` (der Stand der Dinge, für Fachfremde geschrieben), `searches` (wonach gesucht wurde), `evidence` (`url`, `title`, `year`, `quote`, `supports`), `subproblems` (`name`, `statement`, `posed`, `status`, `progress`), `solution` (falls gelöst oder Lösung behauptet: `result`, `authors`, `year`, `method`), `frontier` (wie weit man gekommen ist), `notes` (Anmerkungen zum Urteil, die andere mögliche Lesart, was nicht überprüft wurde, Interessenkonflikte). Die Einzelheiten stehen am Anfang von `tools/check_status.py`.

*Diese Seite ist eine Übersetzung. Maßgeblich ist die [chinesische Fassung](CONTRIBUTING.md).*
