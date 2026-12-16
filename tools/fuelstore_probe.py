"""Runda 86: dodatkowy magazyn paliwa (0x3525): start napelniania, sekwencja silnikow, cykle, alarm 150, czujnik pelnego."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from probe_base import *
import multiprocessing as mp
def run(sc):
    name,full_at,words,steps=sc
    p=Probe(cfg={0x3525:1,0x3508:0,0x3509:0,0x352B:5,0x3600:135,0x3601:40},mods=(0x56,0x7F))
    out=[];t0=p.sm.t
    for k in range(steps):
        if full_at is not None and k>=full_at:
            p.sm.inject(0x1FF,struct.pack('<4H',*words))
        p.step()
        st=(p.mem(0x2002450A)[0],p.out(0x27F,0,0x02),p.out(0x27F,0,0x04),tuple(p.mem(0x2002223E,4)),p.mem(0x20022280,3).hex(),p.rd(0x3601))
        if not out or out[-1][1:]!=st: out.append((k,)+st)
    al=[(round((t-t0)/1000),s,c) for t,s,c in p.alarms if c in (150,151)]
    return name,out,al
if __name__=='__main__':
    sc=[('bez_czujnika',None,None,420),('pelny_w0',100,(1,0,0,0),260),('pelny_wszystkie',100,(1,1,1,1),260)]
    for o in mp.Pool(3).map(run,sc):
        print(o[0]);[print('  ',x) for x in o[1][:60]];print('  alarmy',o[2][:6],flush=True)
