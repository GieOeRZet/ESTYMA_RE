"""Powiazanie ekranow GUI z zasobami: dla kazdego wezla z docs/menu_tree_<n>.json odtwarza ekran (sciezka dotkniec od main,
z cfg jak przy crawlu) i zbiera: ID tekstow (odczyty tablicy wskaznikow tekstow), ID bitmap (odczyty tablicy BitmapData @0x08064450,
20 B/wpis, 188 wpisow). Uzycie: ekrany_zasoby.py <nazwa_drzewa> [cfg.json|-] -> /tmp/cr/ekr_<nazwa>.json"""
import sys,json,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_MEM_READ
T=0x8064450;N=188
name=sys.argv[1];cfgf=sys.argv[2] if len(sys.argv)>2 else '-'
cfg=json.load(open(cfgf)) if cfgf!='-' else None
tree=json.load(open('/home/user/estyma_re/docs/menu_tree_%s.json'%name))
c=Crawl(cfg,400,7,False);g=c.g
bm=[]
g.u.hook_add(UC_HOOK_MEM_READ,lambda uc,a,ad,sz,v,ud:bm.append((ad-T)//20),begin=T,end=T+N*20-1)
g.tap(0,0,down=0,after=1);root=g.snap()
out=[]
for k,node in tree.items():
    st=root;ok=True
    try:
        for scroll,pos in node['path']:
            g.restore(st)
            for i in range(scroll): g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2()
            g.tap(*pos,down=4,after=3);g.settle2();st=g.snap()
        g.restore(st);g.drawn.clear();bm.clear();g.run(8_000_000);g.settle2()
        dr=collections.Counter(g.drawn);key=sorted(i for i in dr if not isph(i))
        bc=collections.Counter(bm)
        out.append(dict(tree=name,cfg=cfg,name=node['name'],path=node['path'],key_ok=(key==sorted(node['ids'])),
            text_ids=node['ids'],texts=node['texts'],bitmaps={str(i):n for i,n in sorted(bc.items())},rows=node['rows'],shot=node.get('shot')))
        print(name,node['name'],'bitmapy',sorted(bc),'ok' if key==sorted(node['ids']) else 'KEY?',flush=True)
    except Exception as e:
        print('ERR',node['name'],e,flush=True)
json.dump(out,open('/tmp/cr/ekr_%s.json'%name,'w'),ensure_ascii=False,indent=1)
print('DONE',name,len(out))
