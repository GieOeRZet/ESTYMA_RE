"""Dynamiczny slad RX: dla kazdej ramki (COB-ID) wstrzyknietej do dyspozytora 0x08073B80 rejestruje zapisy do RAM (pc -> funkcja, adres, stara/nowa wartosc).
Faza 1 (ta): docs/flow/rx_writes.json {cob: {adres: {fn:[funkcje piszace], old, new}}}. inject() jest synchroniczne, wiec hook dziala tylko w oknie obslugi ramki."""
import sys,struct,json,bisect,collections,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
from unicorn import UC_HOOK_MEM_WRITE
F=sorted(int(l.split('\t')[0],16) for l in open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v4.tsv').read().splitlines()[1:])
def fn(a):
    i=bisect.bisect_right(F,a&~1)-1; return F[i] if i>=0 else 0
NODES=[0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x48,0x49,0x4a,0x4b,0x4c,0x50,0x54,0x55,0x56,0x57,0x5b,0x64,0x65,0x66,0x67,0x6f,0x70,0x71,0x78,0x7a,0x7b,0x7c,0x7d,0x7e,0x7f]
def main():
    sm=Sim()
    for n in NODES:
        sm.inject(0x700+n,bytes([5]),1)
        for b in (0x180,0x280,0x380,0x480): sm.inject(b+n,struct.pack('<4H',500,500,500,500))
    sm.run_estyma(3000)
    u=sm.e.uc; cur=[None]
    def wh(uc,acc,addr,size,val,ud):
        if cur[0] is None: return
        old=int.from_bytes(bytes(uc.mem_read(addr,size)),'little'); new=val&((1<<(8*size))-1)
        cur[0].append((uc.reg_read(UC_ARM_REG_PC),addr,size,old,new))
    u.hook_add(UC_HOOK_MEM_WRITE,wh,begin=0x20000000,end=0x20030000)
    out={}
    PAY=[struct.pack('<4H',900,1100,1300,1500),struct.pack('<4H',200,300,400,600),bytes([1,0,0,0,0,0,0,0])]
    cobs=[b+n for n in NODES for b in (0x180,0x280,0x380,0x480)]+[0x700+n for n in NODES]+[0x240+k for k in range(0x18)]+[0x581+k for k in range(0x7f)]
    for cob in sorted(set(cobs)):
        d={}
        for pl in PAY:
            cur[0]=[]
            sm.inject(cob,pl if cob<0x700 else bytes([5]),8 if cob<0x700 else 1)
            for pc,addr,size,old,new in cur[0]:
                if old!=new:
                    e=d.setdefault(f'0x{addr:08x}',{'fn':set(),'size':size,'old':old,'new':new}); e['fn'].add(f'0x{fn(pc):08x}'); e['new']=new
            cur[0]=None
        if d: out[f'0x{cob:03x}']={a:{**v,'fn':sorted(v['fn'])} for a,v in d.items()}
    os.makedirs('/home/user/estyma_re/docs/flow',exist_ok=True)
    json.dump(out,open('/home/user/estyma_re/docs/flow/rx_writes.json','w'),indent=1)
    print(len(out),'COB z zapisami;',sum(len(v) for v in out.values()),'adresow')
    for c in list(out)[:6]: print(c,{a:(v['fn'],hex(v['old']),hex(v['new'])) for a,v in list(out[c].items())[:3]})
main()
