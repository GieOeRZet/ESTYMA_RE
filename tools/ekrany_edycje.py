"""Po jump-renderze widoku tapuje CAND; gdy tap otwiera okno (nowe teksty bez zmiany widoku) wykonuje edit() (+/-/OK) i zapisuje
parametr zmieniony. Wyjscie /tmp/cr/o/ed_<idx>.json: [{tap, popup_texts, params}]. Uzycie: ekrany_edycje.py <idx0...> [-c cfgjson]"""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
a=sys.argv[1:];cfg={"8454":0}
if '-c' in a: i=a.index('-c');cfg=json.loads(a[i+1]);a=a[:i]
c=Crawl(cfg,400,7,False);g=c.g
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784
for idx in map(int,a):
    gt=E_[idx]['goto'][0];g.restore(root)
    g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
    g.run(8_000_000);g.settle2();g.run(8_000_000);g.settle2()
    sn=g.snap();bl=c.baseline(sn);key=c.key(bl);out=[];print('INST',idx+1,flush=True)
    for pos in CAND:
        if pos[1]>240 or pos[0]>400: continue          # tylko pole listy (wiersze)
        g.restore(sn);cnt=c.act(*pos);k2=c.key(cnt);new=sorted(set(k2)-set(key))
        if not new: continue
        d=c.edit(sn,cnt,bl,pos)
        out.append(dict(tap=pos,popup=new,params={hex(k):v for k,v in d.items()}));print(pos,len(new),d,flush=True)
    json.dump(out,open('/tmp/cr/o/ed_%d.json'%(idx+1),'w'))
