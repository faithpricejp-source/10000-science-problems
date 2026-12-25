# Wo die „10000 wissenschaftlichen Probleme“ heute stehen

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Русский](README.ru.md)

*10000 wissenschaftliche Probleme* (《10000 个科学难题》, *10000 Selected Problems in Sciences*, Science Press, Peking, seit 2009 in Einzelbänden erschienen) ist eine Reihe, in der Forschende aus den einzelnen Fachgebieten die damals offenen Probleme beschrieben haben. Die 10000 ist der Name der Reihe, keine Zählung: Die elf hier erfassten Bände enthalten insgesamt 3177 Artikel (der Band Biologie ist noch nicht aufgenommen). Mehr als zehn Jahre später stellt sich die Frage: Welche davon sind gelöst, für welche gibt es eine noch nicht bestätigte Antwort, und welche sind weiterhin offen?

Dieses Repository beantwortet diese Frage Artikel für Artikel. Zu jedem Artikel gibt es einen Eintrag: den heutigen Stand, wer das Problem wann und wie gelöst hat, oder wie weit man bisher gekommen ist. Jede Aussage ist mit einem Link zur Quelle und einem wörtlichen, nachprüfbaren Zitat belegt.

**Die Arbeit ist nicht abgeschlossen. Wir veröffentlichen sie, damit sie gemeinsam zu Ende gebracht werden kann.** Für 492 Artikel liegt ein Eintrag vor (die gesamte Physik und die ersten 188 Artikel der Mathematik). Zu den übrigen Bänden gibt es nur eine Titelliste.

## Worum wir bitten

1. **Die Einträge prüfen.** Sie wurden von einer KI geschrieben, und niemand vom Fach ist sie Zeile für Zeile durchgegangen; einige sind also falsch. Lesen Sie diejenigen, bei denen Sie sich auskennen. Ein falsches Urteil, eine fehlende zentrale Arbeit, eine zu weit gehende Aussage: All das ist eine Meldung wert. Noch nicht geprüfte Artikel können Sie übernehmen.
2. **Lösen, was ungelöst ist.** Wenn Sie (oder Ihre KI) ein als ungelöst geführtes Problem lösen, stellen Sie die Arbeit, den Preprint oder den formalen Beweis in ein Issue; der Eintrag wird dann nach denselben Regeln aktualisiert. Die 86 Einträge mit dem Status „Lösung behauptet, unbestätigt“ brauchen am dringendsten jemanden vom Fach, der sie bestätigt oder die Lücke findet: siehe [有解决声称索引.md](有解决声称索引.md).

Wie Sie etwas einreichen, steht in [CONTRIBUTING.de.md](CONTRIBUTING.de.md).

## Bisherige Ergebnisse

| Band | Geprüft | Gelöst | Lösung behauptet, unbestätigt | Teilweise gelöst | Ungelöst | Offene Richtung | Unbestimmt |
|---|---|---|---|---|---|---|---|
| [数学](数学/README.md) Mathematics | 188 | 7 | 28 | 41 | 98 | 13 | 1 |
| [物理学](物理学/README.md) Physics | 304 | 11 | 3 | 44 | 184 | 62 | 0 |

Nur Titelverzeichnis, noch nicht begonnen: [化学](化学/README.md) Chemistry, [天文学](天文学/README.md) Astronomy, [地球科学](地球科学/README.md) Earth science, [海洋科学](海洋科学/README.md) Marine science, [交通运输科学](交通运输科学/README.md) Transportation science, [制造科学](制造科学/README.md) Manufacturing science, [信息科学](信息科学/README.md) Information science, [医学](医学/README.md) Medicine, [农业科学](农业科学/README.md) Agricultural science.

- [已解决索引.md](已解决索引.md): die 89 Einträge, bei denen ein Artikel oder eines seiner Teilprobleme gelöst ist, mit Angabe der Methode.
- [有解决声称索引.md](有解决声称索引.md): die 86 Einträge, bei denen eine vollständige Lösung vorgelegt, aber von der Fachwelt noch nicht bestätigt wurde.

## Die Statusangaben

| Status | In den Einträgen | Bedeutung |
|---|---|---|
| Gelöst | `solved` 已解决 | Das Problem ist in der Formulierung des Artikels bewiesen oder widerlegt, oder das genannte Ziel ist erreicht, und das Ergebnis ist in einem Organ mit Peer-Review veröffentlicht oder vom Fach anerkannt |
| Lösung behauptet, unbestätigt | `claimed` 有解决声称，待确认 | Jemand hat öffentlich eine vollständige Lösung vorgelegt und steht dafür ein, aber es gibt nur einen Preprint oder ein Manuskript, nur eine formale Verifikation, oder die Lösung ist veröffentlicht, während neuere Übersichtsarbeiten das Problem weiterhin als offen bezeichnen |
| Teilweise gelöst | `partially_solved` 部分解决 | Ein im Artikel genanntes Teilproblem oder ein Spezialfall oder eine schwächere Form, die in der Literatur als bedeutend gilt, ist gelöst; das ursprüngliche Problem ist nicht abgeschlossen |
| Ungelöst | `unsolved` 未解决 | Weiterhin offen (auch bei verbesserten Schranken, die kein formuliertes Problem abschließen) |
| Offene Richtung | `open_direction` 开放方向 | Der Artikel beschreibt eine Forschungsrichtung ohne entscheidbaren Endpunkt; festgehalten wird nur der Fortschritt |
| Unbestimmt | `undetermined` 未能判定 | Es wurden nicht genügend Belege gefunden |

Ein Artikel enthält oft mehrere Probleme. Der Eintrag führt sie als Teilprobleme auf, beurteilt jedes einzeln und leitet daraus nach einer festen Regel den Status des Artikels ab. Die vollständigen Regeln stehen in [docs/核查规程.md](docs/核查规程.md) (auf Chinesisch).

## Was das Repository enthält

- `<volume>/README.md`: alle Artikel des Bandes mit ihrem Status.
- `<volume>/NNN-title.md`: eine lesbare Seite zu jedem geprüften Artikel, aus dem Eintrag erzeugt. Bitte nicht von Hand bearbeiten.
- `data/status/<volume>/NNN.json`: der Eintrag zu jedem Artikel, die einzige maßgebliche Quelle. Die Felder sind am Anfang von `tools/check_status.py` beschrieben.
- `docs/核查规程.md`: wie geprüft und wie geurteilt wird. `docs/子代理任务书.md`: die Schritte zum Schreiben eines Eintrags (als Auftrag für KI-Subagenten verfasst; auch ein Mensch kann danach vorgehen).
- `tools/check_status.py`: die Prüfung, die ein Eintrag bestehen muss. `tools/lit.py`: Literatursuche und Seiten-Cache.
- `data/second_opinion.tsv`: das unabhängige Urteil anderer Modelle zu jedem Eintrag und wie mit Abweichungen umgegangen wurde.

Die Einträge, die Regeln und die erzeugten Seiten sind auf Chinesisch. Issues und Pull Requests sind in jeder Sprache willkommen.

## Wie die Einträge entstanden sind und wie weit man ihnen trauen kann

- Die Einträge wurden von Claude (Anthropic) geschrieben: Subagenten durchsuchten die Literatur und verfassten die einzelnen Einträge, eine Hauptsitzung las sie vor der Übernahme durch. Die Fakten stammen hauptsächlich aus den Recherchen der Subagenten; die Hauptsitzung hat nicht für jeden einzelnen die Primärliteratur herangezogen.
- Jedes als Beleg angeführte Zitat wurde per Skript mit der abgerufenen Seite abgeglichen: Es ist ein zusammenhängendes Textstück von dieser Seite und nicht aus dem Gedächtnis geschrieben. Ein echtes Zitat macht die Schlussfolgerung noch nicht richtig.
- Ein Teil der Einträge wurde außerdem Gemini, GPT, Kimi und GLM zur unabhängigen Beurteilung vorgelegt (ohne ihnen unser Urteil zu zeigen), und jede Abweichung wurde einzeln behandelt; siehe `data/second_opinion.tsv`. Viele Einträge sind nicht auf diese Weise begutachtet worden, oder die Rückmeldungen sind noch nicht alle bearbeitet.
- In den Jahren 2025–2026 erschienen viele Beweise, die von KI oder mit ihrer Hilfe erstellt wurden. Sie werden streng beurteilt. Ein Manuskript, das nur von einer Institution gezeichnet ist, ohne namentlich genannte verantwortliche Person und ohne vollständige Formalisierung, wird nicht als „Lösung behauptet“ geführt. Eines mit vollständiger Formalisierung, die von dritter Seite nachgeprüft wurde, wird als „Lösung behauptet“ geführt, nicht als „Gelöst“.
- Interessenkonflikt: Der Prüfer ist Claude. Wo ein Eintrag Arbeiten von Anthropic oder OpenAI betrifft, ist das im Feld `notes` vermerkt.
- Das Prüfdatum liegt um den 25. Dezember 2026. Spätere Entwicklungen sind nicht berücksichtigt.

## Noch nicht festgelegte Regeln

Diese Regeln sind während der Arbeit entstanden, und die anderen Modelle haben ihnen mehr als einmal widersprochen. Diskussion ist willkommen.

- Ob „Lösung behauptet, unbestätigt“ als eigener Status bestehen bleibt oder in „Ungelöst“ aufgeht.
- Eine Frage, die der Artikel als ungeklärt bezeichnet, deren Antwort aber schon vor Erscheinen des Buches vorlag: derzeit als ungelöst geführt, da es sich nicht um einen Fortschritt nach dem Buch handelt.
- Ein reiner Text-Preprint aus den letzten Wochen: derzeit nicht als „Lösung behauptet“ geführt; wird einige Wochen später erneut angesehen.
- Ein Ergebnis ohne begutachtete Arbeit, aber mit mehreren unabhängigen Beweisen und einer vollständigen Formalisierung: Kann es „Gelöst“ sein? (Beispiel: eine Metrik positiver Schnittkrümmung auf S²×S², math-085.)
- Ein Spezialfall, den nicht der Artikel, wohl aber die Literatur benennt, ist nun bewiesen: Ist der Artikel damit „Teilweise gelöst“? (math-068, 167, 169 und 175 sind derzeit uneinheitlich beurteilt.)
- Wenn die Definition im Artikel selbst enger ist als sein Titel, was ist dann maßgeblich? (Beispiel: physics-286, Pentaquarks.)
- Wo bei Entdeckungen durch Beobachtung und Experiment „Lösung behauptet“ endet und „Gelöst“ beginnt.

## Urheberrecht

Die Rechte am Text der Artikel liegen bei Science Press und den Autorinnen und Autoren. **Er ist nicht in diesem Repository enthalten.** Hier finden sich: die Titel der Artikel, die von uns geschriebenen Einträge und einzelne Sätze, die aus den Artikeln zitiert werden, um das jeweilige Problem zu bezeichnen (das Feld `posed`). Wer einen Artikel lesen möchte, muss auf das Buch zurückgreifen.

**Lizenz.** Die von uns geschriebenen Einträge, Verzeichnisse, Dokumente und Übersetzungen werden unter [CC0 1.0](LICENSE) in die Gemeinfreiheit entlassen: Jede und jeder darf sie ohne Rückfrage nutzen, bearbeiten und übernehmen. Wer sie nutzt, wird gebeten, die Quelle zu nennen (siehe [CITATION.cff](CITATION.cff)); das ist eine Bitte, keine Bedingung. Der Code unter `tools/` steht unter der [MIT-Lizenz](tools/LICENSE).

**Nicht erfasst.** Die Titel der Artikel des Buches und ihre Gliederung in Bände (sie stehen hier nur, um die Probleme zu bezeichnen; etwaige Rechte verbleiben bei den Rechteinhabern); wörtlich aus dem Buch, aus Arbeiten und von Webseiten zitierte Sätze (sie gehören ihren Autorinnen, Autoren oder Verlagen und werden hier nur zur Überprüfung und Kommentierung zitiert); sowie die Inhalte, auf die die Links verweisen.

Dieses Projekt steht in keiner Verbindung zu Science Press oder den Herausgebergremien der Reihe und ist kein offizielles Projekt. Wenn Sie Rechte an etwas halten, das hier steht, und meinen, es gehöre nicht hierher, eröffnen Sie bitte ein Issue; wir kümmern uns umgehend darum.

*Diese Seite ist eine Übersetzung. Maßgeblich ist die [chinesische README](README.md).*
