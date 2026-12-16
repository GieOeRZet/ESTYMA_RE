"""Runda 80: rachunek paliwa – ubytek 0x3601, licznik 0x3507/0x2294, zuzycie 0x3710, rezerwa 0x3603 (alarm 50), brak 0x3604 (alarm 51), dosypywanie 0x2266."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
import multiprocessing as mp
def run(case):
    sm=Sim();u=sm.e.uc;log=[];seen={};T=[0]
    def h(uc,addr,size,ud):
        c=uc.reg_read(UC_ARM_REG_R1)&0xffff;k='R' if addr==0x8025198 else 'C'
        if c in (50,51) and seen.get(c)!=k: log.append((T[0],k,c))
        seen[c]=k
    u.hook_add(UC_HOOK_CODE,h,begin=0x8025104,end=0x8025104); u.hook_add(UC_HOOK_CODE,h,begin=0x8025198,end=0x8025198)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
    def tk(fl=1):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(450),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
        sm.run_estyma(1000,maxins=4_000_000_000)
    for _ in range(5): tk(0)
    u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
    out=[];n0=0
    def snap(t):
        fr={}
        for _,i,d,dat in sm.frames[n0:]:
            if i==0x456: fr['456']=bytes(dat[:1]).hex()
        return (t,u.mem_read(BO+0x11c,1)[0],[sm.sdo_read(p) for p in (0x3601,0x3507,0x2294,0x2124,0x3710,0x3602,0x2266,0x2267,0x4005)],fr)
    for t in range(1000):
        T[0]=t
        if case=='res' and t==700: sm.sdo_write(0x3603,100); sm.sdo_write(0x3601,120)
        if case=='brak' and t==700: sm.sdo_write(0x3604,100); sm.sdo_write(0x3601,90)
        if case=='dosyp' and t==700: sm.sdo_write(0x2266,1)
        tk(t>=450)
        if t%50==49 or 695<=t<=760: out.append(snap(t))
        n0=len(sm.frames)
    return case,out,log
if __name__=='__main__':
    for c,o,l in mp.Pool(3).imap(run,['res','brak','dosyp']):
        print('=====',c,'[t,stan,[left,total,user,total_hg,zuz,isRes,refReq,refLeft,moc]]'); [print(x) for x in o]; print('alarmy',l,flush=True)
