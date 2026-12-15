"""Pokrycie dynamiczne kodu wg fazy (BOOT / LOGIKA / CAN / GUI): ktore bloki bazowe wykonuja sie w emulatorze.
Uzywane przez klasyfikuj_funkcje.py jako miara osiagalnosci (statyczny graf nie widzi wywolan wirtualnych TouchGFX).
Wynik: docs/pokrycie_dynamiczne.json {faza: [adresy blokow]}."""
import sys,json,struct,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
import emu
from unicorn import UC_HOOK_BLOCK
PH={'p':'BOOT'};COV=collections.defaultdict(set)
def cb(uc,addr,size,ud):
    if 0x08010000<=addr<0x080a6000: COV[PH['p']].add(addr)
_orig=emu.Emu.__init__
def _init(self,*a,**k):
    _orig(self,*a,**k);self.uc.hook_add(UC_HOOK_BLOCK,cb)
emu.Emu.__init__=_init
from sched import Sim
NODES=[0x40,0x41,0x48,0x49,0x50,0x54,0x55,0x56,0x5b,0x64,0x6f,0x70,0x71,0x78,0x7f]
CFGS=[{},{8453:2,8455:1,8456:1,13580:1,13594:2}]
def logic_run(cfg):
    PH['p']='BOOT';sm=Sim()
    PH['p']='LOGIKA';sm.run_estyma(2000)
    for k,v in cfg.items(): sm.sdo_write(k,v)
    for idx in (0x2283,0x2284,0x2295,0x2259,0x2279,0x2286,0x214a): sm.sdo_write(idx,2)
    for step in range(30):
        PH['p']='CAN'
        for n in NODES:
            sm.inject(0x700+n,bytes([5]),1)
            for b in (0x180,0x280,0x380,0x480): sm.inject(b+n,struct.pack('<4H',500+step*40,600,700,800))
        sm.inject(0x604,bytes([0x40,0x01,0x20,0x01,0,0,0,0]))
        PH['p']='LOGIKA';sm.run_estyma(300)
def gui_run(cfg):
    PH['p']='BOOT';from guisim import Gui
    from sched import Sim as S2
    sm=S2();PH['p']='LOGIKA'
    for k,v in cfg.items(): sm.sdo_write(k,v)
    g=Gui(sm);PH['p']='GUI';g.start();g.settle2()
    sn=g.snap()
    taps=[[(200,225)],[(200,225),(330,225)],[(120,75)],[(120,125)],[(35,250)],[(35,250),(200,75)],[(35,250),(200,125)],
          [(35,250),(200,175)],[(35,250),(200,225)],[(35,250),(35,250)],[(35,250),(200,175),(330,225)],
          [(35,250),(200,125),(330,225)],[(245,250)],[(445,250)],[(330,225)],[(35,250),(200,225),(330,225)]]
    for seq in taps:
        g.restore(sn)
        for x,y in seq: g.tap(x,y,4,4);g.settle2()
        g.swipe(240,200,240,60);g.settle2()
if __name__=='__main__':
    for c in CFGS: logic_run(c)
    for c in CFGS: gui_run(c)
    out={k:sorted(v) for k,v in COV.items()}
    json.dump(out,open('/home/user/estyma_re/docs/pokrycie_dynamiczne.json','w'))
    for k,v in out.items(): print(k,len(v),'blokow')
