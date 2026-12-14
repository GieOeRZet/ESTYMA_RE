import re,csv
from unicorn.arm_const import *
P=list(csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')))
SZ={'u8':1,'u16':2,'u32':4,'s16':2,'s32':4}
RAM={}
for r in P:
    a=int(r['ram'],16)
    for k in range(SZ[r['type']]): RAM[a+k]=int(r['id'])
RN={'r%d'%i:i for i in range(13)};RN.update({'sb':9,'sl':10,'fp':11,'ip':12,'sp':13,'lr':14})
UR=[UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3,UC_ARM_REG_R4,UC_ARM_REG_R5,UC_ARM_REG_R6,UC_ARM_REG_R7,UC_ARM_REG_R8,UC_ARM_REG_R9,UC_ARM_REG_R10,UC_ARM_REG_R11,UC_ARM_REG_R12,UC_ARM_REG_SP,UC_ARM_REG_LR]
BO=0x20020c4c
def build():
    from cg import INS
    MI={}
    for a,sz,mn,op in INS:
        if not (mn.startswith('ldr') or mn.startswith('str') or mn.startswith('vldr') or mn.startswith('vstr')): continue
        m=re.search(r'\[(\w+)(?:, (#-?(?:0x)?[0-9a-f]+|\w+)(?:, (lsl|lsr|asr) #(\d+))?)?\](!?)',op)
        if not m or m.group(1) in('pc',): continue
        b=RN.get(m.group(1))
        if b is None: continue
        o=m.group(2);kind='i';val=0;sh=0
        if o:
            if o.startswith('#'): val=int(o[1:],0)
            elif o in RN: kind='r';val=RN[o];sh=int(m.group(4) or 0)
            else: continue
        size=1 if re.match(r'(ldr|str)(\w{0,2})b',mn) or 'sb' in mn else 2 if re.match(r'(ldr|str)\w{0,2}h',mn) or 'sh' in mn else 8 if 'd' in mn[3:5] else 4
        MI[a]=(mn.startswith('str') or mn.startswith('vstr'),b,kind,val,sh,size)
    return MI
