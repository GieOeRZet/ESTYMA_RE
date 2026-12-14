"""Skan statyczny: wszystkie miejsca wywolania alarm_raise/alarm_deactivate/alarm_test
z literalem ID (ruchomy wstecz do 6 instrukcji za movs/mov.w/movw r1,#imm).
Czesc wywolan uzywa ID obliczanego dynamicznie (np. indeks+offset) - te sa pomijane."""
import sys,re
sys.path.insert(0,'/home/user/estyma_re/tools')
import fwlib
from capstone import *

TARGETS={0x08025198:'alarm_raise',0x08025104:'alarm_deactivate',0x0802516c:'alarm_test'}

def scan():
    md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.skipdata=True
    D=fwlib.D;B=fwlib.BASE
    insns=list(md.disasm(D[0x10000:0x9d000],B+0x10000))
    rows=[]
    for i,ins in enumerate(insns):
        if ins.mnemonic in ('bl','blx'):
            m=re.match(r'#?(0x[0-9a-f]+)',ins.op_str)
            if not m: continue
            dest=int(m.group(1),16)&~1
            if dest in TARGETS:
                imm=None
                for j in range(i-1,max(0,i-6),-1):
                    mm=re.match(r'r1, #(0x[0-9a-f]+|\d+)$',insns[j].op_str)
                    if mm and insns[j].mnemonic in('movs','mov.w','movw'):
                        imm=int(mm.group(1),0);break
                    if insns[j].mnemonic.startswith('bl'): break
                if imm is not None:
                    fs=fwlib.func_start(ins.address) or 0
                    rows.append((imm,ins.address,fs,TARGETS[dest]))
    rows.sort()
    return rows

if __name__=='__main__':
    for imm,addr,fs,name in scan():
        print(hex(imm),hex(addr),hex(fs),name)
