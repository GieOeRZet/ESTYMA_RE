"""Runda 69: testy serwisowe wyjść palnika z modułem IO BIG obecnym; kocioł wyłączony (0x2005=0) i włączony.
argv: param wartosc boiler_on. Wypisuje zmiany ramek RPDO (0x2xx-0x5xx) po zapisie testu oraz stan palnika."""
import sys,struct,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
import multiprocessing as mp
def run(a):
    par,val,on=a
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
    sm.sdo_write(0x2005,on)
    for kv in filter(None,os.environ.get('CFG','').split(',')):
        k,v=kv.split('=');sm.sdo_write(int(k,0),int(v))
    def tk():
        sm.inject(0x756,b'\x05',1);sm.inject(0x701,b'\x05',1)
        if os.environ.get('MODS'):
            for n in [0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x78,0x7d,0x7e,0x7f,0x6f,0x70,0x71]: sm.inject(0x700+n,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(300),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        sm.run_estyma(1000,maxins=4_000_000_000)
    for _ in range(8): tk()
    if os.environ.get('ST0'): u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
    for kv in filter(None,os.environ.get('PRE','').split(',')):
        k,v=kv.split('=');sm.sdo_write(int(k,0),int(v))
    out=[];last={};n0=len(sm.frames)
    for t in range(40):
        if t==3: sm.sdo_write(par,val)
        tk()
        fr={}
        for _,i,d,dat in sm.frames[n0:]:
            if 0x200<=i<0x600 and (i&0x7f) in (0x56,0x01,0x7d,0x7e,0x7f,0x78,0x45,0x40,0x41,0x42,0x43): fr[hex(i)]=bytes(dat[:4]).hex()
        n0=len(sm.frames);ch={k:v for k,v in fr.items() if last.get(k)!=v};last.update(fr)
        if ch and (t>=3 or os.environ.get('BASE')): out.append((t,u.mem_read(BO+0x11c,1)[0],sm.sdo_read(par),ch))
    return (hex(par),val,on,out)
if __name__=='__main__':
    J=[(int(x.split(':')[0],0),int(x.split(':')[1]),int(x.split(':')[2])) for x in sys.argv[1:]] or [(p,2,o) for o in (0,1) for p in (0x2284,0x2283,0x2259,0x2295,0x2279)]
    for r in mp.Pool(3).imap(run,J):
        print(r[:3]);[print('   ',x) for x in r[3][:12]]
        sys.stdout.flush()
