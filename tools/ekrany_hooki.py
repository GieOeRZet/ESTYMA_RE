"""Mapuje znane stany GUI (z /tmp/cr/ekr_*.json) na widoki: hooki CODE na konstruktorach widokow i funkcjach goto (docs/ekrany_statyczne.json).
Wynik: /tmp/cr/ekr_hooki.json {tree,name,path,views:[ctor...],gotos:[...],r0_goto:{goto:r0}}"""
import sys,json,glob,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_CODE
E=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
VIEW={e['view_ctor']:i for i,e in enumerate(E)}
VW=sorted({e['view_ctor'] for e in E});GOTO={}
for i,e in enumerate(E):
    for g in e['goto']: GOTO[g]=i
trees=sys.argv[1:]
res=[]
for name in trees:
    cfgf='/tmp/cr/cfg_%s.json'%name
    import os
    cfg=json.load(open(cfgf)) if os.path.exists(cfgf) else None
    nodes=json.load(open('/tmp/cr/ekr_%s.json'%name))
    c=Crawl(cfg,400,7,False);g=c.g
    ev=[]
    def cb(uc,a,sz,ud):
        ev.append((a,uc.reg_read(UC_ARM_REG_R0)))
    for a in list(VW)+list(GOTO): g.u.hook_add(UC_HOOK_CODE,cb,begin=a,end=a+1)
    g.tap(0,0,down=0,after=1);root=g.snap()
    for n in nodes:
        if not n['key_ok']: continue
        st=root;ev.clear()
        for scroll,pos in n['path']:
            g.restore(st);ev.clear()
            for i in range(scroll): g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2()
            g.tap(*pos,down=4,after=3);g.settle2();st=g.snap()
        views=[VIEW[a&~1] for a,r in ev if (a&~1) in VIEW];gotos=[(GOTO[a&~1],hex(r)) for a,r in ev if (a&~1) in GOTO]
        res.append(dict(tree=name,name=n['name'],text_ids=n['text_ids'],path=n['path'],last_step_views=views,last_step_gotos=gotos))
        print(name,n['name'],'views',views,'gotos',gotos,flush=True)
json.dump(res,open('/tmp/cr/ekr_hooki_%s.json'%('_'.join(trees)),'w'))
