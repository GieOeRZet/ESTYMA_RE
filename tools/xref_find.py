"""Generyczny skan: wszystkie bl/blx do podanych adresow docelowych, z adresem wywolania
i poczatkiem funkcji wywolujacej (fwlib.func_start)."""
import sys
sys.path.insert(0,'/home/user/estyma_re/tools')
import fwlib,re
from capstone import *

def xrefs(targets):
    md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.skipdata=True
    D=fwlib.D;B=fwlib.BASE
    insns=list(md.disasm(D[0x10000:0x9d000],B+0x10000))
    rows=[]
    for ins in insns:
        if ins.mnemonic in ('bl','blx'):
            m=re.match(r'#?(0x[0-9a-f]+)',ins.op_str)
            if not m: continue
            dest=int(m.group(1),16)&~1
            if dest in targets:
                fs=fwlib.func_start(ins.address) or 0
                rows.append((dest,ins.address,fs))
    return rows

if __name__=='__main__':
    targets=set(int(x,0) for x in sys.argv[1:])
    for dest,addr,fs in xrefs(targets):
        print(hex(dest),hex(addr),hex(fs))
