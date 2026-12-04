#!/usr/bin/env bash
# 打包公开发布版：排除本地私有、改名、grep 私有路径。
# 用法: bash tools/pack_public.sh [输出目录，默认 dist]
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$SRC/dist}"
PKG="$OUT/nodifi"

echo "源: $SRC"

# 0) 多语种同步闸门（在源目录上跑，7 份都要在）
if [ -f "$SRC/tools/check_i18n.py" ]; then
  python3 "$SRC/tools/check_i18n.py" "$SRC" | tail -2
  python3 "$SRC/tools/check_i18n.py" "$SRC" >/dev/null || { echo "✘ 多语种不同步，中止打包"; exit 1; }
fi
echo "出: $PKG"
rm -rf "$PKG"
mkdir -p "$PKG"

# 1) 只拷发布需要的
cp "$SRC/SKILL.md" "$SRC"/README*.md "$SRC/LICENSE" "$SRC/CHANGELOG.md" "$SRC/test-prompts.json" "$PKG/"
mkdir -p "$PKG/references" "$PKG/tools" "$PKG/templates"
cp -R "$SRC/examples" "$PKG/examples"
for f in "$SRC"/references/*.md; do
  base="$(basename "$f")"
  [ "$base" = "local.md" ] && { echo "跳过私有: references/$base"; continue; }
  cp "$f" "$PKG/references/"
done
cp "$SRC"/tools/*.py "$SRC"/tools/*.sh "$PKG/tools/"
cp "$SRC"/templates/*.html "$PKG/templates/"
chmod +x "$PKG/tools/"*.sh "$PKG/tools/"*.py 2>/dev/null || true

# 2) 改名：skill name 去掉冗余的 -skill 后缀（仓库名可以仍叫 nodifi-skill）
if sed --version >/dev/null 2>&1; then
  sed -i 's/^name: nodifi-skill$/name: nodifi/' "$PKG/SKILL.md"
else
  sed -i '' 's/^name: nodifi-skill$/name: nodifi/' "$PKG/SKILL.md"
fi

# 3) 私有闸门：命中就失败，不靠自觉
#    3a 私有路径与身份：全包零容忍（templates 也不例外）
PRIVATE='03-KNOWLEDGE|XYM-Brain|_卡片|ifai_macpro|小羽毛|留白空间|Obsidian/'
# 自我扫描脚本里的模式串会命中自己，排除它们（它们是唯一含私有串的工具文件）
if grep -rInE "$PRIVATE" "$PKG" --exclude=pack_public.sh --exclude=check_i18n.py 2>/dev/null ; then
  echo
  echo "✘ 私有路径/身份泄漏，已中止。"
  exit 1
fi
#    3b 我的复盘主题名：只允许出现在 templates/ 与 examples/（那两处就是公开发布过的案例）
TOPICS='学习-数学假设的保质期|学习-黎曼猜想与机器证明'
if grep -rInE "$TOPICS" "$PKG" --exclude-dir=templates --exclude-dir=examples --exclude=pack_public.sh --exclude=check_i18n.py --exclude="README*.md" 2>/dev/null ; then
  echo
  echo "✘ 我的复盘主题名出现在 templates/ 与 examples/ 之外，已中止。"
  exit 1
fi
#    3c templates/ 里的示例必须自带「这是示例」说明
for f in "$PKG"/templates/*.html; do
  grep -q "示例" "$f" || { echo "✘ $(basename "$f") 缺「示例」说明头"; exit 1; }
done

# 4) 结构自检
fail=0
for need in SKILL.md README.md README.zh-CN.md README.ja.md README.ko.md README.fr.md README.de.md README.es.md LICENSE CHANGELOG.md references/adaptive.md references/prompts.md \
            references/build-notes.md tools/adapt.py tools/verify_artifacts.py \
            templates/01-animation.html templates/04-quiz.html test-prompts.json \
            examples/README.md examples/case-1-science-hypotheses/index.md examples/case-2-riemann/index.md; do
  [ -e "$PKG/$need" ] || { echo "✘ 缺 $need"; fail=1; }
done
[ -e "$PKG/references/local.md" ] && { echo "✘ 私有文件被拷进去了"; fail=1; }
[ -e "$PKG/runs" ] && { echo "✘ runs/ 不该进发布包"; fail=1; }
grep -q '^name: nodifi$' "$PKG/SKILL.md" || { echo "✘ 改名失败"; fail=1; }
[ $fail -eq 0 ] || exit 1

# 5) 归档
( cd "$OUT" && tar -czf nodifi.tar.gz nodifi && \
  (command -v shasum >/dev/null && shasum -a 256 nodifi.tar.gz > nodifi.tar.gz.sha256 || true) )

echo
echo "✔ 打包完成"
du -sh "$PKG" "$OUT/nodifi.tar.gz" 2>/dev/null || true
echo
echo "发布前最后两项（脚本查不了）:"
echo "  1. 手点一遍 templates/04-quiz.html 的巡宫，确认不是空壳"
echo "  2. 用 SKILL.md 真跑一个陌生主题，再跑 verify_artifacts.py"
