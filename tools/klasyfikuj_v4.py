"""v4 = v3 + dowody z napisow: (a) funkcje odwolujace sie do sciezek zrodel TouchGFX (assert .hpp: MVPApplication/TypedText/Bitmap/...) -> TOUCHGFX (W);
(b) FUN_08021a20 (10 KB): lancuch wywolan konstruktora obiektu parametru 0x8024700 z ID -> inicjalizacja tablicy parametrow = APP_LOGIKA (Ś)."""
import re,struct,csv,collections,bisect
D=open('/home/user/estyma_re/docs/FW2213TK.bin','rb').read();B=0x08010000
R=list(csv.DictReader(open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v3.tsv'),delimiter='\t'))
A=sorted(int(r['addr'],16) for r in R);size={int(r['addr'],16):int(r['size']) for r in R}
S={B+m.start():m.group(0).decode() for m in re.finditer(rb'[ -~]{6,}\.(?:cpp|c|h|hpp)\b',D)}
own=collections.defaultdict(set)
for o in range(0,len(D)-3,2):
    v=struct.unpack_from('<I',D,o)[0]
    if v in S:
        src=o+B;i=bisect.bisect_right(A,src)-1
        if i>=0 and src<A[i]+size[A[i]]: own[A[i]].add(S[v])
UNK=('NIEOSIAGALNA','INNE?')
for r in R:
    a=int(r['addr'],16);r['klasa_v4']=r['klasa_v3'];r['powod_v4']=r['powod_v3']
    if r['klasa_v3'] in UNK and a in own and any('touchgfx' in x.lower() for x in own[a]):
        r['klasa_v4']='TOUCHGFX';r['powod_v4']='odwoluje sie do sciezki zrodla TouchGFX: '+sorted(own[a])[0][-50:]
    if a==0x08021a20: r['klasa_v4']='APP_LOGIKA?';r['powod_v4']='lancuch bl 0x8024700 (konstruktor obiektu parametru) = inicjalizacja tablicy parametrow'
side={'TOUCHGFX':'BIBLIOTEKI','FREERTOS':'BIBLIOTEKI','HAL_STM32':'BIBLIOTEKI','RUNTIME':'BIBLIOTEKI','APP_LOGIKA':'APLIKACJA','GUI_ESTYMA':'APLIKACJA'}
for col in('klasa','klasa_v3','klasa_v4'):
    t=collections.Counter()
    for r in R:
        k=r[col].rstrip('?')
        if k!='DANE': t[side.get(k,'NIEUSTALONE')]+=int(r['size'])
    s=sum(t.values());print(col,{k:'%.1f%%'%(100*v/s) for k,v in t.items()},sum(1 for r in R if r[col] in UNK),'funkcji nieustalonych')
w=csv.writer(open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v4.tsv','w'),delimiter='\t');w.writerow(list(R[0].keys()))
for r in R: w.writerow(list(r.values()))
