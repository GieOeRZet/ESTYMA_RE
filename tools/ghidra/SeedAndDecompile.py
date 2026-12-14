# -*- coding: utf-8 -*-
# Ghidra headless (Jython): seeding funkcji + dekompilacja calosci do pliku C. Uzycie: -postScript SeedAndDecompile.py <seeds.txt> <out.c>
from ghidra.app.decompiler import DecompInterface
from ghidra.util.task import ConsoleTaskMonitor
from ghidra.program.model.symbol import SourceType
args=getScriptArgs()
seeds=[int(l.strip(),16) for l in open(args[0]) if l.strip()]
fm=currentProgram.getFunctionManager();af=currentProgram.getAddressFactory()
mon=ConsoleTaskMonitor()
# ARM Thumb: ustaw TMode=1 dla seedow, wymus disassemble i create function
from ghidra.program.model.lang import Register
tmode=currentProgram.getLanguage().getRegister("TMode")
n=0
for s in seeds:
    a=af.getDefaultAddressSpace().getAddress(s&~1)
    try:
        currentProgram.getProgramContext().setValue(tmode,a,a,java.math.BigInteger.ONE)
        if getFunctionAt(a) is None:
            disassemble(a)
            f=createFunction(a,None)
            if f is not None: n+=1
    except:
        pass
print("seeded functions: %d"%n)
di=DecompInterface();di.openProgram(currentProgram)
out=open(args[1],'w')
cnt=0
funcs=list(fm.getFunctions(True))
for f in funcs:
    r=di.decompileFunction(f,60,mon)
    if r.decompileCompleted():
        out.write("// ===== %s @ 0x%s size=%d =====\n"%(f.getName(),f.getEntryPoint(),f.getBody().getNumAddresses()))
        out.write(r.getDecompiledFunction().getC()+"\n")
        cnt+=1
out.close()
print("decompiled: %d of %d"%(cnt,len(funcs)))
