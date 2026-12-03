#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nodifi 主题体检 → 本轮形态
用法:
  python3 tools/adapt.py --name "黎曼猜想" --clarity 1 --demo 2 --source 2 \
      --explainable 0 --myth 2 --span 2

六个维度各取 0/1/2。输出不是评分，是**这一轮该怎么变形**：
哪些段加厚、哪些段减薄、泳道怎么命名、⑤ 要几间房。
设计原则：五段结构不动，段内的参数随主题变。结构一改就失去判断的活性。
"""
import sys, argparse

DIM = {
    'clarity':     ('命题清晰度', '0=连要理解什么都说不清  1=能一句话说清  2=还挂着若干推论'),
    'demo':        ('机制可演示性', '0=纯符号，没有可信玩具  1=有可示意的模型  2=有可交互的玩具'),
    'source':      ('一手可及性', '0=只有二手  1=有一手但残缺  2=有一手且完整'),
    'explainable': ('作者可解释性', '0=作者/领域专家自述讲不清  1=有人讲清但少  2=教科书级'),
    'myth':        ('流传错误密度', '0=无  1=有少量偏差  2=流传说法与原文明显不符'),
    'span':        ('时间跨度', '0=单一事件  1=几年内  2=跨十年以上'),
}

def build(a):
    shape, why, dev = [], [], []

    # ① 入口与篇幅
    if a.clarity <= 1:
        shape.append(('① 入口', '困境入口：幕①第一句问「它要解决什么问题」，不是「它是什么」'))
    else:
        shape.append(('① 入口', '结论入口：先给一句可检验的断言，再往回拆'))
    if a.source >= 2 and a.span >= 1:
        shape.append(('① 起手材料', '5 幕不变，但幕①用原始问题开场，不使用二手转述的框架'))
    if a.source == 0:
        dev.append('一手材料缺失：幕①末尾必须出现「以下取自二手，未核」字样')

    # ② 关卡数与形态
    if a.demo == 2:
        shape.append(('② 形态', '3 关，每关必须有失败路径（先错后对）'))
    elif a.demo == 1:
        shape.append(('② 形态', '3 关，但第 3 关降级为「两个模型对照」，玩家必须选错一次才给答案'))
        dev.append('机制只能示意，不能交互：第 3 关不做模拟器，改做对照')
    else:
        shape.append(('② 形态', '2 关，只做「两个错误直觉的对照」；禁止编造可交互玩具'))
        dev.append('没有可信玩具：②降到 2 关，把省下的时间给 ③（宁可少一关，不做假模拟）')

    # ③ 泳道
    if a.span == 2:
        shape.append(('③ 泳道', '双泳道按「两种活动」命名（推演/验收、理论/工程、政策/技术…），禁止沿用默认名'))
        dev.append('③ 泳道名每轮重定，不复用上一轮的命名')
    elif a.span == 1:
        shape.append(('③ 泳道', '单泳道 + 1 条分支；不要为对称硬造第二条线'))
        dev.append('时间跨度不足以支撑双线：③ 单线 + 一条分支')
    else:
        shape.append(('③ 泳道', '单线 5–7 节点，不做跨泳道标注（没有第二条线可标）'))
        dev.append('单一事件：③ 缩为 5–7 节点，防止凑节点')

    # ④ 结构增节
    extra = []
    if a.explainable == 0:
        extra.append('「边界：这份材料不解释什么」')
        dev.append('作者自述讲不清 → ④ 必须显式划界，否则等于替原作者吹牛')
    if a.myth >= 1:
        extra.append('「纠错：流传说法 vs 原文」')
        dev.append(f'流传偏差密度 {a.myth}：④ 加纠错节，逐条对照原文')
    if extra:
        shape.append(('④ 增节', '在 0–7 之上追加：' + '、'.join(extra)))
    rel = '不受影响型（给结论句，不给条件句）' if a.explainable >= 1 else '要判断型（给"能不能信、信到哪一层"）'
    shape.append(('④ 关系节', rel))

    # ⑤ 房数与题量
    rooms = 4 + (1 if a.explainable == 0 else 0) + (1 if a.myth >= 2 else 0)
    rooms = min(rooms, 5)
    shape.append(('⑤ 规模', f'{rooms} 间房 × 4 题 = {rooms*4} 题'))
    if a.explainable == 0:
        shape.append(('⑤ 必有一房', '「边界房」：专问哪些步骤作者自己也没讲清——这房最容易把人问醒'))

    return shape, dev

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--name', default='（未命名主题）')
    for k in DIM:
        p.add_argument('--'+k, type=int, required=True, choices=[0, 1, 2])
    a = p.parse_args()

    print(f'# 本轮形态：{a.name}\n')
    print('| 维度 | 取值 | 含义 |')
    print('|---|---:|---|')
    for k, (label, desc) in DIM.items():
        v = getattr(a, k)
        part = next((x for x in desc.split('  ') if x.strip().startswith(f'{v}=')), desc)
        print(f'| {label} | {v} | {part.split("=", 1)[1].strip()} |')

    shape, dev = build(a)
    print('\n## 段内参数\n')
    print('| 位置 | 本轮怎么变 |')
    print('|---|---|')
    for k, v in shape:
        print(f'| {k} | {v} |')

    print('\n## 与上一轮的偏离（必须写进 index.md）\n')
    if dev:
        for d in dev:
            print(f'- {d}')
    else:
        print('- 无偏离：本轮用默认形态。')

    print('\n## 台账行（粘进 runs/ledger.md）\n')
    print(f'| {{日期}} | {a.name} | c{a.clarity} d{a.demo} s{a.source} e{a.explainable} m{a.myth} sp{a.span} | {{校验结果}} | {{修正}} |')

    print('\n## 提醒\n')
    print('- 五段结构、闸门的存在、定位这三样不在此处可调。结构一改，判断就死。')
    print('- 偏离项必须写进 index.md 的「我对方法的改动」，否则下一轮会当成默认。')
    return 0

if __name__ == '__main__':
    sys.exit(main())
