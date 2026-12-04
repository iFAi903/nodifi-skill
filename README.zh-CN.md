<sub>🌐 <a href="README.md">English</a> · <b>中文</b> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi · 搞懂一切

### 把一个艰深主题拆成五份可检验的产物，并证明给自己看

> 不讲得更好看，只负责把「我看懂了」变成「我过得了闸门」。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

一个 agent skill：把任何艰深主题拆成五份**可检验**的产物，并自带一条命令检查它有没有糊弄你。

```bash
# 把 SKILL.md + references/ + tools/ + templates/ 放进你的 skills 目录
python3 tools/adapt.py --name "你的主题" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## 先看两段成品

这不是宣传片。同一套动画引擎，两个不同主题，各跑 121 秒。**点图看完整视频，点链接看逐步拆解。**

| [案例 1 · 两个科学假设](examples/case-1-science-hypotheses/walkthrough.md) | [案例 2 · 黎曼猜想与机器证明](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![案例 1 动画：两把锁](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![案例 2 动画：误差、多重性、塔](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| 不变子空间反例 ＋ 后量子密码迁移 | 黎曼猜想 ＋ 1737 万行零注释的证明 |
| **这轮难在哪**：两个主题凭什么放在一起 | **这轮难在哪**：作者自己都说讲不清 |
| [完整视频 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [逐步解析](examples/case-1-science-hypotheses/walkthrough.md) | [完整视频 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [逐步解析](examples/case-2-riemann/walkthrough.md) |

> **为什么把案例放在最前面**：方法讲得再好，你也得先看见它做出来的东西值不值。

---

## 你什么时候需要它

- 你看完一篇 5000 字的文章，合上页面，说不清它到底讲了什么。
- 你在会议上点头，回到工位发现不知道该问什么。
- 你想学一个新领域，但收藏夹已经堆了 40 篇「必读」。
- 你需要向别人解释一件你自己也没完全掌握的事。

不需要它的时候：查一个名词定义、装一个库、动手做项目——那些直接做，别跑五段。

---

## 它会交付什么

一个文件夹，五件东西：

| 段 | 产物 | 出口闸门 |
|---|---|---|
| ① | 2 分钟单文件动画（分幕字幕、进度条、克制 2D 几何） | 不看稿能说清「它是什么、为什么重要」 |
| ② | 三关交互实验（单文件 HTML） | 每关都先让一个**错误直觉失败**才允许通关 |
| ③ | 可动 SVG 因果链（10–15 节点，点开有出处） | 能按顺序讲出各路推演，并指出哪里是假因果 |
| ④ | 极简速查（ASD-STE100，禁比喻） | 能一句话讲透，并回答「跟我有什么关系」 |
| ⑤ | 闭卷自测（5 间房，忘过的下次排最前） | 答出 ≥80% |

外加 `index.md`：主线、我对方法的改动、事实核对结论、还差的那一步。

---

## 快速开始

```bash
# 1. 把 SKILL.md / references/ / tools/ / templates/ 放进你的 skills 目录

# 2. 开工前先做主题体检——它决定这一轮怎么变形
python3 tools/adapt.py --name "你的主题" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. 跑完，别信自己，跑校验
python3 tools/verify_artifacts.py ./learn/你的主题
```

零第三方依赖，只要 `python3`（3.8+）。产物是离线单文件 HTML，双击就开，不联网。

---

## 它凭什么说自己没糊弄你

这是它跟别的 explainer skill 最大的区别：**它有闸门，而且闸门可以被机器检查。**

真实运行记录（两个主题，各 5 份产物）：

```
✔ PASS ① 幕数        5 幕
✔ PASS ② 先错后对     有失败路径
✔ PASS ③ 假因果标注    已标注
✔ PASS ④ 禁比喻       无比喻词
✔ PASS ⑤ 答案≤3句     全部合规
---
18 PASS / 0 WARN / 0 FAIL
闸门: 通过
```

它抓到过什么（真实案例）：

```
✘ FAIL ④ 禁比喻   命中 {'锁': 1}
闸门: 未通过——先把 FAIL 修掉再交付
```

那是作者自己给 ④ 定的规矩「禁比喻」，结果标题写了「极简速查：两把锁」。人眼审三遍没发现，脚本一次抓到。**这条被写进了技能的「自证违规」陷阱表。**

校验器还会打印三条**它查不到、必须人过**的项目：命题强度、先错后对是不是真的、轻比喻。它不假装全能。

---

## 它不是一条固定流水线

开工前的六维体检（命题清晰度 / 机制可演示性 / 一手可及性 / 作者可解释性 / 流传错误密度 / 时间跨度）决定这一轮怎么变形。同一套技能，两种主题跑出两种形态：

|  | 主题 A | 主题 B |
|---|---|---|
| 体检 | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| ④ | 加「纠错」节 | 加「**边界**」+「纠错」 |
| ⑤ | 4 间房 16 题 | **5 间房 20 题**（多一间「边界房」） |

`e0` 的意思是「原始作者自己都说讲不清」。这种主题如果不在 ④ 里明确划界、在 ⑤ 里单设一问，就等于替原作者宣称他懂了。**这是技能里最值钱的判断，它由参数驱动，不由模板驱动。**

---

## 它鼓励你改它

默认值不重要。五段结构保住闸门，其余全是可调项：

- **改体检维度**：`tools/adapt.py` 里的 `DIM` 就是六行字典。
- **改闸门阈值**：觉得 80% 太松就改，**同时改 `tools/verify_artifacts.py`**——规矩只写在文档里就是口号。
- **加本地约定**：新建 `references/local.md`，写你的落点、你的笔记制度、你的交付偏好。技能会读它，校验器不碰它，打包时会排除它。
- **换引擎**：`templates/` 里四个 HTML 引擎是起点，不是终点。换成你自己的视觉系统、Remotion、甚至纯 markdown 都行——只要产物还过得了 18 项。
- **只跑一段也行**：「用 nodifi 的第 3 步做这条时间线」。

改完把这一轮记进 `runs/ledger.md`。**一个不能改的技能，用两次就会被绕过；一个能被改、且改动有记录可查的技能，才会跟着用它的人一起长。**

---

## 它和同类有什么不同

| | 大多数 explainer skill | nodifi |
|---|---|---|
| 产物 | 一页好看的 HTML / 一条视频 | 五份，且每份有出口标准 |
| 验证 | 无 | 18 项结构对账 + 3 项人工必查 |
| 难度分级 | 按受众调语气 | 按**主题属性**改形态 |
| 失败 | 静默（看起来都对） | 会响（FAIL 有 exit code） |
| 留存 | 通常没有 | 检索式自测，忘题优先 |

---

## 安全边界

- 不联网、不调用外部 API、不上传任何东西。产物是本机 HTML。
- 校验器只读，不写、不删。
- `tools/pack_public.sh` 打包时会 grep 私有路径，命中就失败退出——不靠自觉。
- 不替你发任何东西。发布、推送、部署永远需要你明确说。

---

## 文件结构

```
SKILL.md                 主流程：主线 → 体检 → 五段 → 核查 → 验证 → 交付 → 复盘
references/
  adaptive.md            六维体检口径、段内旋钮、自纠正三问、红线
  prompts.md             五段提示语（含必留的约束句）
  build-notes.md         引擎实现与调试技巧
  local.md               （可选，本地私有，不随发布）你的落点与制度
tools/
  adapt.py               主题体检 → 本轮形态
  verify_artifacts.py    18 项产物对账 + 人工必查三项
  pack_public.sh         打包发布版（排除私有、改名、grep 私有路径）
  check_i18n.py          校验 7 份 README 是否同步
templates/
  01-animation.html      ① 引擎（Canvas 时间轴）
  02-interactive.html    ② 引擎（状态机 + 双画布）
  03-graph.html          ③ 引擎（SVG 节点图 + 抽屉）
  04-quiz.html           ⑤ 引擎（房间 + 闭卷巡宫）
examples/                两个真实案例：逐步解析 + 判断过程 + ④成品 + 配图
runs/ledger.md           运行台账（本地，不随发布）
test-prompts.json        回归用例
```

---

## 案例：两种形态，同一套技能

| | 案例 1 | 案例 2 |
|---|---|---|
| 主题 | 两个科学假设 | 黎曼猜想与机器证明 |
| 难点 | 两个主题凭什么放在一起 | 作者自己都说讲不清 |
| 体检 | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| 形态差异 | 双泳道（理论/工程） | 双泳道（推演/验收）+ 边界节 + 边界房 |
| 校验 | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

每例都有 `walkthrough.md`：按五个阶段逐步拆解，每段配截帧与因果图，写明出口标准。

建议对照读 `index.md` 里的「我对方法的改动」——**那一段才是这套东西的判断力所在。**

---

## 一条底线

出口闸门过不了，不进入下一段，也不假装过了。事实核不到，标出来，不编。

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## 翻译

| 语言 | 文件 |
|---|---|
| English | [`README.md`](README.md) *(源文件)* |
| 中文 | `README.zh-CN.md` |
| 日本語 | [`README.ja.md`](README.ja.md) |
| 한국어 | [`README.ko.md`](README.ko.md) |
| Français | [`README.fr.md`](README.fr.md) |
| Deutsch | [`README.de.md`](README.de.md) |
| Español | [`README.es.md`](README.es.md) |

译文手工维护，由 `tools/check_i18n.py` 检查（同步标记一致、章节数一致、7 个链接齐全）。译文落后于源文件时，检查器会报出来，不会静默失效。

**`SKILL.md` 用中文写。** Agent 读得懂；再做一份英文副本只会让维护成本翻倍，读者并不会因此多一个。需要英文 SKILL.md 请开 issue——这是刻意的取舍，不是遗漏。
