<sub>🌐 <b>English</b> · <a href="README.zh-CN.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi

### Understand anything — and prove it to yourself

> Not "prettier explanations". It turns *"I think I get it"* into *"I passed the gate"*.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

An agent skill that breaks any hard topic into five **checkable** artifacts — and ships a command that checks itself for lying to you.

```bash
# drop SKILL.md + references/ + tools/ + templates/ into your skills directory
python3 tools/adapt.py --name "your topic" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## See it first

Not a promo reel. The same animation engine, two different topics, 121 seconds each. **Click a frame to watch the full video; click a link for the step-by-step teardown.**

| [Case 1 · Two scientific hypotheses](examples/case-1-science-hypotheses/walkthrough.md) | [Case 2 · The Riemann hypothesis](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![Case 1 animation](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![Case 2 animation](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| Invariant subspace counterexample + post-quantum migration | The Riemann hypothesis + a 17-million-line proof with zero comments |
| **Where it got hard**: why these two topics belong together | **Where it got hard**: even the author says he can't explain it |
| [Full video 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [Teardown](examples/case-1-science-hypotheses/walkthrough.md) | [Full video 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [Teardown](examples/case-2-riemann/walkthrough.md) |

> **Why the cases come first**: no matter how good the method is, you need to see the output before you trust it.

---

## When you need it

- You finish a 5,000-word article, close the tab, and can't say what it was about.
- You nod in a meeting, then get back to your desk with no idea what to ask.
- You want to learn a new field, but the bookmarks folder already has 40 "essential reads".
- You have to explain something to someone else that you don't fully grasp yourself.

When you don't need it: looking up a definition, installing a library, building something. Just do it — don't run five stages.

---

## What it delivers

One folder, five artifacts:

| Stage | Artifact | Exit gate |
|---|---|---|
| ① | 2-minute single-file animation (act captions, progress bar, restrained 2D geometry) | Can explain "what it is, why it matters" without notes |
| ② | Three-level interactive experiment (single-file HTML) | Each level must first make a **wrong intuition fail** before it lets you pass |
| ③ | Animated SVG causal graph (10–15 nodes, sources on click) | Can narrate each thread in order, and name where the causation is fake |
| ④ | Plain-language cheat sheet (ASD-STE100, metaphors banned) | Can compress it to one sentence and answer "what's this to me" |
| ⑤ | Closed-book retrieval quiz (5 rooms, missed items surface first) | Score ≥80% |

Plus `index.md`: the thesis, what I changed about the method, fact-check results, what's still missing.

---

## Quick start

```bash
# 1. copy SKILL.md, references/, tools/, templates/ into your skills directory

# 2. probe the topic first — it decides the shape of this run
python3 tools/adapt.py --name "your topic" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. after the run, don't trust yourself — run the check
python3 tools/verify_artifacts.py ./learn/your-topic
```

Zero third-party dependencies; `python3` (3.8+) is all you need. Artifacts are offline single-file HTML — double-click to open, no network.

---

## Why you can trust it

This is what separates it from every other explainer skill: **it has gates, and the gates are machine-checkable.**

Real run, two topics, five artifacts each:

```
✔ PASS ① acts          5
✔ PASS ② fail-first    failure paths present
✔ PASS ③ fake-causation labelled
✔ PASS ④ no metaphor   none found
✔ PASS ⑤ answers ≤3 sentences
---
18 PASS / 0 WARN / 0 FAIL
gate: passed
```

What it caught on itself (real):

```
✘ FAIL ④ no metaphor  hit {'lock': 1}
gate: failed — fix the FAILs before shipping
```

The author had set the rule "no metaphors in stage ④" — then titled that same file "cheat sheet: the two locks". Three human reviews missed it. The script caught it in one run. **That failure is now a permanent entry in the skill's trap table: "self-violation".**

The verifier also prints three things it **cannot** check, for a human to pass: claim strength, whether fail-first is real, light metaphors. It doesn't pretend to be complete.

---

## It is not a fixed pipeline

Before each run, a six-dimension probe (clarity / demonstrability / primary-source availability / whether the original author can even explain it / misinformation density / time span) reshapes the stages. Same skill, two topics, two shapes:

|  | Topic A | Topic B |
|---|---|---|
| Probe | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Stage ④ | adds a "corrections" section | adds "**limits**" + "corrections" |
| Stage ⑤ | 4 rooms, 16 questions | **5 rooms, 20 questions** (+ a "limits" room) |

`e0` means *the original author himself says he can't explain it*. For such a topic, failing to draw an explicit boundary in ④ and a dedicated question in ⑤ would amount to claiming understanding on the author's behalf. **That judgement is the most valuable thing in this skill, and it is driven by parameters, not templates.**

---

## It invites you to change it

Defaults don't matter. The five stages protect the gates; everything else is tunable, and tuning is encouraged:

- **Change the probe**: `DIM` in `tools/adapt.py` is a six-line dict. Add a dimension, change a threshold.
- **Change the gate**: think 80% is too loose? Change it — **and change `tools/verify_artifacts.py` too**. A rule that lives only in prose is a slogan.
- **Add local conventions**: create `references/local.md` with your output paths, note system, delivery preferences. The skill reads it; the verifier ignores it; the packer excludes it.
- **Swap the engines**: the four HTML engines in `templates/` are a starting point, not a ceiling. Bring your own visual system, Remotion, or plain markdown — as long as the artifacts still pass the 18 checks.
- **Run a single stage**: "use nodifi's stage 3 on this timeline" is valid. Skipping the pipeline is allowed; skipping the gate is not.

Log each run in `runs/ledger.md`. **A skill nobody can change gets routed around after two uses; a skill you can change, with a record of what changed, grows with the person using it.**

---

## How it differs

| | Most explainer skills | nodifi |
|---|---|---|
| Output | one pretty HTML page / one video | five artifacts, each with an exit standard |
| Verification | none | 18 structural checks + 3 human-must-pass items |
| Difficulty adapts by | audience tone | **topic properties** |
| Failure mode | silent (everything looks fine) | loud (FAIL, non-zero exit) |
| Retention | usually absent | closed-book retrieval, missed items first |

---

## Safety

- No network, no external APIs, nothing uploaded. Artifacts are local HTML.
- The verifier is read-only. It never writes or deletes.
- `tools/pack_public.sh` greps for private paths at pack time and exits non-zero on a hit — trust the gate, not the author.
- It never sends anything on your behalf. Publishing, pushing and deploying always need your explicit say-so.

---

## Files

```
SKILL.md                 main flow: thesis → probe → five stages → checks → delivery → retro
references/
  adaptive.md            probe rubric, per-stage dials, self-correction questions, red lines
  prompts.md             the five prompts (with the constraint lines that must not be deleted)
  build-notes.md         engine implementation and debugging notes
  local.md               (optional, private, never shipped) your paths and conventions
tools/
  adapt.py               topic probe → shape of this run
  verify_artifacts.py    18 artifact checks + 3 human-must-pass items
  pack_public.sh         builds the release package (excludes private, renames, greps)
  check_i18n.py          verifies all 7 READMEs stay in sync
templates/
  01-animation.html      stage ① engine (canvas timeline)
  02-interactive.html    stage ② engine (state machine + dual canvas)
  03-graph.html          stage ③ engine (SVG node graph + drawer)
  04-quiz.html           stage ⑤ engine (rooms + closed-book tour)
examples/                two real runs: teardown + reasoning + stage ④ output + media
runs/ledger.md           run ledger (local, never shipped)
test-prompts.json        regression cases
```

---

## Two runs, one skill

| | Case 1 | Case 2 |
|---|---|---|
| Topic | Two scientific hypotheses | The Riemann hypothesis |
| Hard part | Why these topics belong together | The author himself can't explain it |
| Probe | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Shape | two lanes (theory / engineering) | two lanes (derivation / verification) + limits section + limits room |
| Check | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

Each case has a `walkthrough.md`: a stage-by-stage teardown with frames, the causal graph, and the exit standard for every stage.

Read the "what I changed about the method" section in each `index.md` — **that's where the judgement lives.**

---

## One rule

If a gate doesn't pass, don't move to the next stage, and don't pretend it did. If a fact can't be verified, mark it, don't invent it.

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## Translations

| Language | File |
|---|---|
| English | `README.md` *(source of truth)* |
| 中文 | [`README.zh-CN.md`](README.zh-CN.md) |
| 日本語 | [`README.ja.md`](README.ja.md) |
| 한국어 | [`README.ko.md`](README.ko.md) |
| Français | [`README.fr.md`](README.fr.md) |
| Deutsch | [`README.de.md`](README.de.md) |
| Español | [`README.es.md`](README.es.md) |

Translations are maintained by hand and checked by `tools/check_i18n.py` (same sync tag, same section count, all 7 links present). If a translation falls behind, the checker says so — it won't fail silently.

**`SKILL.md` is written in Chinese.** Agents parse it fine; a full English duplicate would double the maintenance for no reader benefit. If you want an English SKILL.md, open an issue — it's a deliberate omission, not an oversight.
