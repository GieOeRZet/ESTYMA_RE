import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
import multiprocessing as mp
def run(seq):
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    for p,v in ((0x2107,1),(0x2105,1),(8194,2),(8195,65)): sm.sdo_write(p,v)
    out=[];prev=None
    for top in seq:
      for k in range(6):
        for n in (0x56,0x45): sm.inject(0x700+n,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(600),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        sm.inject(0x2c5,struct.pack('<4H',raw(top*10),raw(top*10),raw((top-15)*10),2500))
        sm.inject(0x3c5,struct.pack('<4H',raw((top-8)*10),2500,2500,2500))
        sm.inject(0x4c5,struct.pack('<4H',2500,raw((top-15)*10),2500,2500))
        sm.run_estyma(1000,maxins=4_000_000_000)
      r=(sm.sdo_read(0x2112),sm.sdo_read(0x2113),sm.sdo_read(0x3174),sm.sdo_read(0x2211),sm.sdo_read(0x2004))
      if prev is None or r[3]!=prev[3]: out.append((top,)+r)
      prev=r
    out.append(('koniec',)+r)
    return out
if __name__=='__main__':
    for o in mp.Pool(2).map(run,[list(range(70,29,-1)),list(range(40,116,1))]):
        print(o,flush=True)
