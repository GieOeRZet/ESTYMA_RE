"""Kalibracja: surowe u16 w TPDO2 w0 CAN IO BIG (0x2D6) -> 0x2001 [dC]."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
def job(vals):
    from sched import Sim
    sm=Sim();sm.run_estyma(2000);out={}
    for v in vals:
        for _ in range(420):      # filtr czujnika ustala sie ok. 40 s; 3 przebiegi (do r.95) dawaly wartosci zawyzone nawet o 18 C
            sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',v,0,0,0));sm.run_estyma(100)
        out[v]=sm.sdo_read(0x2001)
    return out
if __name__=='__main__':
    allv=list(range(0,4096,64))+[4095,65535,32768,10000,20000]
    ch=[allv[i::4] for i in range(4)]
    r={}
    for o in mp.Pool(4).map(job,ch): r.update(o)
    json.dump(r,open('docs/ntc_cal.json','w'),indent=1)
    for k in sorted(r): print(k,r[k])
