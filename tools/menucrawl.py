"""Crawler menu panelu igneoTouch w emulatorze GUI. DFS po ekranach (snapshot/restore), dla kazdego ekranu: taps na siatce,
klasyfikacja: nav (nowy ekran), edit (popup -> zmiana parametru wykryta diffem RAM), direct (zmiana parametru od razu), none.
Wynik: JSON drzewa. Uzycie: menucrawl.py <out.json> [cfg.json] [maxnodes]"""
import sys,json,time,hashlib;sys.path.insert(0,'/home/user/estyma_re/tools')
from guisim import *
from paramram import *
from tekstyUI import S
from collections import Counter
PINFO={i:(n,t) for i,n,t,a in P}
import csv
PMETA={int(r['id']):r for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
ROWS=[(200,y) for y in (75,125,175,225)]
GRID=[(x,y) for x in (120,330) for y in (75,125,175,225)]
BOTTOM=[(x,250) for x in (35,105,185,245,310,375,445)]
HDR=[(410,20)]
CAND=ROWS+GRID+BOTTOM+HDR
def isph(i): return S[3][i].strip('\x02 ')=='' or S[3][i].startswith('\x02')
class Crawl:
    def __init__(s,cfg=None,maxnodes=400,maxdepth=7,doscroll=True):
        s.g=Gui();s.g.start();s.g.settle2(maxn=40)
        if cfg:
            for pid,v in cfg.items(): s.poke(int(pid,0) if isinstance(pid,str) else pid,v)
            s.g.settle2(maxn=20)
        s.nodes={};s.log=[];s.maxn=maxnodes;s.t0=time.time();s.edges=[];s.maxdepth=maxdepth;s.doscroll=doscroll
    def poke(s,pid,v):
        n,t=PINFO[pid];a=[x[3] for x in P if x[0]==pid][0];sz=SZ.get(t,4)
        s.g.u.mem_write(a,int(v).to_bytes(sz,'little',signed=v<0))
    def act(s,x,y):
        s.g.drawn.clear();s.g.tap(x,y,down=4,after=3);s.g.settle2()
        return Counter(s.g.drawn)
    def key(s,c): return tuple(sorted(i for i in c if not isph(i)))
    def baseline(s,sn):
        s.g.restore(sn);s.g.drawn.clear();s.g.run(8_000_000);s.g.settle2();return Counter(s.g.drawn)
    def shotsave(s,name):
        d='/home/user/estyma_re/docs/menu_shots/';import os;os.makedirs(d,exist_ok=True);s.g.shot(d+name+'.png')
    def edit(s,sn,c0,bl,pos):
        """popup edycji: probuje + / - / OK, wykrywa parametr diffem"""
        g=s.g;res=[]
        for (bx,by) in ((300,205),(150,205)):
            g.restore(sn);g.tap(*pos,down=4,after=3);g.settle2()
            b=read_all(g.u)
            g.tap(bx,by,down=4,after=3);g.settle2()
            g.tap(415,230,down=4,after=3);g.settle2()
            a=read_all(g.u)
            d={k:(b[k],a[k]) for k in a if a[k]!=b.get(k)}
            if d: return d
        return {}
    def explore(s,name,sn,depth,path):
        g=s.g;c0=Counter();bl=s.baseline(sn);key=s.key(bl)
        if key in s.nodes or len(s.nodes)>=s.maxn or depth>s.maxdepth: return key
        node={'name':name,'path':path,'texts':[S[3][i] for i in key],'ids':list(key),'rows':[],'scrolls':0};s.nodes[key]=node
        s.shotsave(hashlib.md5(repr(key).encode()).hexdigest()[:8]);node['shot']=hashlib.md5(repr(key).encode()).hexdigest()[:8]
        print('  '*depth+'NODE',name,[S[3][i][:18] for i in key][:6],'t=%d'%(time.time()-s.t0),flush=True)
        for scroll in range(0,(5 if s.doscroll else 1)):
            if scroll:
                g.restore(sn)
                h0=g.fbhash()
                for k in range(scroll): g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2()
                if g.fbhash()==h0: break
                sn2=g.snap();node['scrolls']=scroll
            else: sn2=sn
            blc=s.baseline(sn2) if scroll else bl
            for pos in CAND:
                if pos[1]>240 and scroll: continue
                g.restore(sn2);b=read_all(g.u)
                c=s.act(*pos);a=read_all(g.u)
                d={k:(b[k],a[k]) for k in a if a[k]!=b.get(k)}
                k2=s.key(c);new=set(k2)-set(key)
                row={'scroll':scroll,'tap':pos}
                if d: row.update(kind='direct',params={hex(k):v for k,v in d.items()})
                elif new:
                    row.update(kind='nav')
                    if depth<s.maxdepth:
                        snc=g.snap()
                        row['child']=s.explore('%s>%s,%s'%(name,pos[0],pos[1]),snc,depth+1,path+[(scroll,pos)])
                        row['child']=repr(row['child'])
                    else:
                        row['child']=None;row['texts']=[S[3][i] for i in k2][:8]
                elif g.fbhash()!=s.fbbase(sn2,blc) and pos[1]<240 and pos[0]<300 and pos[1]>60 and s.doscroll:
                    dd=s.edit(sn2,c,blc,pos)
                    delta=sorted(((c[i]-blc.get(i,0),i) for i in c if not isph(i)),reverse=True)
                    lab=delta[0][1] if delta and delta[0][0]>40 else None
                    row.update(kind='edit',label=lab,params={hex(k):v for k,v in dd.items()})
                    for k in dd:
                        m=PMETA.get(k)
                        if m: row.setdefault('meta',{})[hex(k)]={x:m[x] for x in ('name','type','min','max','default')}
                    row['popup_ids']=None
                else: row['kind']='none'
                if row['kind']!='none': node['rows'].append(row)
        return key
    _fb={}
    def fbbase(s,sn,bl):
        k=id(sn)
        if k not in s._fb:
            s.g.restore(sn);s._fb[k]=s.g.fbhash()
        return s._fb[k]
    def run(s):
        g=s.g;g.tap(0,0,down=0,after=1)
        sn=g.snap()
        s.explore('main',sn,0,[])
if __name__=='__main__':
    out=sys.argv[1];cfg=json.load(open(sys.argv[2])) if len(sys.argv)>2 and sys.argv[2]!='-' else None
    maxn=int(sys.argv[3]) if len(sys.argv)>3 else 400
    maxdepth=int(sys.argv[4]) if len(sys.argv)>4 else 7
    doscroll=(sys.argv[5]!='0') if len(sys.argv)>5 else True
    c=Crawl(cfg,maxn,maxdepth,doscroll)
    try: c.run()
    finally:
        json.dump({repr(k):v for k,v in c.nodes.items()},open(out,'w'),ensure_ascii=False,indent=1)
        print('nodes',len(c.nodes),'t',int(time.time()-c.t0))
