"""Adnotowany dezasemblacja funkcji: python3 tools/annot.py <adres_funkcji_hex> [maxlinii]. Komentarze: parametry, ktore instrukcja czytala/zapisywala w emulacji (docs/insn_param_map.json) + stringi z literal pool."""
import sys,json,csv,bisect;sys.path.insert(0,'/home/user/estyma_re/tools')
from cg import INS
from fwlib import u32,cstr,func_start
im=json.load(open('/home/user/estyma_re/docs/insn_param_map.json'))
n={int(r['id']):r['name'] or 'param_%x'%int(r['id']) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
ad=[i[0] for i in INS]
def run(f,mx=400):
    k=bisect.bisect_left(ad,f);cnt=0
    for i in INS[k:]:
        a,sz,mn,op=i
        if cnt>0 and mn=='push' and cnt>3: break
        c=''
        if hex(a) in im: c='  ; '+', '.join('%s(0x%x)'%(n[x],x) for x in im[hex(a)])
        if mn.startswith('ldr') and 'pc' in op and '#' in op:
            try:
                off=int(op.split('#')[-1].rstrip(']'),0);v=u32(((a+4)&~3)+off);c+='  ; =0x%08x'%v
                if 0x08010000<=v<0x08200000:
                    try:
                        t=cstr(v)
                        if len(t)>3 and t.isprintable(): c+=' "%s"'%t
                    except Exception: pass
            except Exception: pass
        print('%08x: %-8s %s%s'%(a,mn,op,c));cnt+=1
        if mn in('pop','bx') and ('pc' in op or 'lr' in op) and cnt>8 and (a+sz)>=f+8 and mn=='pop': 
            nxt=INS[INS.index(i)+1] if INS.index(i)+1<len(INS) else None
            if nxt and nxt[2]=='push': break
        if cnt>=mx: break
if __name__=='__main__': run(int(sys.argv[1],16),int(sys.argv[2]) if len(sys.argv)>2 else 400)
