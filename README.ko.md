<sub>🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi

### 어려운 주제를 검증 가능한 다섯 개의 결과물로 쪼갭니다

> 설명을 "더 예쁘게" 만드는 도구가 아닙니다. *"알 것 같다"* 를 *"게이트를 통과했다"* 로 바꾸는 도구입니다.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

어떤 어려운 주제든 **검증 가능한** 다섯 개의 결과물로 분해하고, "스스로 거짓말하고 있지 않은지" 검사하는 명령까지 함께 넣은 agent skill 입니다.

```bash
# SKILL.md + references/ + tools/ + templates/ 를 skills 디렉터리에 넣으세요
python3 tools/adapt.py --name "your topic" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## 먼저 결과물을 보세요

홍보 영상이 아닙니다. 같은 애니메이션 엔진으로 서로 다른 두 주제를 각각 121초. **이미지를 누르면 본편이 재생되고, 링크로는 단계별 해설로 갑니다.**

| [사례 1 · 두 개의 과학 가설](examples/case-1-science-hypotheses/walkthrough.md) | [사례 2 · 리만 가설](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![사례 1 애니메이션](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![사례 2 애니메이션](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| 불변 부분공간 반례 ＋ 양자내성암호 전환 | 리만 가설 ＋ 주석 0줄, 1737만 줄의 증명 |
| **어디가 어려웠나**: 이 둘을 왜 나란히 두는가 | **어디가 어려웠나**: 저자 본인도 설명이 안 된다고 말한다 |
| [본편 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [단계 해설](examples/case-1-science-hypotheses/walkthrough.md) | [본편 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [단계 해설](examples/case-2-riemann/walkthrough.md) |

> **사례를 맨 앞에 둔 이유**: 방법이 아무리 좋아도, 먼저 결과물을 봐야 값어치를 판단할 수 있습니다.

---

## 언제 필요한가

- 5,000자짜리 글을 다 읽고 탭을 닫은 순간, "무슨 얘기였는지" 말할 수 없다.
- 회의에서 고개를 끄덕였는데, 자리로 돌아오니 무엇을 물어야 할지 모르겠다.
- 새 분야를 배우고 싶은데 북마크에는 "필독"이 40개 쌓여 있다.
- 스스로도 완전히 파악하지 못한 것을 남에게 설명해야 한다.

필요 없을 때: 용어 하나 찾기, 라이브러리 설치, 직접 무언가 만들기. 그런 건 그냥 하세요. 다섯 단계는 돌리지 않습니다.

---

## 무엇을 내놓는가

폴더 하나, 결과물 다섯 개:

| 단계 | 결과물 | 출구 게이트 |
|---|---|---|
| ① | 2분짜리 단일 파일 애니메이션 (막별 자막, 진행 막대, 절제된 2D 기하) | 원고 없이 "무엇인지, 왜 중요한지" 말할 수 있다 |
| ② | 3단계 인터랙티브 실험 (단일 HTML) | 각 단계가 먼저 **틀린 직관을 실패시켜야** 통과할 수 있다 |
| ③ | 움직이는 SVG 인과 그래프 (10–15 노드, 클릭하면 출처) | 각 계열을 순서대로 설명하고, 어디가 가짜 인과인지 짚을 수 있다 |
| ④ | 평이한 요약 노트 (ASD-STE100, 비유 금지) | 한 문장으로 압축하고 "나와 무슨 관계인가"에 답할 수 있다 |
| ⑤ | 닫힌 책 테스트 (방 5개, 틀린 항목이 다음에 먼저) | 정답률 80% 이상 |

그리고 `index.md`: 주제 선, 방법에 가한 변경, 사실 확인 결론, 아직 남은 것.

---

## 빠른 시작

```bash
# 1. SKILL.md / references/ / tools/ / templates/ 를 skills 디렉터리로

# 2. 시작 전에 주제를 진단한다 — 이번 실행의 형태가 여기서 결정된다
python3 tools/adapt.py --name "your topic" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. 끝나면 자신을 믿지 말고 검사를 돌린다
python3 tools/verify_artifacts.py ./learn/your-topic
```

외부 의존성 없음. `python3`(3.8+)만 있으면 됩니다. 결과물은 오프라인 단일 HTML이라 더블클릭으로 열립니다.

---

## 왜 "거짓말하지 않는다"고 말할 수 있는가

다른 explainer skill 과의 가장 큰 차이입니다: **게이트가 있고, 그 게이트를 기계가 검사합니다.**

실제 실행 기록 (주제 2개, 각 5개 결과물):

```
✔ PASS ① 막 수        5
✔ PASS ② 먼저 실패     실패 경로 있음
✔ PASS ③ 가짜 인과 표기  표기됨
✔ PASS ④ 비유 금지     비유 없음
✔ PASS ⑤ 답 3문장 이내   전부 적합
---
18 PASS / 0 WARN / 0 FAIL
게이트: 통과
```

실제로 잡아낸 위반:

```
✘ FAIL ④ 비유 금지   발견 {'자물쇠': 1}
게이트: 미통과 — FAIL 을 고친 뒤 내보낼 것
```

④에 "비유 금지"라는 규칙을 스스로 정해 놓고, 그 파일의 제목이 "요약 노트: 두 개의 자물쇠"였습니다. 사람이 세 번 봐도 못 찾았고, 스크립트가 한 번에 잡았습니다. **이 위반은 이제 스킬의 "자기 위반" 함정 항목으로 남아 있습니다.**

검사 도구는 동시에 **자기가 검사할 수 없는 3가지**를 사람에게 넘깁니다: 주장의 강도, 먼저 실패시키는 장치가 진짜인지, 가벼운 비유. 전능한 척하지 않습니다.

---

## 고정된 파이프라인이 아니다

시작 전 6차원 진단(명제의 명료함 / 메커니즘 시연 가능성 / 1차 자료 확보 / 원저자가 설명할 수 있는지 / 오정보 밀도 / 시간跨度)이 이번 형태를 결정합니다. 같은 스킬, 두 주제, 두 형태:

|  | 주제 A | 주제 B |
|---|---|---|
| 진단 | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| ④ | "정정" 절 추가 | "**경계**" + "정정" 추가 |
| ⑤ | 방 4개 16문항 | **방 5개 20문항** ("경계" 방이 늘어남) |

`e0` 은 "원저자 본인이 설명할 수 없다고 말한다"는 뜻입니다. 그런 주제에서 ④에 명확한 경계를 긋지 않고 ⑤에 전용 질문을 두지 않는 것은, 저자를 대신해 "이해했다"고 주장하는 것과 같습니다. **이것이 이 스킬에서 가장 값진 판단이며, 템플릿이 아니라 파라미터가 결정합니다.**

---

## 고쳐 쓰는 것을 전제로 한다

기본값은 중요하지 않습니다. 다섯 단계는 게이트를 지키기 위한 것이고, 나머지는 모두 조정 가능합니다:

- **진단을 바꾼다**: `tools/adapt.py` 의 `DIM` 은 여섯 줄짜리 딕셔너리입니다. 차원을 더하고 기준을 바꾸세요.
- **게이트를 바꾼다**: 80%가 느슨하다면 바꾸세요. **단, `tools/verify_artifacts.py` 도 함께 바꿔야 합니다** — 문서에만 있는 규칙은 구호입니다.
- **로컬 규약을 더한다**: `references/local.md` 를 만들어 출력 위치, 노트 규칙, 전달 방식을 적으세요. 스킬은 읽고, 검사 도구는 건드리지 않으며, 패키징 때 제외됩니다.
- **엔진을 바꾼다**: `templates/` 의 HTML 엔진 네 개는 출발점이지 상한이 아닙니다. 자체 비주얼 시스템, Remotion, 순수 markdown 무엇이든 18개 항목을 통과하면 됩니다.
- **한 단계만 돌린다**: "nodifi 3단계로 이 연표를 만들어줘"도 성립합니다. 파이프라인을 건너뛰는 건 자유, 게이트를 건너뛰는 건 불가.

실행할 때마다 `runs/ledger.md` 에 한 줄. **바꿀 수 없는 스킬은 두 번 쓰면 우회당합니다. 바꿀 수 있고 변경 기록이 남는 스킬만이 쓰는 사람과 함께 자랍니다.**

---

## 다른 explainer skill 과의 차이

| | 대부분의 explainer skill | nodifi |
|---|---|---|
| 결과물 | 예쁜 HTML 한 장 / 영상 하나 | 다섯 개, 각각 출구 기준 있음 |
| 검증 | 없음 | 18개 구조 검사 ＋ 사람 필수 3항목 |
| 난이도 조정 | 독자에 맞춘 어조 | **주제의 성질**에 맞춘 형태 |
| 실패 | 조용함 (전부 그럴듯해 보임) | 울림 (FAIL, 0이 아닌 종료 코드) |
| 정착 | 대개 없음 | 닫힌 책 테스트, 틀린 항목 먼저 |

---

## 안전 경계

- 네트워크 없음, 외부 API 없음, 업로드 없음. 결과물은 로컬 HTML.
- 검사 도구는 읽기 전용. 쓰지도 지우지도 않습니다.
- `tools/pack_public.sh` 는 패키징 시 사설 경로를 grep 하고, 걸리면 0이 아닌 값으로 종료합니다. 자기 신고가 아니라 게이트에 맡기세요.
- 당신 대신 아무것도 보내지 않습니다. 공개·push·배포는 항상 명시적 허가가 필요합니다.

---

## 파일 구조

```
SKILL.md                 주 흐름: 주제 선 → 진단 → 다섯 단계 → 점검 → 검증 → 전달 → 회고
references/
  adaptive.md            6차원 진단 기준, 단계별 조정, 자기 수정 3문, 레드라인
  prompts.md             다섯 개 프롬프트 (지우면 안 되는 제약 문장 포함)
  build-notes.md         엔진 구현과 디버깅 메모
  local.md               (선택, 사설, 배포 제외) 당신의 출력 위치와 규약
tools/
  adapt.py               주제 진단 → 이번 형태
  verify_artifacts.py    결과물 18항목 검사 ＋ 사람 필수 3항목
  pack_public.sh         공개 패키지 생성 (사설 제외, 이름 변경, grep)
  check_i18n.py          7개 README 동기화 검사
templates/
  01-animation.html      ① 엔진 (Canvas 타임라인)
  02-interactive.html    ② 엔진 (상태 기계 ＋ 이중 캔버스)
  03-graph.html          ③ 엔진 (SVG 노드 그래프 ＋ 드로어)
  04-quiz.html           ⑤ 엔진 (방 ＋ 닫힌 책 투어)
examples/                실제 사례 2건: 단계 해설 ＋ 판단 과정 ＋ ④ 결과물 ＋ 미디어
runs/ledger.md           실행 대장 (로컬, 배포 제외)
test-prompts.json        회귀 테스트
```

---

## 두 번의 실행, 하나의 스킬

| | 사례 1 | 사례 2 |
|---|---|---|
| 주제 | 두 개의 과학 가설 | 리만 가설과 기계 증명 |
| 난점 | 둘을 왜 나란히 두는가 | 저자 본인도 설명 못 함 |
| 진단 | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| 형태 | 두 레인(이론／공학) | 두 레인(추론／검증) ＋ 경계 절 ＋ 경계 방 |
| 검사 | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

각 사례에 `walkthrough.md` 가 있습니다: 다섯 단계를 차례로 분해하고, 단계마다 프레임 이미지와 인과 그래프, 출구 기준을 붙였습니다.

각 `index.md` 의 "방법에 가한 변경"을 나란히 읽어 보세요 — **판단력은 거기에 있습니다.**

---

## 단 하나의 원칙

출구 게이트를 통과하지 못하면 다음 단계로 가지 않고, 통과한 척도 하지 않습니다. 사실이 확인되지 않으면 표시하고, 지어내지 않습니다.

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## 번역

| 언어 | 파일 |
|---|---|
| English | [`README.md`](README.md) *(원본)* |
| 中文 | [`README.zh-CN.md`](README.zh-CN.md) |
| 日本語 | [`README.ja.md`](README.ja.md) |
| 한국어 | `README.ko.md` |
| Français | [`README.fr.md`](README.fr.md) |
| Deutsch | [`README.de.md`](README.de.md) |
| Español | [`README.es.md`](README.es.md) |

번역은 손으로 유지하고 `tools/check_i18n.py` 가 검사합니다(동기 태그, 절 개수, 7개 링크). 원본보다 뒤처진 번역은 보고됩니다. 조용히 깨지지 않습니다.

**`SKILL.md` 는 중국어입니다.** agent 는 문제없이 읽고, 영어 복제본을 만들면 유지 비용만 두 배가 되며 독자는 늘지 않습니다. 영어판이 필요하면 issue 를 열어 주세요 — 의도적 생략이며 누락이 아닙니다.
