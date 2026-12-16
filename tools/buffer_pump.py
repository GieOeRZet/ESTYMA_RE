"""Runda 64: pompa ladowania bufora i ograniczenie mocy od energii bufora (0x3011).
Loguje pola obiektu bufora (0x20022090): +0x68 ladowanie, +0x6D limit mocy, +0x72 T zrodla,
+0xA6/+0xA7 zezwolenia, +0xA8 zadanie pompy, oraz czytelnikow tych pol i ramki RPDO."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ
import multiprocessing as mp
F={0x200220f8:'lad',0x200220fd:'lim',0x20022102:'Tzr',0x20022136:'en1',0x20022137:'en2',0x20022138:'pompa'}
def run(arg):
    p3011,seq=arg
    sm=Sim();u=sm.e.uc;rd={}
    def h(uc,acc,addr,size,val,ud):
        pc=uc.reg_read(UC_ARM_REG_PC)
        for a in F:
            if addr<=a<addr+size: rd.setdefault(F[a],set()).add(hex(pc))
    u.hook_add(UC_HOOK_MEM_READ,h,begin=0x200220f8,end=0x20022103)
    u.hook_add(UC_HOOK_MEM_READ,h,begin=0x20022136,end=0x20022138)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    for p,v in ((0x2107,1),(0x2105,1),(8194,2),(8195,65),(0x3011,p3011)): sm.sdo_write(p,v)
    out=[];prev=None;n0=0
    for boil,top,bot in seq:
      for k in range(8):
        for n in (0x56,0x45): sm.inject(0x700+n,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(boil*10),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        sm.inject(0x2c5,struct.pack('<4H',raw(top*10),raw(top*10),raw(bot*10),2500))
        sm.inject(0x3c5,struct.pack('<4H',raw((top+bot)*5),2500,2500,2500))
        sm.inject(0x4c5,struct.pack('<4H',2500,raw(bot*10),2500,2500))
        sm.run_estyma(1000,maxins=4_000_000_000)
      m=u.mem_read(0x200220f8,0x50)
      r=dict(lad=m[0],lim=m[5],Tzr=struct.unpack('<h',m[10:12])[0],en=(m[0x3e],m[0x3f]),pompa=m[0x40],
             E=sm.sdo_read(0x3174),need=sm.sdo_read(0x2211),Z=sm.sdo_read(0x2004),P=sm.sdo_read(0x4005))
      rp={}
      for t,i,d,dat in sm.frames[n0:]:
          if i in (0x245,0x256,0x27d,0x356,0x456,0x275,0x2c5-0x80+0x80): rp[hex(i)]=bytes(dat).hex()
      n0=len(sm.frames)
      out.append(((boil,top,bot),r,rp))
    return out,{k:sorted(v) for k,v in rd.items()}
if __name__=='__main__':
    seq=[(70,40,30),(70,40,30),(70,52,35),(70,60,40),(70,66,50),(70,66,66),(70,40,30),(30,40,30),(36,40,30),(40,40,30),(45,40,30)]
    for o,rd in mp.Pool(2).map(run,[(0,seq),(1,seq)]):
        for x in o: print(x)
        print('czytelnicy',rd,flush=True)
