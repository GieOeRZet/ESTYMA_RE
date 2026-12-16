"""Kalibracja drugiej krzywej NTC (czujniki CWU, bufora, solara, obiegow CO; inna niz NTC kotla w ntc_cal.json).
Mierzona na kanale CWU (0x3D6 w0 -> 0x2110). Filtr czujnika ma stala czasowa ~8 s: 45 s na punkt.
Wynik: docs/ntc2_cal.json {raw: dC}."""
import sys,struct,json;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
import multiprocessing as mp
def run(rws):
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    sm.sdo_write(0x2106,1);cal={}
    for rw in rws:
        for k in range(45):
            sm.inject(0x756,b'\x05',1)
            sm.inject(0x2d6,struct.pack('<4H',raw(600),0,0,raw(100)))
            sm.inject(0x3d6,struct.pack('<4H',rw,0,raw(250),0))
            sm.run_estyma(1000)
        v=sm.sdo_read(0x2110); cal[rw]=v-65536 if v>32767 else v
    return cal
if __name__=='__main__':
    pts=list(range(64,4096,64))+[4094]
    cal={}
    for c in mp.Pool(3).map(run,[pts[0::3],pts[1::3],pts[2::3]]): cal.update(c)
    cal=dict(sorted(cal.items()))
    json.dump(cal,open('/home/user/estyma_re/docs/ntc2_cal.json','w'),indent=0)
    print(cal)
