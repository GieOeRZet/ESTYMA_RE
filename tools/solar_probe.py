# Runda 81: solar - pompa, statusy 0x3120, moc 0x2101, alarmy czujnikow 40-42
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R1
import multiprocessing as mp
def run(sc):
    name,seq=sc
    sm=Sim();u=sm.e.uc;al=[]
    def ha(uc,a,s,d): al.append(('+' if a==0x08025198 else '-',uc.reg_read(UC_ARM_REG_R1)))
    u.hook_add(UC_HOOK_CODE,ha,begin=0x08025198,end=0x08025198)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    for p,v in ((0x2108,1),(0x2105,1),(8194,2),(8195,65)): sm.sdo_write(p,v)
    out=[];prev=None
    for (t1,t2,t3,reps) in seq:
      for k in range(reps):
        for n in (0x56,0x45): sm.inject(0x700+n,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(600),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(450),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        sm.inject(0x2c5,struct.pack('<4H',2500,2500,2500,2500))
        w=lambda t: 0 if t is None else (t[1] if isinstance(t,tuple) else raw(int(t*10)))
        sm.inject(0x3c5,struct.pack('<4H',2500,w(t1),w(t2),w(t3)))
        sm.inject(0x4c5,struct.pack('<4H',2500,2500,2500,2500))
        n0=len(sm.frames); sm.run_estyma(1000,maxins=4_000_000_000)
        b=[f for f in sm.frames[n0:] if f[1]==0x445]
        out_=(b[-1][3][2]&1) if b else None
      r=(out_,sm.sdo_read(0x311c),sm.sdo_read(0x3120),sm.sdo_read(0x2101),sm.sdo_read(0x2109),sm.sdo_read(0x2102))
      al2=[a for a in al if a[1] in (40,41,42,43)]; al.clear()
      if prev is None or r[:4]!=prev[:4] or al2: out.append(((t1,t2,t3),)+r+(al2,))
      prev=r
    return name,out
if __name__=='__main__':
    up=[(t,40,35,4) for t in range(30,100,1)]; dn=[(t,40,35,4) for t in range(100,29,-1)]
    tank=[(50,t,45,4) for t in range(55,95)]+[(50,t,45,4) for t in range(95,55,-1)]
    misc=[(60,40,40,8),(('r',3968),10,10,6),(('r',4010),10,10,6),(('r',4040),10,10,6),(('r',4070),10,10,6),(('r',4094),10,10,6),(None,40,40,15),(60,None,40,15),(60,40,None,15),(60,40,40,15)]
    for o in mp.Pool(2).map(run,[('up',up),('dn',dn),('tank',tank)]+[]): print(o,flush=True)
    print(run(('misc',misc)),flush=True)
