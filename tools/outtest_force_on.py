"""Test wyjsc z wartoscia 2 (= wymuszone ZAL w 3-stanowym wzorcu 0=auto/1=wyl/2=zal) -- wczesniejsze
outtest_* uzywaly 1 (= wymuszone WYL), co w spoczynku nic nie zmienia. Porownanie WSZYSTKICH ID TX
(stan ustalony, druga polowa przebiegu) z przebiegiem bazowym."""
import sys,json,csv,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
TESTS=[('none',None)]+[(r['name'],int(r['id'])) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))
                       if r['name'].strip().lower().endswith('test') and int(r['max'] if r['max'].isdigit() else 0)>=2]
def job(a):
    name,idx=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2000)
    if idx: sm.sdo_write(idx,2)
    sm.run_estyma(8000)
    seq={}
    for t,i,dl,d in sm.frames:
        if t>=6000 and i!=0x584: seq.setdefault(hex(i),set()).add(d.hex(' '))
    return name,idx,{k:sorted(v) for k,v in seq.items()}
if __name__=='__main__':
    res=mp.Pool(3).map(job,TESTS,chunksize=1)
    base=res[0][2];out={}
    for n,idx,s in res[1:]:
        d={k:{'base':base.get(k,[]),'test':v} for k,v in s.items() if set(v)!=set(base.get(k,[]))}
        out[f'{n} ({idx:#x})']=d
        print(f'{n} ({idx:#x}):',{k:x['test'] for k,x in d.items()} or 'brak zmian')
    json.dump(out,open('/home/user/estyma_re/docs/outtest_force_on_raw.json','w'),indent=1)
