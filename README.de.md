<sub>🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <b>Deutsch</b> · <a href="README.es.md">Español</a></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi

### Jedes Thema verstehen — und es sich selbst beweisen

> Kein „schöner erklärt". Es verwandelt *„ich glaube, ich habe es"* in *„ich habe das Tor passiert"*.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

Ein Agent-Skill, der jedes schwierige Thema in fünf **prüfbare** Artefakte zerlegt — und ein Kommando mitliefert, das nachsieht, ob er dir Märchen erzählt.

```bash
# SKILL.md + references/ + tools/ + templates/ ins Skills-Verzeichnis legen
python3 tools/adapt.py --name "dein thema" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## Zuerst das Ergebnis

Keine Werbefilme. Dieselbe Animations-Engine, zwei verschiedene Themen, je 121 Sekunden. **Klick auf ein Bild für das ganze Video; klick auf einen Link für die Schritt-für-Schritt-Zerlegung.**

| [Fall 1 · Zwei wissenschaftliche Hypothesen](examples/case-1-science-hypotheses/walkthrough.md) | [Fall 2 · Die Riemannsche Vermutung](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![Animation Fall 1](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![Animation Fall 2](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| Gegenbeispiel zum invarianten Unterraum ＋ Migration zu Post-Quanten-Kryptografie | Die Riemannsche Vermutung ＋ ein Beweis mit 17 Millionen Zeilen und null Kommentaren |
| **Wo es schwer wurde**: warum diese zwei Themen zusammengehören | **Wo es schwer wurde**: selbst der Autor sagt, er kann es nicht erklären |
| [Ganzes Video 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [Zerlegung](examples/case-1-science-hypotheses/walkthrough.md) | [Ganzes Video 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [Zerlegung](examples/case-2-riemann/walkthrough.md) |

> **Warum die Fälle zuerst kommen**: So gut die Methode sein mag — man muss das Ergebnis sehen, bevor man ihr glaubt.

---

## Wann du es brauchst

- Du liest einen 5.000-Wörter-Artikel, schließt den Tab und kannst nicht sagen, worum es ging.
- Du nickst im Meeting und weißt am Schreibtisch nicht, was du fragen sollst.
- Du willst ein neues Feld lernen, aber im Lesezeichenordner liegen schon 40 „Pflichtlektüren".
- Du musst jemandem etwas erklären, was du selbst nicht ganz greifst.

Wann nicht: eine Definition nachschlagen, eine Bibliothek installieren, etwas bauen. Mach das einfach — lass die fünf Stufen weg.

---

## Was es liefert

Ein Ordner, fünf Artefakte:

| Stufe | Artefakt | Ausgangstor |
|---|---|---|
| ① | 2-Minuten-Animation als Einzeldatei (Akt-Untertitel, Fortschrittsbalken, zurückhaltende 2D-Geometrie) | Ohne Notizen erklären können, „was es ist, warum es zählt" |
| ② | Interaktives Experiment mit drei Leveln (Einzel-HTML) | Jedes Level muss zuerst eine **falsche Intuition scheitern lassen**, bevor es weitergeht |
| ③ | Animierter SVG-Kausalgraph (10–15 Knoten, Quellen per Klick) | Jeden Strang der Reihe nach erzählen und die falsche Kausalität benennen |
| ④ | Klartext-Spickzettel (ASD-STE100, Metaphern verboten) | Auf einen Satz verdichten und „was hat das mit mir zu tun" beantworten |
| ⑤ | Abfrage mit geschlossenem Buch (5 Räume, Verpasstes zuerst) | ≥80 % richtig |

Dazu `index.md`: die These, was ich an der Methode geändert habe, Ergebnisse der Faktenprüfung, was noch fehlt.

---

## Schnellstart

```bash
# 1. SKILL.md, references/, tools/, templates/ ins Skills-Verzeichnis kopieren

# 2. erst das Thema sondieren — das entscheidet die Form dieses Laufs
python3 tools/adapt.py --name "dein thema" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. nach dem Lauf: trau dir nicht, lass die Prüfung laufen
python3 tools/verify_artifacts.py ./learn/dein-thema
```

Keine Fremdabhängigkeiten; `python3` (3.8+) genügt. Die Artefakte sind Offline-Einzel-HTML — Doppelklick, kein Netz.

---

## Warum du ihm trauen kannst

Das unterscheidet ihn von jedem anderen Erklär-Skill: **er hat Tore, und die Tore sind maschinell prüfbar.**

Echter Lauf, zwei Themen, je fünf Artefakte:

```
✔ PASS ① Akte          5
✔ PASS ② Erst scheitern Fehlerpfade vorhanden
✔ PASS ③ Falsch-Kausalität markiert
✔ PASS ④ Keine Metapher keine gefunden
✔ PASS ⑤ Antworten ≤3 Sätze
---
18 PASS / 0 WARN / 0 FAIL
Tor: passiert
```

Was er bei sich selbst gefunden hat (echt):

```
✘ FAIL ④ Keine Metapher  Treffer {'Schloss': 1}
Tor: nicht passiert — erst FAILs beheben, dann ausliefern
```

Der Autor hatte die Regel „keine Metaphern in Stufe ④" selbst gesetzt — und genau diese Datei dann „Spickzettel: die zwei Schlösser" genannt. Drei menschliche Durchsichten fanden es nicht. Das Skript fand es beim ersten Lauf. **Dieser Verstoß steht heute dauerhaft in der Fallen-Tabelle des Skills: „Selbstverstoß".**

Der Prüfer nennt außerdem drei Dinge, die er **nicht** prüfen kann und die ein Mensch durchsehen muss: Aussagestärke, ob „erst scheitern" echt ist, leichte Metaphern. Er tut nicht so, als wäre er vollständig.

---

## Es ist keine feste Pipeline

Vor jedem Lauf entscheidet eine Sechs-Dimensionen-Sonde (Klarheit / Demonstrierbarkeit / Primärquellen / kann der Autor es selbst erklären / Dichte an Fehlinformation / Zeitspanne) über die Form. Derselbe Skill, zwei Themen, zwei Formen:

|  | Thema A | Thema B |
|---|---|---|
| Sonde | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Stufe ④ | ergänzt „Korrekturen" | ergänzt „**Grenzen**" + „Korrekturen" |
| Stufe ⑤ | 4 Räume, 16 Fragen | **5 Räume, 20 Fragen** (+ ein „Grenzen"-Raum) |

`e0` heißt: *der Originalautor sagt selbst, dass er es nicht erklären kann*. Bei so einem Thema keine ausdrückliche Grenze in ④ zu ziehen und keine eigene Frage in ⑤ zu stellen, hieße, Verständnis im Namen des Autors zu behaupten. **Das ist die wertvollste Urteilsentscheidung dieses Skills, und sie wird von Parametern gesteuert, nicht von Vorlagen.**

---

## Es ist zum Ändern gedacht

Standardwerte sind unwichtig. Die fünf Stufen schützen die Tore; alles andere ist einstellbar, und Einstellen ist erwünscht:

- **Sonde ändern**: `DIM` in `tools/adapt.py` ist ein Dict mit sechs Zeilen. Dimension hinzufügen, Schwelle ändern.
- **Tor ändern**: 80 % zu lasch? Ändere es — **und ändere auch `tools/verify_artifacts.py`**. Eine Regel, die nur in Prosa lebt, ist ein Slogan.
- **Lokale Konventionen ergänzen**: `references/local.md` anlegen mit deinen Pfaden, deinem Notizsystem, deinen Liefervorlieben. Der Skill liest sie, der Prüfer ignoriert sie, der Packer schließt sie aus.
- **Engines tauschen**: die vier HTML-Engines in `templates/` sind Startpunkt, keine Obergrenze. Eigenes Visual-System, Remotion oder schlichtes Markdown — solange die Artefakte die 18 Prüfungen bestehen.
- **Nur eine Stufe laufen lassen**: „nutze nodifis Stufe 3 für diese Zeitleiste" ist gültig. Pipeline überspringen ist erlaubt; Tor überspringen nicht.

Jeden Lauf in `runs/ledger.md` festhalten. **Ein Skill, den niemand ändern kann, wird nach zwei Einsätzen umgangen; ein Skill, den man ändern kann und dessen Änderungen nachvollziehbar sind, wächst mit der Person, die ihn nutzt.**

---

## Worin es sich unterscheidet

| | Die meisten Erklär-Skills | nodifi |
|---|---|---|
| Ergebnis | eine hübsche HTML-Seite / ein Video | fünf Artefakte, jedes mit Ausgangsstandard |
| Prüfung | keine | 18 Strukturprüfungen + 3 menschenpflichtige Punkte |
| Schwierigkeit richtet sich nach | Tonlage des Publikums | **Eigenschaften des Themas** |
| Scheitern | still (alles sieht richtig aus) | laut (FAIL, Exit-Code ≠ 0) |
| Verankerung | meist keine | Abfrage mit geschlossenem Buch, Verpasstes zuerst |

---

## Sicherheit

- Kein Netz, keine externen APIs, kein Upload. Artefakte sind lokales HTML.
- Der Prüfer ist schreibgeschützt. Er schreibt und löscht nie.
- `tools/pack_public.sh` sucht beim Packen nach privaten Pfaden und bricht mit Fehler ab, wenn er fündig wird — vertrau dem Tor, nicht dem Autor.
- Er sendet nie etwas in deinem Namen. Veröffentlichen, Pushen, Deployen braucht immer deine ausdrückliche Zustimmung.

---

## Dateistruktur

```
SKILL.md                 Hauptfluss: These → Sonde → fünf Stufen → Prüfungen → Lieferung → Rückblick
references/
  adaptive.md            Sonden-Rubrik, Stellschrauben je Stufe, Selbstkorrektur-Fragen, rote Linien
  prompts.md             die fünf Prompts (mit den unverzichtbaren Constraint-Zeilen)
  build-notes.md         Engine-Implementierung und Debugging-Notizen
  local.md               (optional, privat, wird nie ausgeliefert) deine Pfade und Konventionen
tools/
  adapt.py               Themensonde → Form dieses Laufs
  verify_artifacts.py    18 Artefakt-Prüfungen + 3 menschenpflichtige Punkte
  pack_public.sh         baut das Release-Paket (schließt Privates aus, benennt um, grept)
  check_i18n.py          prüft, ob die 7 READMEs synchron bleiben
templates/
  01-animation.html      Engine Stufe ① (Canvas-Timeline)
  02-interactive.html    Engine Stufe ② (Zustandsmaschine + Doppel-Canvas)
  03-graph.html          Engine Stufe ③ (SVG-Knotengraph + Drawer)
  04-quiz.html           Engine Stufe ⑤ (Räume + Tour mit geschlossenem Buch)
examples/                zwei echte Läufe: Zerlegung + Begründung + Ergebnis ④ + Medien
runs/ledger.md           Lauf-Journal (lokal, wird nie ausgeliefert)
test-prompts.json        Regressionstests
```

---

## Zwei Läufe, ein Skill

| | Fall 1 | Fall 2 |
|---|---|---|
| Thema | Zwei wissenschaftliche Hypothesen | Riemannsche Vermutung und Maschinenbeweis |
| Knackpunkt | Warum diese zwei Themen zusammengehören | Der Autor selbst kann es nicht erklären |
| Sonde | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Form | zwei Spuren (Theorie / Technik) | zwei Spuren (Herleitung / Prüfung) + Grenzen-Abschnitt + Grenzen-Raum |
| Prüfung | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

Jeder Fall hat ein `walkthrough.md`: eine Zerlegung Stufe für Stufe mit Bildern, dem Kausalgraph und dem Ausgangsstandard jeder Stufe.

Lies den Abschnitt „was ich an der Methode geändert habe" in jedem `index.md` — **dort lebt das Urteilsvermögen.**

---

## Eine einzige Regel

Wenn ein Tor nicht passiert wird, geht es nicht weiter — und es wird nicht so getan, als wäre es passiert. Wenn eine Tatsache nicht prüfbar ist, wird sie markiert, nicht erfunden.

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## Übersetzungen

| Sprache | Datei |
|---|---|
| English | [`README.md`](README.md) *(Quelle der Wahrheit)* |
| 中文 | [`README.zh-CN.md`](README.zh-CN.md) |
| 日本語 | [`README.ja.md`](README.ja.md) |
| 한국어 | [`README.ko.md`](README.ko.md) |
| Français | [`README.fr.md`](README.fr.md) |
| Deutsch | `README.de.md` |
| Español | [`README.es.md`](README.es.md) |

Übersetzungen werden von Hand gepflegt und von `tools/check_i18n.py` geprüft (gleicher Sync-Tag, gleiche Abschnittszahl, alle 7 Links vorhanden). Hinkt eine Übersetzung hinterher, sagt der Prüfer es — er scheitert nicht still.

**`SKILL.md` ist auf Chinesisch.** Agenten lesen das problemlos; eine englische Kopie würde den Aufwand verdoppeln, ohne einen Leser zu gewinnen. Wer ein englisches SKILL.md will, öffne ein Issue — es ist eine bewusste Auslassung, kein Versehen.
