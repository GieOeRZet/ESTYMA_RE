"""Runda 78: reakcja palnika i wyjsc na utrate modulu IO BIG oraz na awarie czujnikow w trakcie modulacji (stan 5)."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
import multiprocessing as mp
def run(case):
    sm=Sim();u=sm.e.uc;log=[];seen={};T=[0]
    def h(uc,addr,size,ud):
        c=uc.reg_read(UC_ARM_REG_R1)&0xffff;k='R' if addr==0x8025198 else 'C'
        if seen.get(c)!=k and T[0]>5: log.append((T[0],k,c))
        seen[c]=k
    u.hook_add(UC_HOOK_CODE,h,begin=0x8025104,end=0x8025104); u.hook_add(UC_HOOK_CODE,h,begin=0x8025198,end=0x8025198)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
    def tk(big=True,boil=55,feed=25,fl=1):
        if big:
            sm.inject(0x756,b'\x05',1)
            sm.inject(0x2d6,struct.pack('<4H',raw(boil*10) if boil else 0,0,0,raw(100)))
            sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(feed*10) if feed else 0,0))
            sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
        sm.run_estyma(1000,maxins=4_000_000_000)
    for _ in range(5): T[0]+=1; tk(fl=0)
    u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
    out=[];last=None;n0=0
    for t in range(1100):
        T[0]=t
        ev=600<=t<800
        if case=='big': tk(big=not ev, fl=t>=450)
        elif case=='boil': tk(boil=None if ev else 55, fl=t>=450)
        elif case=='feed': tk(feed=None if ev else 25, fl=t>=450)
        elif case=='flame': tk(fl=(t>=450 and not ev))
        fr={}
        for _,i,d,dat in sm.frames[n0:]:
            if i in (0x256,0x356,0x456,0x201): fr[hex(i)]=bytes(dat[:4]).hex()
        n0=len(sm.frames)
        r=(u.mem_read(BO+0x11c,1)[0],u.mem_read(BO+0xf2,1)[0],sm.sdo_read(0x4007))
        if t>=590 and (r!=last or t%40==0): out.append((t,r,fr))
        last=r
    return case,out,log
if __name__=='__main__':
    for c,o,l in mp.Pool(3).imap(run,['big','boil','feed']):
        print('=====',c); [print(x) for x in o]; print('alarmy',l,flush=True)
