"""Wyciaga rejestracje parametrow: bl 0x0802143c z movw r1,#ID oraz nazwa z literalu (ldr rX,[pc,#i])."""
import sys,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
from capstone import *
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.detail=False;md.skipdata=True
CODE_END=0x08078000
ins=list(md.disasm(D[:CODE_END-BASE],BASE))
import re
def target(i): 
    m=re.match(r'#(0x[0-9a-f]+)',i.op_str);return int(m.group(1),16) if m else None
def litval(i):
    m=re.match(r'(r\d+), \[pc, #(0x[0-9a-f]+|\d+)\]',i.op_str)
    if not m: return None
    off=int(m.group(2),0);pc=((i.address+4)&~3)+off
    return m.group(1),pc,u32(pc)
def analyze(fn):
    out=[]
    for k,i in enumerate(ins):
        if i.mnemonic=='bl' and target(i)==fn:
            pid=None;nm=None
            for j in range(k-1,max(0,k-60),-1):
                x=ins[j]
                if pid is None and x.mnemonic in ('movw','movs','mov.w','mov') and x.op_str.startswith('r1, #'):
                    pid=int(x.op_str.split('#')[1],0)
                if nm is None and x.mnemonic.startswith('ldr') and 'pc' in x.op_str:
                    l=litval(x)
                    if l and 0x08010000<=l[2]<0x08200000:
                        s=cstr(l[2],80)
                        if len(s)>=3 and all(32<=ord(c)<127 for c in s): nm=s
            out.append((i.address,pid,nm))
    return out
def to_csv(fn,path):
    import csv
    r=analyze(fn)
    with open(path,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['call_addr','param_id','name'])
        for a,p,n in r: w.writerow([hex(a),hex(p) if p is not None else '',n or ''])
    return r
if __name__=='__main__':
    fn=int(sys.argv[1],0)
    r=analyze(fn);print(len(r))
    for a,p,n in r[:int(sys.argv[2]) if len(sys.argv)>2 else 40]: print(hex(a),hex(p) if p else None,n)
