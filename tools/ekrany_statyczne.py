"""Statyczny spis ekranow TouchGFX: instancje makeTransition<View,Presenter,Transition> (asercje 'Presenter/Transition allocation' + MVPApplication.hpp),
konstruktor widoku (bl po storage [r6+8]), konstruktor prezentera, wolajacy (goto...ScreenImpl), vtable widoku. Wynik: docs/ekrany_statyczne.json"""
import re,struct,csv,bisect,json
from capstone import *
from capstone.arm import *
D=open('/home/user/estyma_re/docs/FW2213TK.bin','rb').read();B=0x08010000
strs=[(m.start()+B,m.group(0)) for m in re.finditer(rb'[ -~]{6,}',D)]
pres=[a for a,s in strs if b'Presenter allocation' in s]
R=list(csv.DictReader(open('/home/user/estyma_re/docs/klasyfikacja_funkcji.tsv'),delimiter='\t'))
st=[int(r['addr'],16) for r in R];sz=[int(r['size']) for r in R]
def own(x):
    i=bisect.bisect_right(st,x)-1
    return st[i] if i>=0 and x<st[i]+max(sz[i],2) else None
lit={}
for o in range(0,0xA6000-3,4): lit.setdefault(struct.unpack_from('<I',D,o)[0],[]).append(B+o)
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.detail=True
tmpl=sorted({own(la) for p in pres for la in lit.get(p,[]) if own(la)})
def bls(a,n):
    out=[]
    for i in md.disasm(D[a-B:a-B+n],a):
        if i.mnemonic in('bl','blx') and i.operands[0].type==ARM_OP_IMM: out.append((i.address,i.operands[0].imm&~1))
    return out
# wszystkie bl w obrazie -> cel (do xref wolajacych)
callers={}
for o in range(0,0xA6000-4,2):
    h1,h2=struct.unpack_from('<HH',D,o)
    if (h1&0xF800)==0xF000 and (h2&0xD000)==0xD000:
        S=(h1>>10)&1;J1=(h2>>13)&1;J2=(h2>>11)&1;I1=1-(J1^S);I2=1-(J2^S)
        off=(S<<24)|(I1<<23)|(I2<<22)|((h1&0x3FF)<<12)|((h2&0x7FF)<<1)
        if S: off-=1<<25
        callers.setdefault(B+o+4+off,[]).append(B+o)
out=[]
ASSERT={0x804475c,0x8044780,0x8047c1e,0x8047c70}
def real_start(t):
    for o in range(t,t+0x40,2):
        if D[o-B:o-B+2]==b'\x2d\xe9': return o
    return t
tmpl=[real_start(t) for t in tmpl]
nxt=sorted(tmpl)
for t in tmpl:
    n=min(0x200,(nxt[nxt.index(t)+1]-t) if nxt.index(t)+1<len(nxt) else 0x200)
    ins=list(md.disasm(D[t-B:t-B+n],t))
    # sekwencje: po 'ldr r0,[r6,#8]' (screen storage) pierwszy bl; po [r6,#4] (presenter) ; [r6,#0xc] (transition)
    base=ARM_REG_R6
    for i in ins:
        if i.mnemonic=='mov' and len(i.operands)==2 and i.operands[1].type==ARM_OP_REG and i.operands[1].reg==ARM_REG_R2: base=i.operands[0].reg;break
    seq=[];cur=None
    for i in ins:
        if i.mnemonic=='ldr' and len(i.operands)==2 and i.operands[1].type==ARM_OP_MEM and i.operands[1].mem.base==base and i.operands[1].mem.disp in(4,8,0xc):
            cur=i.operands[1].mem.disp
        if i.mnemonic in('bl',) and i.operands[0].type==ARM_OP_IMM:
            tg=i.operands[0].imm&~1
            if tg not in ASSERT and cur is not None and (cur,tg) not in seq: seq.append((cur,tg))
    d={c:tg for c,tg in seq if tg not in(0x804bed4,0x804475c)}
    view=[tg for c,tg in seq if c==8 and tg!=0x804bed4]
    pre=[tg for c,tg in seq if c==4 and tg!=0x804bed4]
    # wolajacy goto: bl do t
    cl=[own(x) or x for x in callers.get(t,[])]
    # vtable widoku: literaly ram/flash w konstruktorze widoku
    vt=[]
    if view:
        v0=view[0];ns=sz[st.index(v0)] if v0 in st else 160
        for i in md.disasm(D[v0-B:v0-B+max(ns,160)],v0):
            if i.mnemonic.startswith('ldr') and len(i.operands)==2 and i.operands[1].type==ARM_OP_MEM and i.operands[1].mem.base==ARM_REG_PC:
                ad=((i.address+4)&~3)+i.operands[1].mem.disp
                v=struct.unpack_from('<I',D,ad-B)[0]
                if B<=v<B+len(D) and v&1==0 and v>=0x80a0000: vt.append(v)
    out.append(dict(tmpl=t,view_ctor=view[0] if view else None,presenter_ctor=pre[0] if pre else None,callers=sorted(set(cl)),goto=sorted(set(cl)),vtable=vt[:3]))
out=[e for e in out if e['view_ctor']]
json.dump(out,open('/home/user/estyma_re/docs/ekrany_statyczne.json','w'),indent=1)
print(len(out))
for i,e in enumerate(out): print(i+1,hex(e['tmpl']),'view',hex(e['view_ctor']) if e['view_ctor'] else None,'pres',hex(e['presenter_ctor']) if e['presenter_ctor'] else None,'callers',[hex(c) for c in e['callers']],'vt',[hex(v) for v in e['vtable']])
