# Runda 80: cyrkulacja CWU (0x374B/0x374C) i antylegionella (0x2297) - weryfikacja dynamiczna
import sys,struct,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
import multiprocessing as mp
def run(sc):
    name,prog,cwu,leg,steps=sc
    sm=Sim();u=sm.e.uc
    if leg:
        def h1(uc,a,s,d):
            r7=uc.reg_read(sm.e.R7) if hasattr(sm.e,'R7') else None
        from unicorn.arm_const import UC_ARM_REG_R7,UC_ARM_REG_R4
        def t(uc,a,s,d):  # po HAL_RTC_GetTime: [r7]=h,[r7+1]=min,[r7+2]=s
            p=uc.reg_read(UC_ARM_REG_R7); uc.mem_write(p,bytes([1,0,0]))
        def dt(uc,a,s,d): # po HAL_RTC_GetDate: [r4]=weekday
            p=uc.reg_read(UC_ARM_REG_R4); uc.mem_write(p,bytes([leg]))
        u.hook_add(UC_HOOK_CODE,t,begin=0x08072076,end=0x08072076)
        u.hook_add(UC_HOOK_CODE,dt,begin=0x0807208E,end=0x0807208E)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    for p,v in ((0x2106,1),(0x2105,1),(8194,2),(8195,65),(0x2014,prog),(0x2297,1 if leg else 0)): sm.sdo_write(p,v)
    out=[];prev=None
    for k in range(steps):
        for n in (0x56,0x45): sm.inject(0x700+n,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(600),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',cwu,0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        n0=len(sm.frames)
        sm.run_estyma(1000,maxins=4_000_000_000)
        b=[f for f in sm.frames[n0:] if f[1]==0x27E]
        circ=(b[-1][3][0]&4)>>2 if b else None
        m=u.mem_read(0x20022148+0x59,0x10)
        r=(circ,sm.sdo_read(0x3749),sm.sdo_read(0x201a),sm.sdo_read(0x2111),m[1],struct.unpack('<H',bytes(u.mem_read(0x200221ae,2)))[0])
        if prev is None or r[:5]!=prev[:5]: out.append((k,)+r)
        prev=r
    out.append(('koniec',k)+r)
    return name,out
if __name__=='__main__':
    sc=[('prog3_cwu52',3,1400,0,800),('prog3_cwu38',3,2100,0,150)]
    for o in mp.Pool(2).map(run,sc): print(o,flush=True)
