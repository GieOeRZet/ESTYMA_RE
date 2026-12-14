"""Mini-interpreter liniowy (z podazaniem za bezwarunkowym b) do odczytu argumentow wywolan.
Wartosci: int (stala) albo napis symboliczny. Slady stosu w dict. Uzywane do dekodowania AddParam."""
import sys,re;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
import cg
IDX={a:k for k,(a,s,m,o) in enumerate(cg.INS)}
def imm(s): return int(s.replace('#',''),0)
def run(start,callee,maxn=6000,stop_at=None):
    k=IDX[start];R={};S={};out=[];n=0
    def g(r): return R.get(r)
    while n<maxn and k<len(cg.INS):
        a,sz,m,o=cg.INS[k];n+=1;k+=1
        if stop_at and a>=stop_at:break
        ops=[x.strip() for x in re.split(r',(?![^\[]*\])',o)] if o else []
        try:
            if m=='bl':
                t=int(o[1:],16)
                if t==callee:
                    out.append((a,dict(R),dict(S)))
                for r in ('r0','r1','r2','r3'): R.pop(r,None)
                continue
            if m in('b','b.w') and o.startswith('#'):
                t=int(o[1:],16)
                if t>a and t in IDX: k=IDX[t]
                continue
            if m in('movs','mov','mov.w','movw','movs.w') and len(ops)==2 and ops[1].startswith('#'): R[ops[0]]=imm(ops[1]);continue
            if m in('mvn','mvn.w') and ops[1].startswith('#'): R[ops[0]]=(~imm(ops[1]))&0xffffffff;continue
            if m=='movt': R[ops[0]]=((imm(ops[1])<<16)|((g(ops[0]) or 0)&0xffff)) if isinstance(g(ops[0]),int) else None;continue
            if m in('mov','movs') and len(ops)==2: R[ops[0]]=g(ops[1]);continue
            if m.startswith('ldr') and ops[1].startswith('[pc'):
                off=imm(ops[1].strip('[]').split(',')[1]);v=u32(((a+4)&~3)+off) if m in('ldr','ldr.w') else None
                R[ops[0]]=v;continue
            if m in('add','adds','add.w','addw','adds.w') and len(ops)==3 and ops[2].startswith('#'):
                b=g(ops[1]);R[ops[0]]=(b+imm(ops[2])) if isinstance(b,int) else (f'{b}+{imm(ops[2])}' if b else f'{ops[1]}+{imm(ops[2])}')
                if ops[1]=='sp': R[ops[0]]=f'sp+{imm(ops[2])}'
                continue
            if m in('str','strb','strh','str.w','strb.w','strh.w'):
                mm=re.match(r'\[sp(?:, #(0x[0-9a-f]+|\d+))?\]',ops[1])
                if mm:
                    S[int(mm.group(1) or 0,0)]=(g(ops[0]),{'str':4,'str.w':4,'strb':1,'strb.w':1,'strh':2,'strh.w':2}[m]);continue
            if m=='strd':
                mm=re.match(r'\[sp(?:, #(0x[0-9a-f]+|\d+))?\]',ops[2])
                if mm:
                    b=int(mm.group(1) or 0,0);S[b]=(g(ops[0]),4);S[b+4]=(g(ops[1]),4);continue
            if m in('ldrd','ldrd.w'):
                mm=re.match(r'\[sp(?:, #(0x[0-9a-f]+|\d+))?\]',ops[2])
                if mm:
                    b=int(mm.group(1) or 0,0);R[ops[0]]=S.get(b,(None,))[0];R[ops[1]]=S.get(b+4,(None,))[0];continue
            if m.startswith('ldr'):
                mm=re.match(r'\[sp(?:, #(0x[0-9a-f]+|\d+))?\]',ops[1])
                if mm: R[ops[0]]=S.get(int(mm.group(1) or 0,0),(None,))[0];continue
                R.pop(ops[0],None);continue
            if ops and ops[0] in R and m not in('cmp','tst','cbz','cbnz','push','pop','str','strb','strh'):
                R.pop(ops[0],None)
        except Exception as e:
            pass
    return out
