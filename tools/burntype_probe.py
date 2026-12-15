"""Pelny cykl palnika: log co 20 s: stan, dmuchawa % (0x4007), RPM (0x299c), PID % (0x4006), moc BO+0xF0, zapalarka/podajnik (BO), plus czytniki tabeli blower char."""
import sys,struct,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ,UC_HOOK_MEM_WRITE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
R=collections.Counter();W=collections.defaultdict(collections.Counter)
u.hook_add(UC_HOOK_MEM_READ,lambda uc,a,ad,s,v,ud:R.update([hex(uc.reg_read(UC_ARM_REG_PC))]),begin=0x20020d6c,end=0x20020d75)
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,s,v,ud:W[hex(ad)].update([(hex(uc.reg_read(UC_ARM_REG_PC)),v)]),begin=0x20020c9a,end=0x20020c9a)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
def tk(T):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,int(sys.argv[3]) if len(sys.argv)>3 else 3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,int(sys.argv[1]));print('mode F2',u.mem_read(BO+0xf2,1)[0],flush=True)
for t in range(int(sys.argv[2])):
    tk(40)
    if t%30==0:
        print(t,'stan',u.mem_read(BO+0x11c,1)[0],'dmuchawa',sm.sdo_read(0x4007),'rpm',sm.sdo_read(0x299c),'PID',sm.sdo_read(0x4006),'modeF2',u.mem_read(BO+0xf2,1)[0],'1c4',u.mem_read(BO+0x1c4,1)[0],'moc',sm.sdo_read(16389),'aktywny4008',sm.sdo_read(16392),'zapal',sm.sdo_read(8787),'pod1',sm.sdo_read(8785),'pod2',sm.sdo_read(8786),flush=True)
print('czytniki char',dict(R));print('zapisy dmuchawy',{k:dict(v.most_common(8)) for k,v in W.items()})
