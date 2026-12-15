"""Pokrycie kodu per ekran GUI: dla kazdego unikalnego ekranu (z /tmp/cr/ekr_<drzewo>.json) odtwarza sciezke i zapisuje bloki wykonane
w oknie rysowania ekranu (8M instr + settle). Uzycie: pokrycie_ekranow.py <drzewo> <cfg|-> -> /tmp/cr/pe_<drzewo>.json {klucz_ekranu: [bloki]}
Funkcja wykonywana na kazdym ekranie = szkielet TouchGFX; na 1-2 ekranach = kod widoku Estymy."""
import sys,json,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
import emu
from unicorn import UC_HOOK_BLOCK
COV=set()
def cb(uc,a,sz,ud):
    if 0x08010000<=a<0x080a6000: COV.add(a)
_o=emu.Emu.__init__
def _i(s,*a,**k): _o(s,*a,**k);s.uc.hook_add(UC_HOOK_BLOCK,cb)
emu.Emu.__init__=_i
from menucrawl import *
name=sys.argv[1];cfgf=sys.argv[2]
cfg=json.load(open(cfgf)) if cfgf!='-' else None
nodes=json.load(open('/tmp/cr/ekr_%s.json'%name))
plan=set(json.load(open('/tmp/cr/pe_plan.json')).get(name,[]))
c=Crawl(cfg,400,7,False);g=c.g
g.tap(0,0,down=0,after=1);root=g.snap();out={}
for n in nodes:
    k=repr(sorted(n['text_ids']))
    if not n['key_ok'] or k not in plan: continue
    st=root
    for scroll,pos in n['path']:
        g.restore(st)
        for i in range(scroll): g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2()
        g.tap(*pos,down=4,after=3);g.settle2();st=g.snap()
    g.restore(st);COV.clear();g.run(8_000_000);g.settle2()
    out[k]=sorted(COV);print(name,k,len(COV),flush=True)
json.dump(out,open('/tmp/cr/pe_%s.json'%name,'w'))
print('DONE',name,len(out))
