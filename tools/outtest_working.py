"""Test wyjsc fizycznych (RPDO) z palnikiem realnie w stanie 2 (praca/modulacja), nie bezczynnym.
Wymusza stan 2 (jak w state_graph.py: base flagi + stan=2 co tick), potem dla kazdego testu
wyjscia (Igniter/Blower/StorageFeeder/Grate/BurnerFeeder) porownuje ramki RPDO 0x256/0x356/0x456
wzgledem baseline 'none' w tym samym, dlugim biegu (nie osobny re-start -> ten sam szum czasowy)."""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import Sim
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'));pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c
TESTS={'none':None,'igniter':0x2284,'blower':0x2283,'storage_feeder':0x2259,'grate':0x2279,'burner_feeder':0x2295}

def run(test_idx,ticks=8000):
    sm=Sim();sm.run_estyma(2500)
    sm.e.uc.mem_write(BO+0x11c,bytes([2]))
    if test_idx: sm.sdo_write(test_idx,1)
    frames={}
    for step in range(ticks//250):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(500),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        for o,v in [(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]: sm.e.uc.mem_write(BO+o,bytes([v]))
        sm.e.uc.mem_write(BO+0x11c,bytes([2]))
        sm.run_estyma(250)
    for t,fid,dlc,data in sm.frames:
        if fid in (0x256,0x356,0x456): frames[fid]=data.hex()
    return frames,[hex(f[1]) for f in sm.frames[-6:]]

if __name__=='__main__':
    out={}
    for name,idx in TESTS.items():
        fr,tail=run(idx)
        out[name]=fr
        print(name,fr)
    json.dump(out,open('/home/user/estyma_re/docs/outtest_working_raw.json','w'),indent=1)
    base=out['none']
    print('--- diff vs none ---')
    for name,fr in out.items():
        if name=='none': continue
        diff={k:(base.get(k),v) for k,v in fr.items() if base.get(k)!=v}
        print(name,diff)
