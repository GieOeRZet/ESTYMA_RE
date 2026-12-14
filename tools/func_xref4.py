"""Czwarta runda mapowania funkcja<->parametr: regulacja O2 (lambda), z symulacja ramek CAN
modulu Lambda (wezel 0x50) zeby FUN_08073e10 mial co dekodowac i ustawil flage goodcomm."""
import sys,json,collections,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
from func_xref2_shared import build,RAM,UR,BO
def job(a):
    name,sdo,lamframes,ticks=a
    from sched import Sim
    from fwlib import func_start
    from unicorn import UC_HOOK_CODE
    MI=build();sm=Sim();sm.run_estyma(2000)
    for idx,v in sdo: sm.sdo_write(idx,v)
    X=collections.defaultdict(lambda:{'R':set(),'W':set()});fs={};IM=collections.defaultdict(set)
    def h(uc,addr,size,ud):
        m=MI.get(addr)
        if not m: return
        isw,b,kind,val,sh,sz=m
        base=uc.reg_read(UR[b]) if b<15 else 0
        ea=(base+(uc.reg_read(UR[val])<<sh if kind=='r' else val))&0xffffffff
        if not(0x20000000<=ea<0x20040000): return
        for k in range(sz):
            i=RAM.get(ea+k)
            if i:
                f=fs.get(addr)
                if f is None: f=fs[addr]=func_start(addr) or 0
                X[f]['W' if isw else 'R'].add(i);IM[addr].add(i);break
    sm.e.uc.hook_add(UC_HOOK_CODE,h,begin=0x08010000,end=0x080a6000)
    for step in range(ticks//250):
        if lamframes:
            sm.inject(0x180+0x50, bytes([0,0,0x1e,0xf4,0,0,0,0]))  # TPDO1 wezla 0x50
            sm.inject(0x280+0x50, bytes([0x64,0,0,0,0,0,0,0]))     # TPDO2 wezla 0x50 (tlen=10.0%)
        sm.run_estyma(250)
    return name,{hex(f):{'R':sorted(v['R']),'W':sorted(v['W'])} for f,v in X.items()},{hex(a):sorted(v) for a,v in IM.items()}
if __name__=='__main__':
    jobs=[
      ('lambda_o2_ctrl',[(0x2105,1),(0x2123,1),(0x3605,1),(0x214e,120),(0x2152,80)],True,20000),
      ('lambda_present_only',[(0x2123,1)],True,15000),
      ('hw_schedule',[(0x2105,1),(0x220a,0xffffff)],False,20000),
    ]
    res=mp.Pool(3).map(job,jobs,chunksize=1)
    M=json.load(open('/home/user/estyma_re/docs/func_param_xref.json'))
    M={f:{'R':set(v['R']),'W':set(v['W'])} for f,v in M.items()}
    IMM={a:set(v) for a,v in json.load(open('/home/user/estyma_re/docs/insn_param_map.json')).items()}
    before=len(M)
    for n,x,im in res:
        print(n,'funkcje:',len(x))
        for a,v in im.items(): IMM.setdefault(a,set()).update(v)
        for f,v in x.items():
            M.setdefault(f,{'R':set(),'W':set()})
            M[f]['R']|=set(v['R']);M[f]['W']|=set(v['W'])
    print('funkcji z dostepem do parametrow: przed',before,'po',len(M))
    json.dump({f:{'R':sorted(v['R']),'W':sorted(v['W'])} for f,v in M.items()},open('/home/user/estyma_re/docs/func_param_xref.json','w'),indent=1)
    json.dump({a:sorted(v) for a,v in IMM.items()},open('/home/user/estyma_re/docs/insn_param_map.json','w'))
