#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nodifi-skill 产物校验器
用法: python3 tools/verify_artifacts.py <产物文件夹>

对 nodifi 五段流水线的真实产物做结构对账。不看代码写得好不好，
只看「技能自己承诺的闸门」有没有在产物里兑现。
退出码: 0 = 无 FAIL，1 = 有 FAIL。
"""
import sys, os, re, glob

METAPHORS = ['锁', '笼子', '堡垒', '乌云', '钥匙', '桥', '灯塔', '护城河']
REQUIRED_SECTIONS = ['0.', '1.', '2.', '3.', '4.', '5.', '6.', '7.']

def read(p):
    with open(p, encoding='utf-8', errors='ignore') as f:
        return f.read()

def find(folder, prefix):
    hits = sorted(glob.glob(os.path.join(folder, prefix + '*')))
    return hits[0] if hits else None

class R:
    def __init__(self):
        self.rows = []
    def add(self, level, name, msg):
        self.rows.append((level, name, msg))
    def ok(self, name, msg=''):    self.add('PASS', name, msg)
    def warn(self, name, msg=''):  self.add('WARN', name, msg)
    def fail(self, name, msg=''):  self.add('FAIL', name, msg)
    def gate(self, cond, name, ok_msg, bad_msg, level='FAIL'):
        """cond 成立记 PASS 并显示 ok_msg，否则按 level 记 WARN/FAIL 并显示 bad_msg"""
        if cond:
            self.ok(name, ok_msg)
        else:
            (self.fail if level == 'FAIL' else self.warn)(name, bad_msg)
    def summary(self):
        n = {k: sum(1 for r in self.rows if r[0] == k) for k in ('PASS', 'WARN', 'FAIL')}
        return n

def check(folder, r):
    # ---------- ① 轮廓动画 ----------
    p1 = find(folder, '01-')
    if not p1:
        r.fail('① 动画', '缺 01-*.html')
    else:
        s = read(p1)
        acts = len(re.findall(r"label:\s*'[①-⑩]", s)) or len(re.findall(r'label:"[①-⑩]', s))
        dur = re.search(r'const\s+DUR\s*=\s*(\d+)', s)
        r.gate(4 <= acts <= 7, '① 幕数', f'{acts} 幕', f'{acts} 幕（要求 4–7）')
        if dur:
            d = int(dur.group(1))
            r.gate(90 <= d <= 200, '① 时长', f'{d} 秒', f'{d} 秒（建议 90–200）', 'WARN')
        else:
            r.warn('① 时长', '未找到 const DUR')
        r.gate('window.seek' in s, '① 可 seek', '已暴露', 'window.seek 缺失 → 无法自动化验证')
        if 'requestAnimationFrame' in s and 'setTimeout' in s and 'playing' in s:
            r.warn('① 时间驱动', '同时出现 rAF 与 setTimeout，确认动画是否为 t 的纯函数')

    # ---------- ② 交互实验 ----------
    p2 = find(folder, '02-')
    if not p2:
        r.fail('② 交互', '缺 02-*.html')
    else:
        s = read(p2)
        lv = len(re.findall(r'id="L\d"', s))
        r.gate(lv >= 3, '② 关卡数', f'{lv} 关', f'{lv} 关（要求 ≥3）')
        r.gate(('先试' in s or '老办法' in s), '② 先错后对', '有失败路径', '未找到"先让错误直觉失败"的文案', 'WARN')
        r.gate('__state' in s, '② 可断言', '已暴露', '__state() 缺失', 'WARN')
        if '简化' not in s and '玩具' not in s:
            r.warn('② 玩具声明', '未见"哪里简化了"的限定说明')

    # ---------- ③ 因果链 ----------
    p3 = find(folder, '03-')
    if not p3:
        r.fail('③ 流程图', '缺 03-*.html')
    else:
        s = read(p3)
        nodes = len(re.findall(r"\{id:'[a-z]\d+'", s)) or len(re.findall(r'id:"[a-z]\d+"', s))
        r.gate(10 <= nodes <= 18, '③ 节点数', f'{nodes} 个', f'{nodes} 个（建议 12–15）', 'WARN')
        r.gate(('不是数学推导' in s or '不是因果' in s or '不是推导' in s),
               '③ 假因果标注', '已标注', '跨泳道连线未见"这是关联，不是推导"类标注')

    # ---------- ④ 极简速查 ----------
    p4 = find(folder, '04-')
    if not p4:
        r.fail('④ 速查', '缺 04-*.md')
    else:
        s = read(p4)
        hits = {w: s.count(w) for w in METAPHORS if s.count(w)}
        (r.fail if hits else r.ok)('④ 禁比喻', f'命中 {hits}' if hits else '无比喻词')
        missing = [x for x in REQUIRED_SECTIONS if f'## {x}' not in s]
        r.gate(not missing, '④ 结构', '0–7 节齐全', '缺节: ' + ','.join(missing), 'WARN')
        r.gate(('我没核实' in s or '未核实' in s), '④ 未核实节', '已单列', '缺"我没核实的"')

    # ---------- ⑤ 检索式留存 ----------
    p5 = find(folder, '05-')
    if not p5:
        r.fail('⑤ 留存', '缺 05-*.html')
    else:
        s = read(p5)
        items = re.findall(r"q:'([^']*)',\s*\n\s*a:'([^']*)'", s)
        n = len(items)
        r.gate(12 <= n <= 30, '⑤ 题量', f'{n} 问', f'{n} 问（建议 15–25）', 'WARN')
        long_ans = [(q[:14], a.count('。') + a.count('；')) for q, a in items
                    if (a.count('。') + a.count('；')) > 3]
        r.gate(not long_ans, '⑤ 答案≤3句', '全部合规', str(long_ans))
        r.gate(('巡宫' in s or 'tour' in s), '⑤ 闭卷模式', '有', '缺巡宫/自测模式')
        r.gate('localStorage' in s, '⑤ 记录持久化', '有', '未见 localStorage', 'WARN')
        if '当天别做' not in s and '隔一天' not in s and '开卷' not in s:
            r.warn('⑤ 用法提醒', '页内未见"当天测量的是短期记忆"提示（可放交付话术）')

    # ---------- index ----------
    pi = os.path.join(folder, 'index.md')
    if not os.path.exists(pi):
        r.fail('index', '缺 index.md')
    else:
        s = read(pi)
        for key, label in [('产物', '产物表'), ('核对', '事实核对'), ('还差', '还差的那一步')]:
            r.gate(key in s, f'index·{label}', '有', '未找到', 'WARN')

def main():
    if len(sys.argv) < 2:
        print('用法: python3 tools/verify_artifacts.py <产物文件夹>')
        return 2
    folder = os.path.expanduser(sys.argv[1])
    if not os.path.isdir(folder):
        print('不是文件夹:', folder)
        return 2
    r = R()
    check(folder, r)
    w = max(len(x[1]) for x in r.rows) + 2
    for lv, name, msg in r.rows:
        mark = {'PASS': '✔', 'WARN': '!', 'FAIL': '✘'}[lv]
        print(f'{mark} {lv:<4} {name:<{w}} {msg}')
    n = r.summary()
    print(f'\n--- {n["PASS"]} PASS / {n["WARN"]} WARN / {n["FAIL"]} FAIL ---')
    print('闸门:', '通过' if n['FAIL'] == 0 else '未通过——先把 FAIL 修掉再交付')
    print()
    print('人工必查（机器查不到，别跳过）:')
    print('  1. 命题强度 —— ③④ 里有没有把「已宣称」写成「已证明」、广义写成原版')
    print('  2. 先错后对 —— 脚本只认文案，机制要真的点一遍')
    print('  3. 轻比喻 —— 词表之外的「撞」「地基」类，人眼判删留')
    return 0 if n['FAIL'] == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
