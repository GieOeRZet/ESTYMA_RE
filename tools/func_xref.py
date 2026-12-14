"""Mapa funkcja -> parametry: sledzenie dynamiczne (hook kodu, wyliczanie adresu efektywnego instrukcji ldr/str).
(Hooki pamieci Unicorn psuly emulacje -> uzyto hooka kodu.) Wynik: docs/func_param_xref.json  {func: {"R":[ids],"W":[ids]}}"""
import sys,json,csv,re,struct,collections,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
P=list(csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')))
SZ={'u8':1,'u16':2,'u32':4,'s16':2,'s32':4}
RAM={}
for r in P:
    a=int(r['ram'],16)
    for k in range(SZ[r['type']]): RAM[a+k]=int(r['id'])
RN={'r%d'%i:i for i in range(13)};RN.update({'sb':9,'sl':10,'fp':11,'ip':12,'sp':13,'lr':14})
from unicorn.arm_const import *
UR=[UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3,UC_ARM_REG_R4,UC_ARM_REG_R5,UC_ARM_REG_R6,UC_ARM_REG_R7,UC_ARM_REG_R8,UC_ARM_REG_R9,UC_ARM_REG_R10,UC_ARM_REG_R11,UC_ARM_REG_R12,UC_ARM_REG_SP,UC_ARM_REG_LR]
def build():
    from cg import INS
    MI={}
    for a,sz,mn,op in INS:
        if not (mn.startswith('ldr') or mn.startswith('str') or mn.startswith('vldr') or mn.startswith('vstr')): continue
        if mn.startswith(('ldrex','strex','ldrd','strd')) : pass
        m=re.search(r'\[(\w+)(?:, (#-?(?:0x)?[0-9a-f]+|\w+)(?:, (lsl|lsr|asr) #(\d+))?)?\](!?)',op)
        if not m or m.group(1) in('pc',): continue
        b=RN.get(m.group(1));
        if b is None: continue
        o=m.group(2);kind='i';val=0;sh=0
        if o:
            if o.startswith('#'): val=int(o[1:],0)
            elif o in RN: kind='r';val=RN[o];sh=int(m.group(4) or 0)
            else: continue
        w=mn[3] if mn.startswith('v') else mn
        size=1 if re.match(r'(ldr|str)(\w{0,2})b',mn) or 'sb' in mn else 2 if re.match(r'(ldr|str)\w{0,2}h',mn) or 'sh' in mn else 8 if 'd' in mn[3:5] else 4
        MI[a]=(mn.startswith('str') or mn.startswith('vstr'),b,kind,val,sh,size)
    return MI
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'));pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c
def job(a):
    name,b,pokes,ticks=a
    from sched import Sim
    from fwlib import func_start
    from unicorn import UC_HOOK_CODE
    MI=build();sm=Sim();sm.run_estyma(2000);X=collections.defaultdict(lambda:{'R':set(),'W':set()});fs={};IM=collections.defaultdict(set)
    def h(uc,addr,size,ud):
        m=MI.get(addr)
        if not m: return
        isw,b,kind,val,sh,sz=m
        base=uc.reg_read(UR[b]) if b<15 else 0
        ea=(base+(uc.reg_read(UR[val])<<sh if kind=='r' else val))&0xffffffff
        if not(0x20000000<=ea<0x20040000): return
        for k in range(sz):
            i=RAM.get(ea+k)
            if i:
                f=fs.get(addr)
                if f is None: f=fs[addr]=func_start(addr) or 0
                X[f]['W' if isw else 'R'].add(i);IM[addr].add(i);break
    sm.e.uc.hook_add(UC_HOOK_CODE,h,begin=0x08010000,end=0x080a6000)
    for step in range(ticks//250):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(b),0,0,raw(100)));sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        for off,v in pokes: sm.e.uc.mem_write(BO+off,bytes([v]))
        sm.run_estyma(250)
    return name,{hex(f):{'R':sorted(v['R']),'W':sorted(v['W'])} for f,v in X.items()},{hex(a):sorted(v) for a,v in IM.items()}
if __name__=='__main__':
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]
    jobs=[('idle',300,[],20000),('burn150',150,base,20000),('burn500',500,base,20000),('burn800',800,base,20000)]
    res=mp.Pool(4).map(job,jobs,chunksize=1)
    M={}
    IMM={}
    for n,x,im in res:
        for a,v in im.items(): IMM.setdefault(a,set()).update(v)
        for f,v in x.items():
            m=M.setdefault(f,{'R':set(),'W':set()});m['R']|=set(v['R']);m['W']|=set(v['W'])
    json.dump({f:{'R':sorted(v['R']),'W':sorted(v['W'])} for f,v in sorted(M.items())},open('/home/user/estyma_re/docs/func_param_xref.json','w'))
    json.dump({a:sorted(v) for a,v in IMM.items()},open('/home/user/estyma_re/docs/insn_param_map.json','w'))
    print(len(M),'funkcji z dostepem do parametrow')
