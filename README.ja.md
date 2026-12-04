<sub>🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a> · <b>日本語</b> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a></sub>

<!-- sync: v0.5.0 -->

<div align="center">

# nodifi

### 難しいテーマを、検証できる 5 つの成果物に分解する

> 説明を「きれいにする」道具ではありません。*「わかったつもり」*を*「ゲートを通った」*に変える道具です。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![stages](https://img.shields.io/badge/stages-5-brightgreen)
![self-check](https://img.shields.io/badge/self--check-18%20assertions-blue)
![langs](https://img.shields.io/badge/languages-7-orange)

どんな難解なテーマも**検証可能な** 5 つの成果物に分解し、さらに「自分自身が嘘をついていないか」を検査するコマンドを同梱した agent skill です。

```bash
# SKILL.md + references/ + tools/ + templates/ を skills ディレクトリに置く
python3 tools/adapt.py --name "your topic" --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2
```

</div>

---

## まずは完成品を

プロモーション映像ではありません。同じアニメーションエンジンで、異なる 2 つのテーマを各 121 秒。**画像をクリックすれば本編が再生され、リンクからは段階ごとの解説に飛べます。**

| [ケース 1 · 2 つの科学仮説](examples/case-1-science-hypotheses/walkthrough.md) | [ケース 2 · リーマン予想](examples/case-2-riemann/walkthrough.md) |
|---|---|
| [![ケース 1 のアニメーション](examples/case-1-science-hypotheses/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) | [![ケース 2 のアニメーション](examples/case-2-riemann/media/home.gif)](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) |
| 不変部分空間の反例 ＋ 耐量子暗号への移行 | リーマン予想 ＋ コメント 0 行、1737 万行の証明 |
| **どこが難しかったか**：この 2 つをなぜ並べるのか | **どこが難しかったか**：著者自身が説明できないと言っている |
| [本編 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-1-animation.mp4) · [段階解説](examples/case-1-science-hypotheses/walkthrough.md) | [本編 2:01](https://github.com/iFAi903/nodifi-skill/releases/latest/download/case-2-animation.mp4) · [段階解説](examples/case-2-riemann/walkthrough.md) |

> **なぜ事例を最初に置くのか**: 方法がどれほど良くても、まず成果物を見なければ価値は判断できません。

---

## どんなときに使うか

- 5000 字の記事を読み終え、タブを閉じた瞬間に「何の話だったか」言えなくなる。
- 会議でうなずいたのに、席に戻ると何を聞くべきかわからない。
- 新しい分野を学びたいが、ブックマークには「必読」が 40 件たまっている。
- 自分でも完全には掴んでいないことを、他人に説明しなければならない。

使わなくていい場面：用語を 1 つ調べる、ライブラリを入れる、手を動かして作る。そういうのはそのままやってください。5 段階は回さない。

---

## 何を届けるか

フォルダ 1 つ、成果物 5 つ：

| 段階 | 成果物 | 出口ゲート |
|---|---|---|
| ① | 2 分の単一ファイル・アニメーション（幕ごとの字幕、進行バー、抑制された 2D 幾何） | 原稿を見ずに「何か、なぜ重要か」を説明できる |
| ② | 3 段階のインタラクティブ実験（単一 HTML） | 各段階が、まず**誤った直感を失敗させる**ことでのみ先へ進める |
| ③ | 動く SVG 因果グラフ（10〜15 ノード、クリックで出典） | 各系列を順に語れ、どこが偽の因果かを指摘できる |
| ④ | 平易な早見表（ASD-STE100、比喩禁止） | 一言に圧縮でき、「自分に何の関係があるか」に答えられる |
| ⑤ | 閉本テスト（5 つの部屋、間違えた項目が次回先頭） | 正答率 80% 以上 |

さらに `index.md`：主線、方法に加えた変更、事実確認の結論、まだ足りないもの。

---

## クイックスタート

```bash
# 1. SKILL.md / references/ / tools/ / templates/ を skills ディレクトリへ

# 2. 着手前にテーマを診断する——今回の形はこれで決まる
python3 tools/adapt.py --name "your topic" \
  --clarity 1 --demo 2 --source 2 --explainable 1 --myth 1 --span 2

# 3. 走り終えたら自分を信じず、検査を回す
python3 tools/verify_artifacts.py ./learn/your-topic
```

外部依存はゼロ。必要なのは `python3`（3.8+）だけ。成果物はオフラインの単一 HTML で、ダブルクリックで開きます。

---

## なぜ「嘘をつかない」と言えるのか

他の explainer skill との最大の違いはここです：**ゲートがあり、そのゲートは機械で検査できる。**

実際の実行記録（2 テーマ、各 5 成果物）：

```
✔ PASS ① 幕数        5
✔ PASS ② 先に失敗     失敗経路あり
✔ PASS ③ 偽因果の注記  注記あり
✔ PASS ④ 比喩禁止     比喩なし
✔ PASS ⑤ 回答 3 文以内  すべて適合
---
18 PASS / 0 WARN / 0 FAIL
ゲート: 通過
```

実際に捕まえた違反：

```
✘ FAIL ④ 比喩禁止   検出 {'鍵': 1}
ゲート: 未通過——FAIL を直してから出すこと
```

④ に「比喩禁止」というルールを自分で決めておきながら、そのファイルの見出しが「早見表：2 つの鍵」でした。人間のレビュー 3 回では見つからず、スクリプトは 1 回で捕まえました。**この違反は今、スキルの「自己違反」という罠の項目として残っています。**

検査ツールは同時に、**自分では検査できない 3 項目**を人間に渡します：主張の強さ、先に失敗させる仕組みが本物か、軽い比喩。全能のふりはしません。

---

## 固定されたパイプラインではない

着手前の 6 次元診断（命題の明瞭さ／機制の実演可能性／一次資料の有無／原著者自身が説明できるか／誤情報の密度／時間跨度）が、今回の形を決めます。同じスキル、2 つのテーマ、2 つの形：

|  | テーマ A | テーマ B |
|---|---|---|
| 診断 | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| ④ | 「訂正」節を追加 | 「**限界**」＋「訂正」を追加 |
| ⑤ | 4 部屋 16 問 | **5 部屋 20 問**（「限界」の部屋が増える） |

`e0` は「原著者自身が説明できないと言っている」という意味です。そういうテーマで ④ に明確な線引きをせず、⑤ に専用の問いを置かないのは、著者に代わって「わかった」と主張するのと同じです。**これがこのスキルで最も価値のある判断であり、テンプレートではなくパラメータが決めています。**

---

## 書き換えることを前提にしている

デフォルト値は重要ではありません。5 段階はゲートを守るためのもので、それ以外はすべて調整できます：

- **診断を変える**：`tools/adapt.py` の `DIM` は 6 行の辞書です。次元を足し、基準を変えてください。
- **ゲートを変える**：80% が緩いと思うなら変える。**ただし `tools/verify_artifacts.py` も同時に変える**——文書にしかないルールはスローガンです。
- **ローカル規約を足す**：`references/local.md` を作り、出力先・ノート規約・納品の好みを書く。スキルは読み、検査ツールは触らず、パッケージング時には除外されます。
- **エンジンを差し替える**：`templates/` の 4 つの HTML エンジンは出発点であって上限ではありません。自前のビジュアル体系でも Remotion でも markdown でも、18 項目を通れば構いません。
- **1 段階だけ回す**：「nodifi の第 3 段階でこの年表を作って」も成立します。パイプラインを飛ばすのは自由、ゲートを飛ばすのは不可。

実行のたびに `runs/ledger.md` へ 1 行。**変えられないスキルは 2 回使うと迂回されます。変えられて、変更の記録が残るスキルだけが、使う人と一緒に育ちます。**

---

## 他の explainer skill との違い

| | 多くの explainer skill | nodifi |
|---|---|---|
| 成果物 | きれいな HTML 1 枚／動画 1 本 | 5 つ、それぞれに出口基準あり |
| 検証 | なし | 18 項目の構造検査 ＋ 人間必須 3 項目 |
| 難易度の調整 | 読み手に合わせた語調 | **テーマの性質**に合わせた形 |
| 失敗 | 静か（全部それらしく見える） | 鳴る（FAIL、非ゼロ終了） |
| 定着 | たいてい無い | 閉本テスト、間違えた項目が先頭 |

---

## 安全性

- ネットワーク不要、外部 API 不要、アップロードなし。成果物はローカルの HTML。
- 検査ツールは読み取り専用。書き込みも削除もしません。
- `tools/pack_public.sh` はパッケージ時に私有パスを grep し、一致すれば非ゼロで終了します。自己申告ではなくゲートに任せてください。
- あなたの代わりに何も送信しません。公開・push・デプロイには常に明示的な許可が必要です。

---

## ファイル構成

```
SKILL.md                 主フロー：主線 → 診断 → 5 段階 → 確認 → 検証 → 納品 → 振り返り
references/
  adaptive.md            6 次元診断の基準、段階ごとの調整、自己修正の 3 問、レッドライン
  prompts.md             5 つのプロンプト（削ってはいけない制約文つき）
  build-notes.md         エンジン実装とデバッグのメモ
  local.md               （任意・私有・配布対象外）あなたの出力先と規約
tools/
  adapt.py               テーマ診断 → 今回の形
  verify_artifacts.py    成果物 18 項目の検査 ＋ 人間必須 3 項目
  pack_public.sh         公開パッケージ生成（私有を除外、改名、grep）
  check_i18n.py          7 つの README の同期検査
templates/
  01-animation.html      ① エンジン（Canvas タイムライン）
  02-interactive.html    ② エンジン（状態機械 ＋ 2 枚のキャンバス）
  03-graph.html          ③ エンジン（SVG ノードグラフ ＋ ドロワー）
  04-quiz.html           ⑤ エンジン（部屋 ＋ 閉本ツアー）
examples/                実例 2 件：段階解説 ＋ 判断過程 ＋ ④ の成果物 ＋ 素材
runs/ledger.md           実行台帳（ローカル、配布対象外）
test-prompts.json        回帰テスト
```

---

## 2 つの実例、1 つのスキル

| | ケース 1 | ケース 2 |
|---|---|---|
| テーマ | 2 つの科学仮説 | リーマン予想と機械証明 |
| 難所 | 2 つをなぜ並べるのか | 著者自身が説明できない |
| 診断 | `c1 d2 s1 e1 m1 sp2` | `c1 d2 s2 e0 m2 sp2` |
| 形 | 2 レーン（理論／工学） | 2 レーン（推論／検証）＋ 限界節 ＋ 限界部屋 |
| 検査 | 18 PASS / 0 FAIL | 18 PASS / 0 FAIL |

各ケースに `walkthrough.md` があります：5 段階を順に分解し、各段階にフレーム画像と因果グラフ、出口基準を添えています。

各 `index.md` の「方法に加えた変更」を読み比べてください——**判断力はそこにあります。**

---

## たった一つのルール

出口ゲートを通らないなら、次の段階へ進まない。通ったふりもしない。事実が確認できなければ、印を付ける。捏造しない。

---

<!-- AUTHOR-PROFILE-START
待填：作者简介（等文案确定后，7 份 README 一次性同步，保持章节数一致）。
建议结构：
  一句话身份（你是谁 / 在做什么）
  一句话动机（为什么写这个技能）
  两个链接（公众号 / GitHub）
AUTHOR-PROFILE-END -->

## 翻訳

| 言語 | ファイル |
|---|---|
| English | [`README.md`](README.md) *(原本)* |
| 中文 | [`README.zh-CN.md`](README.zh-CN.md) |
| 日本語 | `README.ja.md` |
| 한국어 | [`README.ko.md`](README.ko.md) |
| Français | [`README.fr.md`](README.fr.md) |
| Deutsch | [`README.de.md`](README.de.md) |
| Español | [`README.es.md`](README.es.md) |

翻訳は手作業で維持し、`tools/check_i18n.py` が検査します（同期タグ、節の数、7 つのリンク）。原本に遅れている翻訳は報告されます。黙って壊れることはありません。

**`SKILL.md` は中国語です。** agent は問題なく読めますし、英語の複製を作ると保守コストが倍になるだけで、読者は増えません。英語版が必要なら issue を立ててください——意図的な省略で、抜けではありません。
