"""Lancuchy wywolan do CanSend dla kazdej ramki TX przy wymuszeniu wyjscia (parametr '... test' = 2) - wiaze parametr/wyjscie z funkcjami nadawczymi.
Wynik: docs/flow/tx_chains_tests.json {test: {cob: {funkcja: n}}} (tylko ramki, ktorych zawartosc zmienila sie wzgl. bazy). Uzycie: python3 tools/tx_chains_tests.py"""
import sys,json,csv,struct,collections,bisect,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
TESTS=[('none',None)]+[(r['name'],int(r['id'])) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))
                       if r['name'].strip().lower().endswith('test') and int(r['max'] if r['max'].isdigit() else 0)>=2]
F=sorted(int(l.split('\t')[0],16) for l in open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v4.tsv').read().splitlines()[1:])
def fn(a):
    i=bisect.bisect_right(F,a&~1)-1; return F[i] if i>=0 else 0
def job(a):
    name,idx=a
    from sched import Sim,SEND
    from unicorn import UC_HOOK_CODE
    from unicorn.arm_const import UC_ARM_REG_SP,UC_ARM_REG_LR
    sm=Sim();cur=[]
    def isret(uc,w):
        if not (w&1) or not (0x08010000<=w<0x08080000): return False
        try: hw=struct.unpack('<2H',bytes(uc.mem_read(w-1-4,4)))
        except Exception: return False
        return (hw[0]&0xF800)==0xF000 and (hw[1]&0xD000)==0xD000
    def h(uc,addr,size,ud):
        st=struct.unpack('<128I',bytes(uc.mem_read(uc.reg_read(UC_ARM_REG_SP),512)))
        cur.append([uc.reg_read(UC_ARM_REG_LR)]+[w for w in st if isret(uc,w)][:10])
    sm.e.uc.hook_add(UC_HOOK_CODE,h,begin=SEND,end=SEND+1)
    sm.run_estyma(2000)
    if idx: sm.sdo_write(idx,2)
    sm.run_estyma(8000)
    res=collections.defaultdict(lambda:collections.defaultdict(collections.Counter)); pay=collections.defaultdict(set)
    for (t,i,dl,d),ch in zip(sm.frames,cur):
        if t>=6000 and i!=0x584:
            pay[hex(i)].add(d.hex())
            for w in ch: res[hex(i)]['f'][f'0x{fn(w):08x}']+=1
    return name,idx,{k:sorted(v) for k,v in pay.items()},{k:dict(v['f']) for k,v in res.items()}
if __name__=='__main__':
    res=mp.Pool(3).map(job,TESTS,chunksize=1)
    base=res[0][2];out={}
    for n,idx,pay,ch in res[1:]:
        d={k:ch[k] for k in pay if set(pay[k])!=set(base.get(k,[]))}
        out[f'{n} ({idx:#x})']=d
        print(n,hex(idx),{k:sorted(v)[:4] for k,v in d.items()} or 'brak zmian')
    json.dump(out,open('/home/user/estyma_re/docs/flow/tx_chains_tests.json','w'),indent=1)
