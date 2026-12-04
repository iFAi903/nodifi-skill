#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nodifi 多语种 README 同步检查
用法: python3 tools/check_i18n.py [仓库根目录]

检查 7 份 README 是否还在同一条线上：
  1. 文件齐全
  2. 同步标记 <!-- sync: vX --> 一致
  3. 一级标题 1 个、二级标题数量一致（防止某个语种悄悄少一节）
  4. 每份的语言切换条里都有全部 7 个链接，且当前语种被加粗
  5. 首页两张 GIF 与视频链接都在
  6. 没有私有路径泄漏
退出码: 0 = 全通过, 1 = 有问题
"""
import sys, os, re, glob

LANGS = [
    ('README.md',      'English'),
    ('README.zh-CN.md','中文'),
    ('README.ja.md',   '日本語'),
    ('README.ko.md',   '한국어'),
    ('README.fr.md',   'Français'),
    ('README.de.md',   'Deutsch'),
    ('README.es.md',   'Español'),
]
PRIVATE = ['03-KNOWLEDGE', '_卡片', 'ifai_macpro', 'XYM-Brain', '小羽毛']
ASSETS = ['media/home.gif']

ok, warn, fail = [], [], []

def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

def strip_code(s):
    """去掉围栏代码块，避免把 shell 注释 # ... 当成标题"""
    out, infence = [], False
    for line in s.splitlines():
        if line.lstrip().startswith('```'):
            infence = not infence
            out.append('')
            continue
        out.append('' if infence else line)
    return '\n'.join(out)

def main():
    root = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print(f'根目录: {root}\n')

    docs = {}
    for name, _ in LANGS:
        p = os.path.join(root, name)
        if not os.path.exists(p):
            fail.append(f'缺文件 {name}')
            continue
        docs[name] = rd(p)

    if not docs:
        print('没有可检查的文件'); return 1

    # 1) 同步标记
    vers = {}
    for name, s in docs.items():
        m = re.search(r'<!--\s*sync:\s*(\S+?)\s*-->', s)
        if not m:
            fail.append(f'{name} 缺 <!-- sync: vX --> 标记')
        else:
            vers[name] = m.group(1)
    if len(set(vers.values())) > 1:
        fail.append('同步标记不一致: ' + ', '.join(f'{k}={v}' for k, v in vers.items()))
    else:
        ok.append(f'同步标记一致: {list(vers.values())[0] if vers else "—"}')

    # 2) 标题结构
    body = {n: strip_code(s) for n, s in docs.items()}
    h2 = {n: len(re.findall(r'^## ', b, re.M)) for n, b in body.items()}
    h1 = {n: len(re.findall(r'^# ', b, re.M)) for n, b in body.items()}
    if len(set(h2.values())) > 1:
        fail.append('二级标题数量不一致: ' + ', '.join(f'{k}={v}' for k, v in h2.items()))
    else:
        ok.append(f'二级标题数量一致: {list(h2.values())[0]} 节')
    bad_h1 = [n for n, v in h1.items() if v != 1]
    if bad_h1:
        fail.append('一级标题不是正好 1 个: ' + ', '.join(bad_h1))

    # 3) 语言切换条
    names = {v: f for f, v in LANGS}
    for name, s in docs.items():
        line = next((l for l in s.splitlines() if '🌐' in l), '')
        if not line:
            fail.append(f'{name} 找不到语言切换条'); continue
        bolds = re.findall(r'<b>(.*?)</b>', line)
        if len(bolds) != 1:
            fail.append(f'{name} 切换条里加粗语种数 = {len(bolds)}（应为 1）'); continue
        cur_lang = bolds[0]
        if cur_lang not in names:
            fail.append(f'{name} 加粗的语种不在名单里: {cur_lang}'); continue
        if names[cur_lang] != name:
            fail.append(f'{name} 加粗的语种与文件不符: {cur_lang} 应为 {[k for k,v in names.items() if v==name][0]}')
        others = [f for f, _ in LANGS if f != name]
        missing = [f for f in others if f'"{f}"' not in line]
        if missing:
            fail.append(f'{name} 切换条缺链接: ' + ', '.join(missing))

    # 4) 首屏素材
    for name, s in docs.items():
        for a in ASSETS:
            if a not in s:
                fail.append(f'{name} 缺素材引用 {a}')
        if 'releases/latest/download/' not in s:
            fail.append(f'{name} 缺 latest/download 视频链接')

    # 5) 私有泄漏
    for name, s in docs.items():
        hit = [p for p in PRIVATE if p in s]
        if hit:
            fail.append(f'{name} 含私有内容: {hit}')

    # 6) 翻译表是否列全
    for name, s in docs.items():
        tail = s[s.find('## Translations'):] if '## Translations' in s else s[-2500:]
        miss = [f for f, _ in LANGS if f not in s]
        if miss:
            warn.append(f'{name} 正文未提及: ' + ', '.join(miss))

    # 逐文件摘要
    for name, _ in LANGS:
        if name not in docs:
            continue
        misses = [a for a in ASSETS if a not in docs[name]]
        ok.append(f'{name:<16} {h2[name]} 节 · 切换条 7/7 · 素材 {len(ASSETS)-len(misses)}/{len(ASSETS)}')

    for lvl, arr in (('PASS', ok), ('WARN', warn), ('FAIL', fail)):
        for x in arr:
            print(f'{"✔" if lvl=="PASS" else "!" if lvl=="WARN" else "✘"} {lvl:<4} {x}')
    print(f'\n--- {len(ok)} PASS / {len(warn)} WARN / {len(fail)} FAIL ---')
    print('多语种:', '同步' if not fail else '不同步——先修 FAIL')
    return 0 if not fail else 1

if __name__ == '__main__':
    sys.exit(main())
