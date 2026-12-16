"""Sciezka PELLET (Burning type 0, bez zewnetrznego zadania): mode z kotla steruje maszyna stanow.
argv: t_plomien_start(s, -1=nigdy; env FREL=n: plomien n s po wejsciu w stan 1) t_temp_up(s, -1=nigdy) liczba_krokow
Log: zmiany stanu + co 30 s: dmuchawa, zapalarka(8787), podajniki(8785/8786), moc, PID, mode, alarmy."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
tf=int(sys.argv[1]);tu=int(sys.argv[2]);N=int(sys.argv[3])
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
def tk(T,flame):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if flame else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
import os,csv
PS=os.environ.get('PRESET')
if PS:
    rows=list(csv.reader(open('/home/user/estyma_re/docs/presety_modeli.csv'),delimiter=';'))
    col=rows[0].index(PS)
    for r in rows[1:]:
        if r[col]!='':
            try: sm.sdo_write(int(r[0],16),int(r[col]))
            except Exception as e: print('preset err',r[0],e)
    print('preset',PS,'zastosowany',flush=True)
for _ in range(5): tk(30,0)
if __import__("os").environ.get("HOFF"): sm.sdo_write(8849,int(__import__("os").environ["HOFF"]))
for kv in filter(None,__import__("os").environ.get("SETP","").split(",")):
    k,v=kv.split("=");print("SETP",k,v,sm.sdo_write(int(k,0),int(v)),flush=True)
BT=int(__import__("os").environ.get("BT","0"))
if BT: sm.sdo_write(10655,BT)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
prev=-1;T=30;t1=None;FREL=int(__import__('os').environ.get('FREL','-1'))   # FREL: plomien FREL s po pierwszym wejsciu w stan 1
for t in range(N):
    if tu>=0 and t>=tu and not (int(__import__('os').environ.get('TDN','-1'))>=0 and t>=int(__import__('os').environ['TDN'])): T=min(float(__import__("os").environ.get("TMAX","80")),T+float(__import__("os").environ.get("TSTEP","0.05")))
    if int(__import__('os').environ.get('TDN','-1'))>=0 and t>=int(__import__('os').environ['TDN']): T=max(30,T-0.2)
    fl = tf>=0 and t>=tf and t<int(__import__("os").environ.get("FOFF","1000000000"))
    if FREL>=0: fl = t1 is not None and t>=t1+FREL and t<int(__import__("os").environ.get("FOFF","1000000000"))
    tk(T,fl)
    s=u.mem_read(BO+0x11c,1)[0]
    if s==1 and t1 is None: t1=t
    if s!=prev: print('t=%d stan %d -> dmuchawa %d'%(t,s,sm.sdo_read(0x4007)),'mode',u.mem_read(BO+0xf2,1)[0],'T8193',sm.sdo_read(8193),'zad8196',sm.sdo_read(8196),'hOn',sm.sdo_read(8712),'hOff',sm.sdo_read(8849),'alarmy',sm.sdo_read(16400),sm.sdo_read(16401),'proby268',u.mem_read(BO+0x268,1)[0],flush=True);prev=s
    g=sm.sdo_read(8822)
    if g!=globals().get('pg'): print('  grate8822',t,g,flush=True); pg=g
    if t%60==0: print(' ',t,'s%d'%s,'T=%.1f'%T,'dm',sm.sdo_read(0x4007),'zap',sm.sdo_read(8787),'p1',sm.sdo_read(8785),'p2',sm.sdo_read(8786),'moc',sm.sdo_read(16389),'PID',sm.sdo_read(0x4006),'mode',u.mem_read(BO+0xf2,1)[0],'jas',sm.sdo_read(8784),flush=True)
