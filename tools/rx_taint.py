"""Skazenie roznicowe RX -> parametry (bez hookow zapisu): po rozgrzaniu symulacji fork() na dzieci; dziecko wstrzykuje do wezla inny ladunek TPDO
(wszystkie 4 TPDO: slowa 1000/1200/1400/1600 zamiast 500) i po T tikach zrzuca wartosci wszystkich parametrow (RAM z parametry.csv). Roznica wzgledem
dziecka-bazy = parametry zalezne od ramki tego wezla. Wynik docs/flow/rx_taint.json {wezel: {pid: [baza, test]}}.
Opcja: argv[1]=lista wezlow (hex, przecinki) do rozbicia na pojedyncze COB i slowa -> klucz 'wezel/cob/slowo'."""
import sys,os,struct,json,csv,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
T=1200
NODES=[0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x48,0x49,0x4a,0x4b,0x4c,0x50,0x54,0x55,0x56,0x57,0x5b,0x64,0x65,0x66,0x67,0x6f,0x70,0x71,0x78,0x7a,0x7b,0x7c,0x7d,0x7e,0x7f]
PAR=[]
for p in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):
    try: PAR.append((p['id_hex'],int(p['ram'],16),{'u8':1,'s16':2,'u16':2,'u32':4,'s32':4}.get(p['type'],0)))
    except: pass
def child(sm,spec):
    """spec: (node, cobs[], words[4] lub None dla bazy)"""
    node,cobs,words=spec
    for step in range(T//400):
        for n in NODES:
            sm.inject(0x700+n,bytes([5]),1)
            for base in (0x180,0x280,0x380,0x480):
                w=[500,500,500,500]
                if words and n==node and base in cobs: w=words
                sm.inject(base+n,struct.pack('<4H',*w))
        sm.run_estyma(400)
    u=sm.e.uc; out={}
    for pid,ram,sz in PAR:
        if sz: out[pid]=int.from_bytes(bytes(u.mem_read(ram,sz)),'little')
    return out
def run(spec):
    r,w=os.pipe(); pid=os.fork()
    if pid==0:
        os.close(r)
        try: res=child(SM,spec)
        except Exception as e: res={'ERR':str(e)}
        os.write(w,json.dumps(res).encode()); os._exit(0)
    os.close(w); data=b''
    while True:
        b=os.read(r,1<<20)
        if not b: break
        data+=b
    os.waitpid(pid,0); return json.loads(data)
if __name__=='__main__':
    SM=Sim(); SM.run_estyma(500)
    for n in NODES:
        SM.inject(0x700+n,bytes([5]),1)
        for b in (0x180,0x280,0x380,0x480): SM.inject(b+n,struct.pack('<4H',500,500,500,500))
    SM.run_estyma(1500)
    base=run((0,[],None)); print('baza',len(base))
    out={}
    only=[int(x,16) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else NODES
    for n in only:
        res=run((n,[0x180,0x280,0x380,0x480],[1000,1200,1400,1600]))
        d={k:[base[k],v] for k,v in res.items() if k in base and base[k]!=v}
        out[f'0x{n:02x}']=d; print(f'0x{n:02x}',len(d),list(d.items())[:6],flush=True)
    json.dump(out,open('/home/user/estyma_re/docs/flow/rx_taint.json','w'),indent=1)
    # rozbicie: wezel x COB x slowo (tylko wezly z roznicami)
    fine={}
    for n in only:
        if not out[f'0x{n:02x}']: continue
        for cob in (0x180,0x280,0x380,0x480):
            for wi in range(4):
                w=[500]*4; w[wi]=1500
                res=run((n,[cob],w))
                d={k:[base[k],v] for k,v in res.items() if k in base and base[k]!=v}
                if d: fine[f'0x{n:02x}/{cob+n:#05x}/w{wi}']=d
    json.dump(fine,open('/home/user/estyma_re/docs/flow/rx_taint_fine.json','w'),indent=1)
    print(len(fine),'powiazan wezel/COB/slowo -> parametry')
