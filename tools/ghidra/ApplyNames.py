# -*- coding: utf-8 -*-
# Ghidra headless: nadaje nazwy funkcjom z docs/nazwy_funkcji.tsv. Uzycie: -postScript ApplyNames.py <nazwy.tsv>
from ghidra.program.model.symbol import SourceType
args=getScriptArgs();sp=currentProgram.getAddressFactory().getDefaultAddressSpace();n=0
for i,l in enumerate(open(args[0])):
    if i==0 or not l.strip(): continue
    a,name,desc,conf=l.rstrip('\n').split('\t')[:4]
    ad=sp.getAddress(int(a,16)&~1);f=getFunctionAt(ad)
    if f is None:
        try: disassemble(ad); f=createFunction(ad,name)
        except: f=None
    if f is not None:
        f.setName(name,SourceType.USER_DEFINED);f.setComment(desc+" ["+conf+"]");n+=1
print("renamed: %d"%n)
