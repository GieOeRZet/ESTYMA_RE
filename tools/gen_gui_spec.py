#!/usr/bin/env python3
"""Generuje docs/SPEC_GUI_DLA_GEMINI.md: ekran -> widget -> warunek -> parametry (z DRZEWO_USTAWIEN.md)."""
import re
SECRET=set(range(0x3730,0x373C))|{0x2170}
src=open('docs/DRZEWO_USTAWIEN.md',encoding='utf-8').read().split('\n')
views=[];cur=None
for l in src:
    m=re.match(r'## Widok (\d+) – (.*?) \(`(0x[0-9a-f]+)`\)',l)
    if m: cur={'n':m[1],'t':m[2],'rows':[]};views.append(cur);continue
    if cur and l.startswith('| 0x'):
        c=[x.strip() for x in l.strip('|').split('|')]
        pid=int(c[0],16)
        if pid in SECRET: continue
        cur['rows'].append(c)
def rng(a,b):
    try:
        a=int(a);b=int(b)
    except: return ''
    if a>1<<20 or b>1<<20 or a<-1000 and a>-(1<<20): return ''
    return f'{a}…{b}'
H=open('tools/gui_spec_head.md',encoding='utf-8').read()
out=[H,'\n## 5. Tabela: ekran → widget → warunek → parametry\n',
'Kolumny parametrów: PID, nazwa (z firmware, ang.), typ, zakres (tylko gdy wiarygodny), **RW** = edytowalny przez użytkownika, **RO** = tylko wyświetlany. Widgety = elementy do narysowania; „warunek” = kiedy element jest widoczny.\n']
for v in views:
    out.append(f'\n### Widok {v["n"]} – {v["t"]}\n')
    out.append('| PID | Nazwa | Typ | Zakres | RW |\n|---|---|---|---|---|')
    for c in v['rows']:
        out.append(f'| {c[0]} | {c[1]} | {c[2]} | {rng(c[3],c[4])} | {c[6]} |')
open('docs/SPEC_GUI_DLA_GEMINI.md','w',encoding='utf-8').write('\n'.join(out)+'\n'+open('tools/gui_spec_tail.md',encoding='utf-8').read())
print(len(views),'widoków',sum(len(v['rows']) for v in views),'wierszy')
