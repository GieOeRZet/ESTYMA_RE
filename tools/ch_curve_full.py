"""Pelna krzywa grzewcza CO1 (tryb pogodowy): temp. zewn. wstrzykiwana TPDO2 w3 CAN IO BIG przez kalibracje NTC (raw()), surowe ADC 1000..4095. Wynik docs/ch_curve_full.json"""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
def job(temps):
    from burner_full_cycle import Sim,raw
    sm=Sim();sm.run_estyma(2500)
    for p,v in ((0x2142,1),(0x2064,3)): sm.sdo_write(p,v)
    out=[]
    for T in temps:
        for _ in range(8):
            sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',raw(500),0,0,T));sm.run_estyma(200)
        g=struct.unpack('<h',bytes(sm.e.uc.mem_read(0x20024794,2)))[0]
        out.append((T,g,sm.sdo_read(0x22ad),sm.sdo_read(0x22f5)))
    return out
if __name__=='__main__':
    T=list(range(1000,4096,70));ch=[T[i::4] for i in range(4)]
    res=sorted(sum(mp.Pool(4).map(job,ch),[]))
    json.dump(res,open('/home/user/estyma_re/docs/ch_curve_full.json','w'))
    for r in res: print(*r)
