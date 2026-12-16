"""Runda 76: mieszacz obiegu CO1 – kiedy pracuje, skad temperatura zasilania. Hook odczytu 0x22B5 (0x2002095E)."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ
import multiprocessing as mp
def run(arg):
    cfg,word=arg   # word=(cob,idx) wstrzykiwane goraca wartoscia
    sm=Sim();u=sm.e.uc;rd=set()
    u.hook_add(UC_HOOK_MEM_READ,lambda uc,acc,a,s,v,d: rd.add(hex(uc.reg_read(UC_ARM_REG_PC))),begin=0x2002095e,end=0x2002095f)
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    for p,v in [(0x2105,1),(0x2142,0),(0x2064,3),(0x2146,40)]+cfg: sm.sdo_write(p,v)
    out=[];last=None;n0=0
    for t in range(60):
        hot=t>=30
        sm.inject(0x756,b'\x05',1)
        w={0x2d6:[raw(600),2500,2500,raw(100)],0x3d6:[raw(300),2500,raw(250),2500],0x4d6:[2500,2500,2500,4500]}
        if word and hot: w[word[0]][word[1]]=raw(700)
        if word and not hot: w[word[0]][word[1]]=raw(250)
        for c,ws in w.items(): sm.inject(c,struct.pack('<4H',*ws))
        sm.run_estyma(1000,maxins=4_000_000_000)
        b=None
        for _,i,d,dat in sm.frames[n0:]:
            if i==0x256: b=dat[0]&0x0c
        n0=len(sm.frames)
        r=(b,sm.sdo_read(0x22b9),sm.sdo_read(0x22fd),sm.sdo_read(0x22ad))
        if r!=last: out.append((t,r)); last=r
    return (cfg,word,out,sorted(rd))
if __name__=='__main__':
    J=[([],None),([(0x22a5,1)],None),([(0x22a5,1)],(0x2d6,1)),([(0x22a5,1)],(0x2d6,2)),([(0x22a5,1)],(0x3d6,1)),([(0x22a5,1)],(0x3d6,3))]
    for r in mp.Pool(3).imap(run,J): print(r,flush=True)
