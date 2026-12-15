"""Crawl menu (menucrawl) z hookiem odczytu BitmapData: gdzie (sciezka dotkniec) pojawia sie kazda bitmapa. Uzycie: crawl_bitmapy.py <out.json> <cfg.json|-> [maxn] [maxdepth] [doscroll]"""
import sys,json,time;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_MEM_READ
out=sys.argv[1];cfg=json.load(open(sys.argv[2])) if sys.argv[2]!='-' else None
maxn=int(sys.argv[3]) if len(sys.argv)>3 else 400;maxd=int(sys.argv[4]) if len(sys.argv)>4 else 7;ds=(sys.argv[5]!='0') if len(sys.argv)>5 else True
c=Crawl(cfg,maxn,maxd,ds);g=c.g;T=0x8064450;cur=[];first={};stack=['main']
g.u.hook_add(UC_HOOK_MEM_READ,lambda uc,t,ad,sz,v,ud:cur.append((ad-T)//20),begin=T,end=T+188*20-1)
oa=c.act
def act(x,y):
    cur.clear();r=oa(x,y)
    for b in set(cur): first.setdefault(b,[stack[-1],[x,y]])
    return r
c.act=act
oe=c.explore
def explore(name,sn,depth,path):
    stack.append(name);cur.clear()
    try: return oe(name,sn,depth,path)
    finally: stack.pop()
c.explore=explore
try: c.run()
finally:
    json.dump({'nodes':len(c.nodes),'bitmapy':{str(k):v for k,v in first.items()}},open(out,'w'),ensure_ascii=False)
    print('nodes',len(c.nodes),'bitmap',len(first),'t',int(time.time()-c.t0))
