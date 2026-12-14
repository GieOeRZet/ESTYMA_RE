"""Odwrotny eksperyment do outtest_working.py: palnik w stanie 0/6 (wylaczony/bezczynny),
test wyjsc wlaczany SDO. Hipoteza: tryb "Out Test" dziala tylko gdy palnik nie pracuje."""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import Sim
BO=0x20020c4c
TESTS={'none':None,'igniter':0x2284,'blower':0x2283,'storage_feeder':0x2259,'grate':0x2279,'burner_feeder':0x2295}

def run(test_idx,state,ticks=8000):
    sm=Sim();sm.run_estyma(2500)
    sm.e.uc.mem_write(BO+0x11c,bytes([state]))
    if test_idx: sm.sdo_write(test_idx,1)
    for step in range(ticks//250):
        sm.e.uc.mem_write(BO+0x11c,bytes([state]))
        sm.run_estyma(250)
    frames={}
    for t,fid,dlc,data in sm.frames:
        if fid in (0x256,0x356,0x456): frames[fid]=data.hex()
    return frames

if __name__=='__main__':
    out={}
    for state in (0,6):
        out[state]={}
        for name,idx in TESTS.items():
            fr=run(idx,state)
            out[state][name]=fr
            print(state,name,fr)
    json.dump(out,open('/home/user/estyma_re/docs/outtest_idle_raw.json','w'),indent=1)
    print('--- diff vs none, per stan ---')
    for state in (0,6):
        base=out[state]['none']
        for name,fr in out[state].items():
            if name=='none': continue
            diff={k:(base.get(k),v) for k,v in fr.items() if base.get(k)!=v}
            print(state,name,diff)
