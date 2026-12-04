<sub>🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <b>Français</b> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi

### Comprendre n'importe quel sujet — et le prouver

> Pas des explications « plus jolies ». Il transforme *« je crois avoir compris »* en *« j'ai passé la porte »*.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

Un skill d'agent qui découpe n'importe quel sujet difficile en cinq livrables **vérifiables** — et qui embarque une commande chargée de détecter s'il vous raconte des histoires.

```bash
# placez SKILL.md + references/ + tools/ + templates/ dans votre répertoire de skills
python3 tools/adapt.py --name "votre sujet" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## Voyez d'abord le résultat

Ce ne sont pas des bandes-annonces. Le même moteur d'animation, deux sujets différents, 121 secondes chacun. **Cliquez sur une image pour voir la vidéo complète ; cliquez sur un lien pour l'analyse étape par étape.**

| [Cas 1 · Deux hypothèses scientifiques](examples/case-1-science-hypotheses/walkthrough.md) | [Cas 2 · L'hypothèse de Riemann](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![Animation du cas 1](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![Animation du cas 2](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| Contre-exemple d'invariant de sous-espace + migration post-quantique | L'hypothèse de Riemann + une preuve de 17 millions de lignes, sans un seul commentaire |
| **Là où c'était dur** : pourquoi ces deux sujets vont ensemble | **Là où c'était dur** : l'auteur lui-même dit ne pas savoir l'expliquer |
| [Vidéo complète 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [Analyse](examples/case-1-science-hypotheses/walkthrough.md) | [Vidéo complète 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [Analyse](examples/case-2-riemann/walkthrough.md) |

> **Pourquoi les cas passent en premier** : aussi bonne soit la méthode, il faut voir le résultat avant d'y croire.

---

## Quand en avez-vous besoin

- Vous finissez un article de 5 000 mots, vous fermez l'onglet, et vous ne savez pas dire de quoi il parlait.
- Vous acquiescez en réunion, puis de retour à votre bureau vous ignorez quoi demander.
- Vous voulez apprendre un nouveau domaine, mais vos favoris comptent déjà 40 « lectures indispensables ».
- Vous devez expliquer à quelqu'un quelque chose que vous ne maîtrisez pas vous-même.

Quand ce n'est pas utile : chercher une définition, installer une bibliothèque, construire quelque chose. Faites-le directement — ne lancez pas cinq étapes.

---

## Ce qu'il livre

Un dossier, cinq livrables :

| Étape | Livrable | Porte de sortie |
|---|---|---|
| ① | Animation de 2 minutes en fichier unique (sous-titres par acte, barre de progression, géométrie 2D sobre) | Pouvoir expliquer « ce que c'est, pourquoi c'est important » sans notes |
| ② | Expérience interactive en trois niveaux (HTML unique) | Chaque niveau doit d'abord faire **échouer une intuition fausse** avant de laisser passer |
| ③ | Graphe causal SVG animé (10–15 nœuds, sources au clic) | Pouvoir raconter chaque fil dans l'ordre et nommer la fausse causalité |
| ④ | Fiche synthèse en langage clair (ASD-STE100, métaphores interdites) | Pouvoir la réduire à une phrase et répondre à « qu'est-ce que ça change pour moi » |
| ⑤ | Quiz à livre fermé (5 salles, les ratés reviennent en premier) | Score ≥80 % |

Plus `index.md` : la thèse, ce que j'ai changé à la méthode, les conclusions de vérification, ce qui manque encore.

---

## Démarrage rapide

```bash
# 1. copiez SKILL.md, references/, tools/, templates/ dans votre répertoire de skills

# 2. sondez d'abord le sujet — c'est ce qui décide de la forme de cette exécution
python3 tools/adapt.py --name "votre sujet" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. après l'exécution, ne vous faites pas confiance — lancez le contrôle
python3 tools/verify_artifacts.py ./learn/votre-sujet
```

Zéro dépendance tierce ; `python3` (3.8+) suffit. Les livrables sont des HTML hors-ligne en fichier unique — double-clic pour ouvrir, aucun réseau.

---

## Pourquoi vous pouvez lui faire confiance

C'est ce qui le distingue de tous les autres skills d'explication : **il a des portes, et ces portes sont vérifiables par machine.**

Exécution réelle, deux sujets, cinq livrables chacun :

```
✔ PASS ① actes         5
✔ PASS ② échec d'abord chemins d'échec présents
✔ PASS ③ fausse causalité étiquetée
✔ PASS ④ sans métaphore aucune trouvée
✔ PASS ⑤ réponses ≤3 phrases
---
18 PASS / 0 WARN / 0 FAIL
porte : franchie
```

Ce qu'il a attrapé sur lui-même (réel) :

```
✘ FAIL ④ sans métaphore  trouvé {'cadenas': 1}
porte : non franchie — corrigez les FAIL avant de livrer
```

L'auteur avait fixé la règle « pas de métaphores à l'étape ④ » — puis intitulé ce même fichier « fiche synthèse : les deux cadenas ». Trois relectures humaines ne l'ont pas vu. Le script l'a trouvé du premier coup. **Cette violation est désormais une entrée permanente du tableau des pièges : « auto-violation ».**

Le vérificateur affiche aussi trois choses qu'il **ne peut pas** contrôler, à faire passer par un humain : la force des affirmations, si l'échec-d'abord est réel, les métaphores légères. Il ne prétend pas être complet.

---

## Ce n'est pas un pipeline figé

Avant chaque exécution, une sonde à six dimensions (clarté / démontrabilité / accès aux sources primaires / l'auteur lui-même peut-il l'expliquer / densité de désinformation / étendue temporelle) redessine les étapes. Même skill, deux sujets, deux formes :

|  | Sujet A | Sujet B |
|---|---|---|
| Sonde | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Étape ④ | ajoute une section « corrections » | ajoute « **limites** » + « corrections » |
| Étape ⑤ | 4 salles, 16 questions | **5 salles, 20 questions** (+ une salle « limites ») |

`e0` signifie *l'auteur lui-même dit ne pas savoir l'expliquer*. Pour un tel sujet, ne pas tracer de frontière explicite en ④ et ne pas poser de question dédiée en ⑤ reviendrait à revendiquer la compréhension à la place de l'auteur. **C'est le jugement le plus précieux de ce skill, et il est piloté par des paramètres, pas par des modèles.**

---

## Il est fait pour être modifié

Les valeurs par défaut n'ont pas d'importance. Les cinq étapes protègent les portes ; tout le reste est réglable, et le réglage est encouragé :

- **Changez la sonde** : `DIM` dans `tools/adapt.py` est un dictionnaire de six lignes. Ajoutez une dimension, changez un seuil.
- **Changez la porte** : 80 % vous semble trop laxiste ? Changez-le — **et changez aussi `tools/verify_artifacts.py`**. Une règle qui ne vit que dans la prose est un slogan.
- **Ajoutez vos conventions** : créez `references/local.md` avec vos chemins, votre système de notes, vos préférences de livraison. Le skill le lit ; le vérificateur l'ignore ; l'empaqueteur l'exclut.
- **Remplacez les moteurs** : les quatre moteurs HTML de `templates/` sont un point de départ, pas un plafond. Apportez votre système visuel, Remotion, ou du markdown simple — tant que les livrables passent les 18 contrôles.
- **Lancez une seule étape** : « utilise l'étape 3 de nodifi sur cette chronologie » est valide. Sauter le pipeline est permis ; sauter la porte ne l'est pas.

Consignez chaque exécution dans `runs/ledger.md`. **Un skill que personne ne peut modifier est contourné au bout de deux usages ; un skill modifiable, avec la trace de ce qui a changé, grandit avec la personne qui l'utilise.**

---

## En quoi il diffère

| | La plupart des skills d'explication | nodifi |
|---|---|---|
| Livrable | une jolie page HTML / une vidéo | cinq livrables, chacun avec un standard de sortie |
| Vérification | aucune | 18 contrôles structurels + 3 items humains obligatoires |
| La difficulté s'adapte | au ton du public | aux **propriétés du sujet** |
| Échec | silencieux (tout a l'air correct) | bruyant (FAIL, code de sortie non nul) |
| Rétention | généralement absente | quiz à livre fermé, ratés en premier |

---

## Sécurité

- Aucun réseau, aucune API externe, aucun envoi. Les livrables sont du HTML local.
- Le vérificateur est en lecture seule. Il n'écrit ni ne supprime jamais.
- `tools/pack_public.sh` cherche les chemins privés à l'empaquetage et sort en erreur s'il en trouve — faites confiance à la porte, pas à l'auteur.
- Il n'envoie jamais rien à votre place. Publier, pousser, déployer exigent toujours votre accord explicite.

---

## Structure des fichiers

```
SKILL.md                 flux principal : thèse → sonde → cinq étapes → contrôles → livraison → rétro
references/
  adaptive.md            grille de sonde, réglages par étape, questions d'auto-correction, lignes rouges
  prompts.md             les cinq prompts (avec les contraintes à ne pas supprimer)
  build-notes.md         implémentation des moteurs et notes de débogage
  local.md               (optionnel, privé, jamais livré) vos chemins et conventions
tools/
  adapt.py               sonde du sujet → forme de cette exécution
  verify_artifacts.py    18 contrôles + 3 items humains obligatoires
  pack_public.sh         construit le paquet de release (exclut le privé, renomme, grep)
  check_i18n.py          vérifie que les 7 README restent synchronisés
templates/
  01-animation.html      moteur de l'étape ① (timeline canvas)
  02-interactive.html    moteur de l'étape ② (machine à états + double canvas)
  03-graph.html          moteur de l'étape ③ (graphe SVG + tiroir)
  04-quiz.html           moteur de l'étape ⑤ (salles + visite à livre fermé)
examples/                deux exécutions réelles : analyse + raisonnement + sortie ④ + médias
runs/ledger.md           journal d'exécution (local, jamais livré)
test-prompts.json        cas de régression
```

---

## Deux exécutions, un seul skill

| | Cas 1 | Cas 2 |
|---|---|---|
| Sujet | Deux hypothèses scientifiques | L'hypothèse de Riemann et la preuve machine |
| Difficulté | Pourquoi ces deux sujets vont ensemble | L'auteur lui-même ne sait pas l'expliquer |
| Sonde | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| Forme | deux couloirs (théorie / ingénierie) | deux couloirs (dérivation / vérification) + section limites + salle limites |
| Contrôle | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

Chaque cas a un `walkthrough.md` : une analyse étape par étape avec images, le graphe causal, et le standard de sortie de chaque étape.

Lisez la section « ce que j'ai changé à la méthode » de chaque `index.md` — **c'est là que vit le jugement.**

---

## Une seule règle

Si une porte n'est pas franchie, on ne passe pas à l'étape suivante, et on ne fait pas semblant. Si un fait n'est pas vérifiable, on le signale, on ne l'invente pas.

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## Traductions

| Langue | Fichier |
|---|---|
| English | [`README.md`](README.md) *(source de vérité)* |
| 中文 | [`README.zh-CN.md`](README.zh-CN.md) |
| 日本語 | [`README.ja.md`](README.ja.md) |
| 한국어 | [`README.ko.md`](README.ko.md) |
| Français | `README.fr.md` |
| Deutsch | [`README.de.md`](README.de.md) |
| Español | [`README.es.md`](README.es.md) |

Les traductions sont maintenues à la main et contrôlées par `tools/check_i18n.py` (même étiquette de synchronisation, même nombre de sections, les 7 liens présents). Si une traduction prend du retard, le vérificateur le dit — il n'échoue pas en silence.

**`SKILL.md` est en chinois.** Les agents le lisent sans problème ; un doublon anglais doublerait la maintenance sans gagner un lecteur. Si vous voulez un SKILL.md anglais, ouvrez une issue — c'est une omission délibérée, pas un oubli.
