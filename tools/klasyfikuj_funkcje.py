"""Klasyfikacja funkcji FW2213TK: biblioteka (TouchGFX / FreeRTOS / HAL STM32 / runtime IAR) vs aplikacja Estymy
(logika kotla / GUI Estymy) vs dane blednie wziete za kod.
Granice funkcji: naglowki z docs/dekompilacja/FW2213TK_ghidra.c (Ghidra headless). Cechy z capstone:
stale z literal pool i par movw/movt, wywolania bl/blx, wskazniki do funkcji i vtable (krawedzie posrednie),
osiagalnosc z korzeni (taski, wektory). Wynik: docs/klasyfikacja_funkcji.tsv + podsumowanie na stdout."""
import os,json,re,struct,csv,collections,sys
from capstone import *
from capstone.arm import *
D=open('/home/user/estyma_re/docs/FW2213TK.bin','rb').read();B=0x08010000;CODE_END=0x080a6000
def u32(a): return struct.unpack_from('<I',D,a-B)[0]

# --- funkcje z Ghidry
F=[]
for m in re.finditer(r'^// ===== (\S+) @ (0x[0-9a-f]+) size=(\d+) =====',open('/home/user/estyma_re/docs/dekompilacja/FW2213TK_ghidra.c').read(),re.M):
    F.append((int(m.group(2),16),int(m.group(3)),m.group(1)))
F.sort()
# --- ZNANE DANE w obszarze kodu (RE zasobow GUI, MAPA §19-20): piksele fontow, tablice glifow, tablica bitmap, wskazniki tekstow, teksty
def _glyph_end(t):
    p=t
    while True:
        off,uni,w,h,top,left,adv,fl,x=struct.unpack_from('<IHBBBbBBH',D,p-B)
        if fl!=0xff or x!=0: return p
        p+=14
DATA=[(0x8037978,0x8039e20,'piksele fontu 1'),(0x8039e20,0x803bdf0,'piksele fontu 5'),(0x8029490,0x802d90c,'piksele fontu 3'),
      (0x802d90c,0x80319b4,'piksele fontu 6'),(0x80319b4,0x8034c00,'piksele fontu 2'),(0x806d598,0x806dcd0,'piksele fontu 4'),
      (0x8064450,0x8065300,'tablica BitmapData'),(0x80697b8,0x806d598,'tablica wskaznikow tekstow'),
      (0x8074a2c,CODE_END,'napisy UI (teksty)')]
for t in (0x8068218,0x806dcd0,0x806eafc,0x806f030,0x8074730,0x807483c): DATA.append((t,_glyph_end(t),'tablica glifow'))
def in_data(a):
    for x,y,n in DATA:
        if x<=a<y: return n
    return None
F=[f for f in F if not in_data(f[0])]
# --- luki poza granicami Ghidry (Ghidra pokryla ~250 KB z ~600 KB kodu): kandydaci na poczatki funkcji =
#     cele BL (z dekodowania enkodowania T1 na kazdym polslowie, cel zaczyna sie od PUSH lub jest w katalogu/wykonany),
#     poczatki ze starego katalogu, wykonane bloki zaczynajace sie od PUSH (docs/pokrycie_dynamiczne.json)
def _gaps():
    g=[];cur=B+0x1ac
    for a,sz,_ in F:
        if a-cur>=16: g.append((cur,a))
        cur=max(cur,a+max(sz,2))
    if CODE_END-cur>=16: g.append((cur,CODE_END))
    out=[]
    for a,b in g:
        segs=[(a,b)]
        for x,y,_n in DATA:
            ns=[]
            for u,v in segs:
                if y<=u or x>=v: ns.append((u,v));continue
                if u<x: ns.append((u,x))
                if y<v: ns.append((y,v))
            segs=ns
        out+= [(u,v) for u,v in segs if v-u>=16]
    return out
def _is_push(a):
    h=struct.unpack_from('<H',D,a-B)[0]
    return (h&0xFF00)==0xB500 or (h&0xFF00)==0xB400 or h==0xE92D
CAT=set()
for l in open('/home/user/estyma_re/docs/KATALOG_FUNKCJI.tsv'):
    if l.startswith('0x'): CAT.add(int(l.split('\t')[0],16)&~1)
EXE=set()
_pj0='/home/user/estyma_re/docs/pokrycie_dynamiczne.json'
if os.path.exists(_pj0):
    for bl_ in json.load(open(_pj0)).values(): EXE.update(bl_)
BLT=collections.Counter()
for o in range(0,CODE_END-B-4,2):
    h1,h2=struct.unpack_from('<HH',D,o)
    if (h1&0xF800)==0xF000 and (h2&0xD000)==0xD000:
        S_=(h1>>10)&1;J1=(h2>>13)&1;J2=(h2>>11)&1;I1=1-(J1^S_);I2=1-(J2^S_)
        off=(S_<<24)|(I1<<23)|(I2<<22)|((h1&0x3FF)<<12)|((h2&0x7FF)<<1)
        if S_: off-=1<<25
        t=B+o+4+off
        if B<=t<CODE_END: BLT[t]+=1
GAPS=_gaps();ADDED=[]
for g0,g1 in GAPS:
    term=set()
    for o in range(g0,g1-2,2):
        h=struct.unpack_from('<H',D,o-B)[0]
        if (h&0xFF00)==0xBD00 or h==0x4770 or (h==0xE8BD and struct.unpack_from('<H',D,o-B+2)[0]&0x8000):
            x=o+(4 if h==0xE8BD else 2)
            while x<g1-2 and struct.unpack_from('<H',D,x-B)[0] in(0,0xBF00,0x46C0): x+=2
            if x<g1-2 and _is_push(x): term.add(x)
    c=sorted({x for x in (CAT|set(BLT)|EXE) if g0<=x<g1 and (x in CAT or _is_push(x) or (x in BLT and x in EXE))}|term|{g0})
    for i,x in enumerate(c):
        e=c[i+1] if i+1<len(c) else g1
        if e-x>=4: ADDED.append((x,e-x,'LUKA_%08x'%x))
F+=ADDED;F.sort()
print('luki',len(GAPS),'bajtow',sum(b-a for a,b in GAPS),'-> dodane funkcje',len(ADDED))
starts=[a for a,_,_ in F];S=set(starts)
import bisect
def owner(x):
    i=bisect.bisect_right(starts,x)-1
    if i>=0 and starts[i]<=x<starts[i]+max(F[i][1],2): return starts[i]
    return None
NAMES={}
for l in open('/home/user/estyma_re/docs/nazwy_funkcji.tsv'):
    p=l.rstrip('\n').split('\t')
    if p and p[0].startswith('0x'): NAMES[int(p[0],16)&~1]=p[1]
PARAM_RAM=set()
for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):
    try: PARAM_RAM.add(int(r['ram'],16))
    except: pass
XREF=set(int(k,16) for k in json.load(open('/home/user/estyma_re/docs/func_param_xref.json')))

def kind(c):
    if 0x20000000<=c<0x20030000: return 'ram'
    if 0x10000000<=c<0x10010000: return 'ccm'
    if 0x40000000<=c<0x50070000 or 0xA0000000<=c<0xA0001000: return 'mmio'
    if 0xE0000000<=c<0xE0100000: return 'core'
    if 0xC0000000<=c<0xC1000000: return 'fb'
    if B<=c<CODE_END: return 'code'
    if CODE_END<=c<B+len(D): return 'asset'
    return None

md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.detail=True;md.skipdata=True
info={}
for a,sz,nm in F:
    sz=max(sz,2);ins=list(md.disasm(D[a-B:a-B+sz],a))
    n=len(ins);skip=sum(1 for i in ins if i.mnemonic=='.byte')
    consts=[];adrs=[];calls=set();flags=set();movw={}
    for i in ins:
        mn=i.mnemonic
        if mn=='.byte': continue
        if mn in('bl','blx') and i.operands and i.operands[0].type==ARM_OP_IMM:
            calls.add(i.operands[0].imm&~1)
        elif mn in('b','b.w') and i.operands and i.operands[0].type==ARM_OP_IMM:
            t=i.operands[0].imm&~1
            if t in S and t!=a and not(a<=t<a+sz): calls.add(t)   # tail call
        if mn.startswith('ldr') and len(i.operands)==2 and i.operands[1].type==ARM_OP_MEM and i.operands[1].mem.base==ARM_REG_PC:
            ad=((i.address+4)&~3)+i.operands[1].mem.disp
            if B<=ad<B+len(D)-3: consts.append(u32(ad))
        if mn in('adr','adr.w') and len(i.operands)==2 and i.operands[1].type==ARM_OP_IMM:
            adrs.append(((i.address+4)&~3)+i.operands[1].imm)
        elif mn in('add','addw','add.w') and len(i.operands)==3 and i.operands[1].type==ARM_OP_REG and i.operands[1].reg==ARM_REG_PC and i.operands[2].type==ARM_OP_IMM:
            adrs.append(((i.address+4)&~3)+i.operands[2].imm)
        if mn in('movw',) and i.operands[1].type==ARM_OP_IMM: movw[i.operands[0].reg]=i.operands[1].imm
        if mn=='movt' and i.operands[0].reg in movw: consts.append((i.operands[1].imm<<16)|movw[i.operands[0].reg])
        if mn in('svc','cpsid','cpsie','ldrex','strex','wfi','dsb','isb') or (mn=='msr' and 'basepri' in i.op_str) or (mn=='mrs' and ('psp' in i.op_str or 'basepri' in i.op_str)): flags.add('rtos_ins')
        if mn.startswith('v') and mn not in('vpush','vpop'): flags.add('fpu')
    info[a]=dict(size=sz,n=n,skip=skip,consts=consts,adrs=adrs,calls=calls,flags=flags,name=nm)

# --- krawedzie posrednie: wskazniki do funkcji i vtable ladowane z literal pool
def table_funcs(c,maxw=96):
    out=[];zeros=0
    for k in range(maxw):
        ad=c+4*k
        if not(B<=ad<B+len(D)-3): break
        v=u32(ad)
        if v==0: zeros+=1
        elif v&1 and (v&~1) in S: out.append(v&~1);zeros=0
        else: break
        if zeros>4: break
    return out
for a,x in info.items():
    ind=set()
    for c in x['consts']:
        if kind(c)=='code':
            if c&1 and (c&~1) in S: ind.add(c&~1)
            elif not c&1: ind.update(table_funcs(c))
    x['ind']=ind

# --- korzenie
ROOTS={'BOOT':{u32(B+4)&~1,0x08072d82},'LOGIKA':{0x08072c94},'GUI':{0x08072c8a},'CAN':{0x0807e94c,0x080754a8},
       'ISR':{u32(B+o)&~1 for o in range(8,0x1ac,4)}-{0}}
# pokrycie dynamiczne z emulatora (tools/pokrycie.py): wykonane bloki -> funkcje-wlasciciele jako dodatkowe korzenie
DYN=collections.defaultdict(set)
_pj='/home/user/estyma_re/docs/pokrycie_dynamiczne.json'
if os.path.exists(_pj):
    for ph,bl in json.load(open(_pj)).items():
        g={'BOOT':'BOOT','LOGIKA':'LOGIKA','CAN':'CAN','GUI':'GUI'}.get(ph,ph)
        for b in bl:
            o=b if b in info else owner(b)
            if o: DYN[o].add(g)
    for a,gs in DYN.items():
        for g in gs: ROOTS[g].add(a)
reach=collections.defaultdict(set)
for g,rs in ROOTS.items():
    st=[r for r in rs if r in info];seen=set(st)
    while st:
        f=st.pop();reach[f].add(g)
        for t in info[f]['calls']|info[f]['ind']:
            t=t if t in info else owner(t)
            if t and t not in seen and not(g!='GUI' and t==0x08072c8a): seen.add(t);st.append(t)
callers=collections.defaultdict(set)
for a,x in info.items():
    for t in x['calls']|x['ind']:
        o=t if t in info else owner(t)
        if o: callers[o].add(a)

# --- kotwice modulow bibliotek ze sciezek zrodel (IAR trzyma stringi asercji przy kodzie modulu)
TGFX_STR=[m.start()+B for m in re.finditer(rb'touchgfx\\framework\\source',D)]
EST_STR=[m.start()+B for m in re.finditer(rb'igneoTFT\\gui\\src',D)]
def refs_str(x,lst): return any(any(s-0x100<=c<=s+0x10 for s in lst) for c in x['consts']+x['adrs'] if kind(c)=='code')

FREERTOS_ANCHORS={0x080677c2,0x08068118,0x08068174}

cls={}
for a,x in info.items():
    k=collections.Counter(kind(c) for c in x['consts'])
    ram=[c for c in x['consts'] if kind(c)=='ram']
    par=any(c in PARAM_RAM for c in ram) or any(0x20020000<=c<0x20025000 for c in ram)
    g=reach.get(a,set())
    why=[]
    if x['n']==0 or x['skip']>0.05*max(x['n'],1):
        c,why='DANE',['zle dekodowanie (%d/%d)'%(x['skip'],x['n'])]
    elif a in NAMES or a in XREF:
        c,why='APP_LOGIKA',['nazwana/xref parametrow']
    elif a in FREERTOS_ANCHORS or ('rtos_ins' in x['flags'] and k['mmio']==0 and not par):
        c,why='FREERTOS',['instr. systemowe (svc/basepri/ldrex/cpsid)']
    elif k['mmio'] and not par:
        c,why='HAL_STM32',['MMIO peryferiow']
    elif k['core'] and not par:
        c,why='FREERTOS' if 'rtos_ins' in x['flags'] else 'HAL_STM32',['rejestry rdzenia (SCB/NVIC/SysTick)']
    elif refs_str(x,EST_STR):
        c,why='GUI_ESTYMA',['asercja z gui/src Estymy']
    elif refs_str(x,TGFX_STR):
        c,why='TOUCHGFX',['asercja z touchgfx/framework']
    elif par and g & {'LOGIKA','CAN','BOOT','ISR'}:
        c,why='APP_LOGIKA',['RAM aplikacji/parametrow, osiagalna z '+','.join(sorted(g))]
    elif par:
        c,why='GUI_ESTYMA',['RAM aplikacji/parametrow, osiagalna tylko z GUI' if g else 'RAM aplikacji, brak osiagalnosci']
    elif g and g<= {'GUI','BOOT'} and 'GUI' in g:
        c,why='TOUCHGFX?',['tylko z GUITask, bez RAM aplikacji']
    elif not ram and not k['mmio'] and 'GUI' in g and g & {'LOGIKA','CAN'}:
        c,why='RUNTIME',['brak globali, wspolna dla %s'%','.join(sorted(g))]
    elif g & {'LOGIKA','CAN'}:
        c,why='APP_LOGIKA?',['osiagalna z logiki/CAN, bez bezposr. RAM parametrow']
    elif g:
        c,why='INNE?',['osiagalna z '+','.join(sorted(g))]
    else:
        c,why='NIEOSIAGALNA',['brak sciezki z korzeni (wolana posrednio nieznanym sposobem?)']
    cls[a]=(c,why,g,k,len(callers[a]))

# --- tablice wskaznikow funkcji (vtable): metody jednej klasy = jeden modul
VT=[];o=0
while o<len(D)-4:
    run=[];k=o;z=0
    while k<len(D)-4:
        v=struct.unpack_from('<I',D,k)[0]
        if v&1 and (v&~1) in S: run.append(v&~1);z=0
        elif v==0 and run and z<2: z+=1
        else: break
        k+=4
    if len(run)>=3: VT.append((B+o,run));o=k
    else: o+=4
VTCNT=collections.Counter(f for _,r in VT for f in set(r))
for _ in range(2):
    for ta,run in VT:
        if len(run)>40: continue   # tablica wektorow / duze tablice dyspozytorskie
        sure=collections.Counter(cls[f][0] for f in run if f in cls and not cls[f][0].endswith('?') and cls[f][0] not in('NIEOSIAGALNA','DANE','RUNTIME'))
        if not sure: continue
        top,cnt=sure.most_common(1)[0]
        if cnt*2<sum(sure.values()): continue
        for f in run:
            if VTCNT[f]>=3: continue   # metoda dziedziczona z klasy bazowej - nie nalezy do tej klasy
            if f in cls and cls[f][0] in('NIEOSIAGALNA','INNE?','TOUCHGFX?'):
                cls[f]=(top+'?',cls[f][1]+['vtable %#x: wiekszosc %s'%(ta,top)],cls[f][2],cls[f][3],cls[f][4])

# --- doprecyzowanie przez sasiedztwo: TOUCHGFX?/NIEOSIAGALNA otoczone przez jedna klase
order=starts
for _ in range(2):
    for i,a in enumerate(order):
        c=cls[a][0]
        if c in('TOUCHGFX?','NIEOSIAGALNA','INNE?'):
            nb=[cls[order[j]][0].rstrip('?') for j in range(max(0,i-3),min(len(order),i+4)) if j!=i and cls[order[j]][0] not in('NIEOSIAGALNA','INNE?','DANE')]
            if nb:
                top,cnt=collections.Counter(nb).most_common(1)[0]
                if cnt>=4: cls[a]=(top+'?',cls[a][1]+['sasiedztwo: %s'%top],cls[a][2],cls[a][3],cls[a][4])

# --- pokrycie per ekran GUI (tools/pokrycie_ekranow.py): szkielet TouchGFX = kazdy ekran, widok Estymy = 1-2 ekrany
_pe='/home/user/estyma_re/docs/pokrycie_ekranow.json'
SC=collections.defaultdict(set);NS=0
if os.path.exists(_pe):
    PE=json.load(open(_pe));NS=len(PE)
    for k,bl in PE.items():
        for b in bl:
            o=b if b in info else owner(b)
            if o: SC[o].add(k)
    for a in info:
        c,why,g,k,nc=cls[a];nS=len(SC.get(a,()))
        if not nS or c=='DANE' or c in('APP_LOGIKA','HAL_STM32','FREERTOS') or (c in('GUI_ESTYMA','TOUCHGFX') and not why[0].startswith('RAM')): continue
        if nS>=0.9*NS and c not in('GUI_ESTYMA',):
            cls[a]=('TOUCHGFX?',why+['wykonywana na %d/%d ekranach (szkielet)'%(nS,NS)],g,k,nc)
        elif nS<=2 and NS>=8 and c not in('GUI_ESTYMA',):
            cls[a]=('GUI_ESTYMA?',why+['tylko na %d/%d ekranach (widok)'%(nS,NS)],g,k,nc)
print('pokrycie per ekran: ekranow',NS,'funkcji z danymi',len(SC))

# --- kierunek wywolan bl (bez wirtualnych): biblioteka nie wola bezposrednio aplikacji.
#     APP: domkniecie w gore (wolajacy) od pewnej aplikacji; LIB: domkniecie w dol (wolane) od pewnej biblioteki.
dcall=collections.defaultdict(set);dcaller=collections.defaultdict(set)
for a,x in info.items():
    for t in x['calls']:
        o=t if t in info else owner(t)
        if o and o!=a: dcall[a].add(o);dcaller[o].add(a)
APPSEED={a for a in info if a in NAMES or a in XREF or any(c in PARAM_RAM for c in info[a]['consts'])}
LIBSEED={a for a in info if cls[a][0] in('TOUCHGFX','FREERTOS')}
def clos(seed,edges):
    seen=set(seed);st=list(seed)
    while st:
        f=st.pop()
        for t in edges[f]:
            if t not in seen: seen.add(t);st.append(t)
    return seen
APPUP=clos(APPSEED,dcaller);LIBDN=clos(LIBSEED,dcall)
for a in info:
    c,why,g,k,nc=cls[a]
    if c=='DANE': continue
    inA,inL=a in APPUP,a in LIBDN
    if inA and inL: why=why+['KONFLIKT: wola aplikacje i jest wolana przez biblioteke']
    elif inL and not c.startswith(('TOUCHGFX','FREERTOS','HAL','RUNTIME')):
        c,why=('RUNTIME?' if len(dcaller[a])>=3 and not k['ram'] else 'TOUCHGFX?'),why+['wolana bezposrednio z biblioteki']
    elif inA and c in('NIEOSIAGALNA','INNE?','TOUCHGFX?','RUNTIME?','RUNTIME'):
        tgt='GUI_ESTYMA?' if (g<= {'GUI'} or not g) else 'APP_LOGIKA?'
        c,why=tgt,why+['wola bezposrednio kod aplikacji']
    cls[a]=(c,why,g,k,nc)
print('seed app',len(APPSEED),'-> w gore',len(APPUP),'| seed lib',len(LIBSEED),'-> w dol',len(LIBDN),'| konflikty',len(APPUP&LIBDN))

for a in info:
    if VTCNT[a]>=3:
        c,why,g,k,nc=cls[a]; cls[a]=(c,why+['metoda bazowa w %d vtable'%VTCNT[a]],g,k,nc)
for x,y,n in DATA:
    cls[x]=('DANE',['znany zasob GUI: '+n],set(),collections.Counter(),0);F.append((x,y-x,'DANE_'+n.replace(' ','_')))
F.sort()
for a,sz,nm in F:
    c,why,g,k,nc=cls[a]
    if nm.startswith('LUKA_') and sz>4096 and c!='DANE' and not c.endswith('?'):
        cls[a]=(c+'?',why+['duzy blok z luki Ghidry (%d B) bez wykrytych granic - klasa z fragmentu'%sz],g,k,nc)
with open('/home/user/estyma_re/docs/klasyfikacja_funkcji.tsv','w') as f:
    f.write('addr\tsize\tklasa\tnazwa\tosiagalna_z\tn_wywolujacych\tram\tmmio\tuzasadnienie\n')
    for a,sz,nm in F:
        c,why,g,k,nc=cls[a]
        f.write(f"{a:#010x}\t{sz}\t{c}\t{NAMES.get(a,nm)}\t{','.join(sorted(g))}\t{nc}\t{k['ram']}\t{k['mmio']}\t{'; '.join(why)}\n")
tot=collections.Counter();byt=collections.Counter()
for a,sz,nm in F: tot[cls[a][0]]+=1;byt[cls[a][0]]+=sz
print('funkcji',len(F),'bajtow',sum(byt.values()))
for c,n in tot.most_common(): print(f'{c:14s} {n:5d} funkcji {byt[c]:7d} B ({100*byt[c]/sum(byt.values()):.0f}%)')

STRONA={'APP_LOGIKA':'APLIKACJA','GUI_ESTYMA':'APLIKACJA','TOUCHGFX':'BIBLIOTEKA','FREERTOS':'BIBLIOTEKA','HAL_STM32':'BIBLIOTEKA','RUNTIME':'BIBLIOTEKA','DANE':'DANE'}
st=collections.Counter()
for a,sz,nm in F:
    c=cls[a][0];base=c.rstrip('?');side=STRONA.get(base,'NIEUSTALONE')
    st[(side,'S/N' if c.endswith('?') else ('-' if side=='NIEUSTALONE' else 'W'))]+=sz
tot=sum(st.values())
for k,v in sorted(st.items()): print('%-12s %-4s %7d B (%2.0f%%)'%(k[0],k[1],v,100*v/tot))
