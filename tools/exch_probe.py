"""Runda 66: czyszczenie wymiennika (obiekt 0x20024650) – kiedy startuje (0x08075DD6), ile trwa (0x3121), jakie wyjscie."""
import sys,struct,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
sm=Sim();u=sm.e.uc;EV=[];STEP=[0]
def hc(uc,a,s,ud): EV.append((STEP[0],hex(uc.reg_read(UC_ARM_REG_LR)),uc.mem_read(BO+0x11c,1)[0]))
u.hook_add(UC_HOOK_CODE,hc,begin=0x8075dd6,end=0x8075dd6)
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
for kv in filter(None,os.environ.get('CFG','').split(',')):
    k,v=kv.split('=');sm.sdo_write(int(k,0),int(v))
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(int(T*10)),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
prev=None;n0=0;last={}
N=int(sys.argv[1]) if len(sys.argv)>1 else 700
for t in range(N):
    STEP[0]=t
    if t==10 and os.environ.get('TEST'): sm.sdo_write(0x2285,int(os.environ['TEST']))
    tk(30,450<=t<1150)
    m=u.mem_read(0x20024650,0x1a)
    r=(u.mem_read(BO+0x11c,1)[0],m[6],m[7],m[0x10],m[0x11],struct.unpack('<H',m[0x16:0x18])[0],struct.unpack('<H',m[0x18:0x1a])[0])
    fr={}
    for _,i,d,dat in sm.frames[n0:]:
        if i>=0x200 and i<0x600 and i not in (0x201,): fr[hex(i)]=bytes(dat).hex()
    n0=len(sm.frames)
    ch={k:v for k,v in fr.items() if last.get(k)!=v};last.update(fr)
    if r[1:5]!=(prev[1:5] if prev else None) or ch or (prev and r[0]!=prev[0]):
        print(t,'stan,test,req,out,outT,licz,dur=',r,ch,flush=True)
    prev=r
print('wywolania start:',EV[:20])
