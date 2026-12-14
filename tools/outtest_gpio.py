"""Sledzi zapisy do calej przestrzeni peryferiow APB1/APB2/AHB1/AHB2 (0x40000000-0x50061000)
plus alias bit-band (0x42000000-0x44000000) w trakcie testu wyjsc fizycznych -- UC_HOOK_CODE
z dekodowaniem adresu efektywnego (nie UC_HOOK_MEM_*, zgodnie z zasada projektu: range mem
hooks psuja emulacje). Szerszy nastepca outtest_gpio (ktory lapal tylko TIM2_CCR1)."""
import sys,json,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import Sim
from func_xref2_shared import build,UR
from unicorn import UC_HOOK_CODE
BO=0x20020c4c
TESTS={'none':None,'igniter':0x2284,'blower':0x2283,'storage_feeder':0x2259,'grate':0x2279,'burner_feeder':0x2295}

def run(test_idx,MI,ticks=6000):
    sm=Sim();sm.run_estyma(2000)
    writes=collections.Counter()
    def h(uc,addr,size,ud):
        m=MI.get(addr)
        if not m: return
        isw,b,kind,val,sh,sz=m
        if not isw: return
        base=uc.reg_read(UR[b]) if b<15 else 0
        ea=(base+val)&0xffffffff
        if (0x40000000<=ea<0x50061000) or (0x42000000<=ea<0x44000000):
            writes[(ea,)]+=1
    sm.e.uc.hook_add(UC_HOOK_CODE,h,begin=0x08010000,end=0x080a6000)
    if test_idx: sm.sdo_write(test_idx,1)
    sm.e.uc.mem_write(BO+0x11c,bytes([2]))
    for step in range(ticks//250):
        sm.e.uc.mem_write(BO+0x11c,bytes([2]))
        for o,v in [(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]: sm.e.uc.mem_write(BO+o,bytes([v]))
        sm.run_estyma(250)
    return writes

if __name__=='__main__':
    MI=build()
    out={}
    for name,idx in TESTS.items():
        w=run(idx,MI)
        out[name]={f'{a[0]:#x}':c for a,c in w.items()}
        print(name,'unique peryferia',len(w))
    json.dump(out,open('/home/user/estyma_re/docs/outtest_gpio_raw.json','w'),indent=1)
    base=set(out['none'].keys())
    allset=set()
    for v in out.values(): allset|=set(v.keys())
    print('--- wszystkie dotkniete adresy peryferiow (unia) ---')
    print(sorted(allset))
