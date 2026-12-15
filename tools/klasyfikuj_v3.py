"""Klasyfikacja v3: propagacja klas na NIEOSIAGALNA / INNE? (bez Ghidry z sygnaturami) – glosowanie po grafie wywolan
(bl/b.w/blx + wskazniki do funkcji w calym obrazie) i po sasiedztwie adresowym (kolejnosc linkowania: biblioteki leza ciagle).
Wejscie docs/klasyfikacja_funkcji.tsv (v2) -> docs/klasyfikacja_funkcji_v3.tsv (kolumna klasa_v3, powod_v3). Pewnosc: N/Ś ('?')."""
import csv,struct,collections
from capstone import *
D=open('/home/user/estyma_re/docs/FW2213TK.bin','rb').read();B=0x08010000
R=list(csv.DictReader(open('/home/user/estyma_re/docs/klasyfikacja_funkcji.tsv'),delimiter='\t'))
R.sort(key=lambda r:int(r['addr'],16))
S={int(r['addr'],16):r for r in R};A=sorted(S)
LIB={'TOUCHGFX','FREERTOS','HAL_STM32','RUNTIME'};APP={'APP_LOGIKA','GUI_ESTYMA'}
def base(k): return k.rstrip('?')
cls={a:S[a]['klasa'] for a in S}
UNK=lambda a: cls[a] in('NIEOSIAGALNA','INNE?')
callers=collections.defaultdict(set);callees=collections.defaultdict(set)
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB)
for a in A:
    for i in md.disasm(D[a-B:a-B+int(S[a]['size'])],a):
        if i.mnemonic in('b.w','b','bl','blx') and i.op_str.startswith('#'):
            t=int(i.op_str[1:],16)
            if t in S and t!=a: callers[t].add(a);callees[a].add(t)
for o in range(0,len(D)-3,2):
    v=struct.unpack_from('<I',D,o)[0]
    if v&1 and (v&~1) in S:
        src=o+B
        owner=max((x for x in A if x<=src),default=None)
        if owner is not None and src<owner+int(S[owner]['size']): callers[v&~1].add(owner);callees[owner].add(v&~1)
        else: callers[v&~1].add(-1)   # wskaznik z danych (vtable/tablica)
new={};why={}
def vote(a):
    kn=[base(cls[c]) for c in callers[a] if c>0 and not UNK(c) and base(cls[c]) in LIB|APP|{'DANE'}]
    if kn:
        c=collections.Counter(kn);k,n=c.most_common(1)[0]
        if k in LIB and all(x in LIB for x in kn): return k+'?','wolana wylacznie przez biblioteke (%d)'%len(kn)
        if all(x in APP for x in kn): return 'APP_LOGIKA?','wolana wylacznie przez aplikacje (%d)'%len(kn)
    ce=[base(cls[c]) for c in callees[a] if not UNK(c) and base(cls[c]) in LIB|APP]
    if ce:
        c=collections.Counter(ce);k,n=c.most_common(1)[0]
        if n>=2 and n/len(ce)>=.8 and k in LIB: return k+'?','wola glownie biblioteke (%d/%d)'%(n,len(ce))
    i=A.index(a)
    nb=[base(cls[x]) for x in (A[i-1] if i else None,A[i+1] if i+1<len(A) else None) if x and not UNK(x)]
    if len(nb)==2 and nb[0]==nb[1] and nb[0] in LIB: return nb[0]+'?','sasiedztwo adresowe (oba sasiednie = '+nb[0]+')'
    return None
for it in range(6):
    ch=0
    for a in A:
        if UNK(a) and a not in new:
            v=vote(a)
            if v: new[a]=v[0];why[a]=v[1];cls[a]=v[0];ch+=1
    print('iteracja',it,'zmian',ch)
    if not ch: break
side={'TOUCHGFX':'BIBLIOTEKI','FREERTOS':'BIBLIOTEKI','HAL_STM32':'BIBLIOTEKI','RUNTIME':'BIBLIOTEKI','APP_LOGIKA':'APLIKACJA','GUI_ESTYMA':'APLIKACJA'}
def rep(get):
    t=collections.Counter()
    for a in A:
        k=base(get(a))
        if k=='DANE': continue
        t[side.get(k,'NIEUSTALONE')]+=int(S[a]['size'])
    s=sum(t.values());return {k:'%.1f%%'%(100*v/s) for k,v in t.items()},s
print('v2',rep(lambda a:S[a]['klasa']));print('v3',rep(lambda a:cls[a]))
w=csv.writer(open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v3.tsv','w'),delimiter='\t')
w.writerow(list(R[0].keys())+['klasa_v3','powod_v3'])
for r in R:
    a=int(r['addr'],16);w.writerow(list(r.values())+[cls[a],why.get(a,'')])
