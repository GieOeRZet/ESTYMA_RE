"""Graf wywolan: linearny disasm (skipdata) calego zakresu kodu 0x08010000-0x080A6000. bl/b.w + literal-pool xref."""
import sys,re,pickle,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
from capstone import *
CODE_END=0x080A6000
CACHE='/tmp/claude-0/s/997974345281/scratchpad/ins.pkl'
def load():
    if os.path.exists(CACHE): return pickle.load(open(CACHE,'rb'))
    md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.skipdata=True
    ins=[(i.address,i.size,i.mnemonic,i.op_str) for i in md.disasm(D[:CODE_END-BASE],BASE)]
    pickle.dump(ins,open(CACHE,'wb'));return ins
INS=load()
def callers(t):
    s='#%#x'%t
    return [a for a,sz,m,o in INS if m in('bl','b.w','blx') and o==s]
