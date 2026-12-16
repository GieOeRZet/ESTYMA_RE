"""Ktore parametry sa czytane przez logike (poza tabela 0x08021664 / GUI): hook odczytu na RAM kazdego parametru. argv: BT kroki"""
import sys,struct,csv,json;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
P={}
for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):
    try: a=int(r['ram'],16)
    except: continue
    if 0x20000000<=a<0x20030000: P[a]=(r['id_hex'],r['name'],r['type'])
R={}
B=int(sys.argv[3]);K=int(sys.argv[4])
items=sorted(P.items())[B*K:(B+1)*K]
def hk(uc,acc,ad,sz,v,ud):
    pc=uc.reg_read(UC_ARM_REG_PC)
    if 0x8021600<=pc<=0x8021700: return
    R.setdefault(ud,set()).add(hex(pc))
for a,(i,n,t) in items:
    sz={'u8':1,'s8':1,'u16':2,'s16':2}.get(t,4)
    u.hook_add(UC_HOOK_MEM_READ,hk,user_data=a,begin=a,end=a+sz-1)
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
bt=int(sys.argv[1]);N=int(sys.argv[2])
import os
for kv in filter(None,os.environ.get('CFG','').split(',')):
    k,v=kv.split('=');sm.sdo_write(int(k,0),int(v))
SC=os.environ.get('SC',str(bt))
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
if bt: sm.sdo_write(10655,bt)
for t in range(N): tk(30+min(60,max(0,t-700)*0.2),t>=450 and t<1150)
out={P[a][0]:{'name':P[a][1],'pcs':sorted(R[a])} for a in R}
json.dump({'read':out,'all':{v[0]:v[1] for a,v in items}},open('/tmp/dead_%s_%d.json'%(SC,B),'w'))
print('czytane',len(out),'z',len(P))
