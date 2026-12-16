"""Runda 85: czas alarmu 80+n (przekroczenie temp. maks. obiegu CO) - 120 s czy 20 min?"""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from probe_base import *
import multiprocessing as mp
def run(sc):
    name,co1,steps=sc
    p=Probe(cfg={0x2105:1,0x22A5:1,0x2142:0,0x2146:40},mods=(0x56,))
    p.set(co1=co1,boiler=70.0)
    t0=p.sm.t;res=[]
    for k in range(steps):
        p.step()
        if k%100==0: res.append((k,p.rd(0x22AD),p.mem(0x20020916,2).hex()))
    al=[(round((t-t0)/1000),s,c) for t,s,c in p.alarms if c in (24,80)]
    return name,al,res[:3]
if __name__=='__main__':
    for o in mp.Pool(2).map(run,[('co95',95.0,1400),('co45',45.0,200)]): print(o,flush=True)
