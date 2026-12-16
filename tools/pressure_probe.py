"""Runda 74: czujnik cisnienia (0x350D=1) i wezel 0x57 – skala 0x3333, alarm 53, wplyw na palnik; rezerwa paliwa (0x3607)."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
import multiprocessing as mp
def run(arg):
    cfg,seq=arg
    sm=Sim();u=sm.e.uc;log=[];seen={};T=[0]
    def h(uc,addr,size,ud):
        c=uc.reg_read(UC_ARM_REG_R1)&0xffff;k='raise' if addr==0x8025198 else 'clear'
        if seen.get(c)!=k: seen[c]=k; log.append((T[0],k,c,hex(uc.reg_read(UC_ARM_REG_LR))))
    u.hook_add(UC_HOOK_CODE,h,begin=0x8025104,end=0x8025104); u.hook_add(UC_HOOK_CODE,h,begin=0x8025198,end=0x8025198)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8195,65)
    for p,v in cfg: sm.sdo_write(p,v)
    out=[]
    for w2,w3,n in seq:
        for k in range(n):
            T[0]+=1
            sm.inject(0x756,b'\x05',1);sm.inject(0x757,b'\x05',1)
            sm.inject(0x2d6,struct.pack('<4H',raw(400),0,0,raw(100)))
            sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
            sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
            sm.inject(0x1d7,struct.pack('<4H',0,0,w2,w3))
            sm.run_estyma(1000,maxins=4_000_000_000)
        out.append(((w2,w3,n),'P',sm.sdo_read(0x3333),'rez',sm.sdo_read(0x3607),'stan',u.mem_read(BO+0x11c,1)[0],'mode',u.mem_read(BO+0xf2,1)[0]))
    return out,log
if __name__=='__main__':
    A=([(0x350d,1)],[(0,1500,30),(0,500,40),(0,500,300),(0,1500,40),(0,2500,320),(0,1000,30)])
    B=([],[(0,1500,30),(1,1500,30),(0,1500,30),(1000,1500,30),(3000,1500,30),(4000,1500,30)])
    for o,l in mp.Pool(2).map(run,[A,B]):
        for x in o: print(x)
        print('alarmy',l,flush=True)
