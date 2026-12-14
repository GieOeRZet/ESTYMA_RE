# -*- coding: utf-8 -*-
# Drugi przebieg: wymus funkcje w miejscach seedow, gdzie pierwszy przebieg zawiodl (czysci listing, ustawia TMode=1).
from ghidra.util.task import ConsoleTaskMonitor
args=getScriptArgs()
seeds=[int(l.strip(),16) for l in open(args[0]) if l.strip()]
af=currentProgram.getAddressFactory();sp=af.getDefaultAddressSpace()
tmode=currentProgram.getLanguage().getRegister("TMode")
ctx=currentProgram.getProgramContext();ok=0;miss=0
for s in seeds:
    a=sp.getAddress(s&~1)
    if getFunctionAt(a) is not None: continue
    miss+=1
    try:
        clearListing(a,a.add(3))
        ctx.setValue(tmode,a,a.add(0x3),java.math.BigInteger.ONE)
        disassemble(a)
        if createFunction(a,None) is not None: ok+=1
    except:
        pass
print("missing seeds: %d, forced: %d"%(miss,ok))
