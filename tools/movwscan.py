"""Skan movw/movt: znajduje instrukcje budujace stala z zakresu (lo,hi). Uzycie: movwscan.py lo hi"""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
from capstone import *
import re
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.skipdata=True
lo=int(sys.argv[1],16);hi=int(sys.argv[2],16)
a=0x08010000;end=0x0806d000
regs={}
for i in md.disasm(D[a-BASE:end-BASE],a):
    m=i.mnemonic
    if m in('movw','mov.w','movt'):
        mm=re.match(r'(r\d+|sb|sl|fp|ip), #(0x[0-9a-f]+|\d+)',i.op_str)
        if not mm: continue
        r=mm.group(1);v=int(mm.group(2),0)
        if m=='movw': regs[r]=(v,i.address)
        elif m=='movt' and r in regs:
            val=(v<<16)|regs[r][0]
            if lo<=val<=hi: print(hex(i.address),r,hex(val))
