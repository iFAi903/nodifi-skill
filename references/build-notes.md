# 实现与验证笔记（单文件 HTML 四件套）

这些是实操中踩出来的，不是通用建议。按顺序照做能省掉大半返工。

## 通用骨架

- 一律**单文件 HTML**，零外部依赖（不引 CDN）。用户会直接双击打开、丢进 Obsidian 或发人。
- 深色底 `#0a1420`，文字 `#e9eff6`，灰 `#7c93a9`，强调色各段各一个（①amber ②同上 ③双色泳道 ④无 ⑤按房间分色）。
- 中文字体栈：`"PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif`。
- 画布元素内部用 1600×900 逻辑坐标，按 `devicePixelRatio` 放大，`ctx.scale(dpr,dpr)` 一次即可，之后全用逻辑坐标。
- **必须暴露一个 `window.seek(t)` 和一个 `window.__state()`**。没有这两个，自动化验证做不了，只能靠肉眼。

## ① 动画：时间轴驱动，不要用 CSS 动画串

```js
const ACTS=[{t0:0,t1:26,label:'① …'}, …];   // 幕边界
function render(t){ bg(); if(t<26) act1(t); else …; drawSubs(t); }
let t=0, playing=true, last=performance.now();
function tick(now){ const dt=Math.min(0.05,(now-last)/1000); last=now;
  if(playing){ t+=dt; if(t>=DUR){t=DUR-0.01; playing=false} }
  render(t); ui(); requestAnimationFrame(tick); }
```

- 每幕一个 `fadeWin(t,a,b)` 控制整体透明度，避免幕之间硬切。
- 幕内所有变化都写成 `seg(t, 起, 止)` 的进度，**不要写 setTimeout**——否则 seek 会失效。
- 字幕用数组 `[起, 止, 文字]`，`min(seg(t,s,s+.45), 1-seg(t,e-.45,e))` 做淡入淡出。
- 进度条分幕，每段一个 div，宽度 = 该段进度；点击按比例 `t = a.t0 + (a.t1-a.t0)*u`。
- 快捷键：空格暂停、← → 跳 5 秒。
- 支持 `#t=57` 直接跳到第 57 秒——调试和分享都用得上。

## ① 验证（没有视觉模型时也能验）

```js
// 在页面里跑：每个时间点的墨迹像素数
for(const tt of [4,12,22,30,45,49,58,72,76,86,99,108,118]){
  window.seek(tt,true);
  const d=document.getElementById('cv').getContext('2d')
    .getImageData(0,0,cv.width,cv.height).data;
  let ink=0; for(let i=0;i<d.length;i+=4) if(d[i]+d[i+1]+d[i+2]>260) ink++;
  console.log(tt, ink);
}
```
- 背景 `#0a1420` 三通道和 ≈62，网格线 ≈85，阈值 260 能干净分离出"有内容"。
- 某时刻 ink 突然掉到 3000 以下 → 那一幕是空的。
- 字幕宽度：`new OffscreenCanvas` 或临时 canvas `measureText`，超 1600-2×80 就要拆句。
- 坐标轴标签最容易撞车：右对齐的轴名和居中的刻度值放同一 y 会重叠，轴名往下挪 28px。

## ② 交互：状态机 + 可断言

- 全局 `__state()` 返回 `{done...}` 布尔集合。测试脚本直接连点，断言终态。
- 每个按钮 handler 里**不要有 alert/confirm**，用页面内 toast，否则自动化会挂。
- 数值模型要单独抽成纯函数（`Lexp / classicalLog10 / quantumMult`），可以先在 node 里验算再搬进页面。
- 排序/随机（巡宫队列）要在 `__state()` 里暴露顺序，否则没法回归。

## ③ SVG 流程图

- 用 JS 生成节点，不要手写一大坨 `<g>`：数据数组 → 渲染函数。
- 节点卡片宽 172，间距 ≥205，否则相邻卡片视觉上贴死（184/210 会只剩 6px 缝）。
- 验证零重叠：
```js
const rs=[...svg.querySelectorAll('g.node rect')].map(r=>r.getBoundingClientRect());
// 两两求交；注意每个节点可能有 2 个 rect（底 + 高亮框），同一节点的重叠要排除
```
- 文字溢出：`t.getBBox().width > 卡片宽-8` 就换行或缩字号。
- 跨泳道曲线用三次贝塞尔，控制点放在图外右侧（x≈1584），曲线就不会穿过卡片。
- 箭头 marker 的 `id` 每个颜色一个，别复用同一 id（会全部变成同一个颜色）。
- 侧栏抽屉固定 420px，`transform: translateX(102%)` 进出，ESC 关闭。

## ⑤ 自测页

- 数据：`ROOMS=[{name,color,items:[{ic,label,q,a,src}]}]`，id 用 `房id-序号`。
- 记录：`localStorage` 一个 key 存 `{itemId:{ok,bad,seen,last}}`；`file://` 下 localStorage 一般可用，但**必须 try/catch**，不可用时降级为纯内存并在界面提示。
- 状态点：`bad>0` 红，否则 `ok>0` 绿，都没测过不显示。
- 巡宫队列：`weak`（bad>ok）优先，其余随机；答完给分 + 列出没答上的。
- 复用提示词：用 `<pre>` 展示 + 复制按钮，`navigator.clipboard` 失败时降级到 `textarea + execCommand`。

## 产物文件夹的约定

- 一个主题一个文件夹，五份产物 + `index.md`。前缀固定 `01-`…`05-`，因为校验器按 glob 认。
- `index.md` 的 frontmatter：`type: index`、`status: 进行中`、`tags`、`source`。
- 落到哪由你定（`--out`）。笔记库、项目仓库、桌面都行，只要这五份文件在同一层。
- 如果你用 Obsidian：`[[文件名.html]]` 双链能点开（会提示用外部程序打开），比裸路径好找。别的笔记系统就用相对路径。
- 原始素材（文章/论文/推文）与产物分开存：素材是输入，产物是输出，混在一起三个月后就分不清哪句是你自己的判断。
- 若带着 `references/local.md`，落点以它为准；发布版没有这个文件。
