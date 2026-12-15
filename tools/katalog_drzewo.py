"""Generuje sekcje 'drzewo menu' do docs/KATALOG_EKRANOW.md z docs/menu_tree_*.json.
Baza = broad_deeper (konfiguracja domyslna); dla kazdej konfiguracji pokazuje tylko roznice (nowe/zniknete ekrany i przejscia)."""
import json,csv,glob,os
D='/home/user/estyma_re/docs/'
NAME={}
for r in csv.DictReader(open(D+'parametry.csv')): NAME[int(r['id'])]=r['name']
CFG={'buffer':{8455:1},'cascade':{8453:1,13580:1,13594:3},'bufcasc':{8455:1,13580:1,13594:2},'ch2':{8453:1,8293:2},'ch2b':{8453:2},
 'solar':{8453:1},'in17':{13830:1},'outtemp1':{13573:1},'outtemp2':{13573:2}}
def load(f): return json.load(open(D+f))
def label(n): return '%s [%s]'%(n['name'],' / '.join(n['texts'][:3]))
base=load('menu_tree_broad_deeper.json')
def edges(t):
    e={}
    for k,n in t.items():
        for r in n['rows']:
            if r['kind']=='nav': e[(n['name'],tuple(r['tap']),r['scroll'])]=t[r['child']]['name'] if r['child'] in t else r['child']
            else: e[(n['name'],tuple(r['tap']),r['scroll'])]='EDYCJA '+','.join(r.get('params',{}))
    return e
be=edges(base);bn={n['name'] for n in base.values()}
out=['## Drzewo menu (z crawla emulatora)\n','Baza: konfiguracja domyslna (menu_tree_broad_deeper.json). Pewnosc: S (osiagalnosc z crawla; warunek = para parametrow, ktorych zmiana go wywoluje).\n','### Konfiguracja domyslna\n']
def title(n): return '%s «%s»'%(n['name'].split('>')[-1] if n['path'] else 'main',' | '.join(n['texts'][:4]))
def render(t):
    L=[]
    for k,n in t.items():
        g={}
        for r in n['rows']:
            if r['kind']=='nav':
                c=t.get(r['child'])
                if c is None or c['name']==n['name']: continue
                g.setdefault('-> '+title(c)+' ['+c['name']+']',[]).append(r['tap'])
            else: g.setdefault('EDYCJA '+','.join(r.get('params',{})),[]).append(r['tap'])
        L.append('- **%s** [%s] id=%s%s'%(title(n),n['name'],list(n['ids']),' scroll=%s'%n['scrolls'] if n.get('scrolls') else ''))
        for tgt,taps in g.items(): L.append('  - tap %s %s'%(taps[:6],tgt))
    return L
out+=render(base)
for c,p in CFG.items():
    f='menu_tree_%s.json'%c
    if not os.path.exists(D+f): continue
    t=load(f);e=edges(t);nn={n['name'] for n in t.values()}
    out+=['\n### Konfiguracja `%s`: %s\n'%(c,', '.join('%d (%s)=%d'%(a,NAME.get(a,'?'),v) for a,v in p.items()))]
    add=sorted(nn-bn);rem=sorted(bn-nn)
    out.append('- nowe ekrany: %s'%(add or 'brak'));out.append('- znikajace ekrany: %s'%(rem or 'brak'))
    for k in sorted(set(e)-set(be),key=str):
        if k[0] in nn&bn or k[0] in add: out.append('  - + %s tap %s -> %s'%(k[0],list(k[1]),e[k]))
    for k in sorted(set(be)-set(e),key=str):
        if k[0] in nn&bn: out.append('  - - %s tap %s -> %s'%(k[0],list(k[1]),be[k]))
open(D+'_drzewo_menu.md','w').write('\n'.join(out)+'\n')
print(len(out),'linii')
