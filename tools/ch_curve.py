"""Weryfikacja krzywej grzewczej CO w emulatorze: zmienia temp. zewnetrzna (TPDO2 w3 CAN IO BIG) i czyta 0x22AD/0x22F5/0x2166. 4 procesy po zakresie."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
def job(raws):
    from sched import Sim
    sm=Sim();sm.run_estyma(2500)
    for p,v in ((0x2142,1),(0x2064,3)): sm.sdo_write(p,v)
    out=[]
    for rw in raws:
        for _ in range(6):
            sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',2000,0,0,rw));sm.run_estyma(200)
        g=struct.unpack('<h',bytes(sm.e.uc.mem_read(0x20024794,2)))[0]
        out.append((rw,sm.sdo_read(0x215f),g,sm.sdo_read(0x2166),sm.sdo_read(0x22ad),sm.sdo_read(0x22f5),sm.sdo_read(0x2105)))
    return out
if __name__=='__main__':
    R=list(range(3800,4096,12));ch=[R[i::4] for i in range(4)]
    res=sorted(sum(mp.Pool(4).map(job,ch),[]))
    json.dump(res,open('/home/user/estyma_re/docs/ch_curve_raw.json','w'))
    print('raw 0x215f g[0x20024794] CHres calc needed cfg')
    for r in res: print(*r)
