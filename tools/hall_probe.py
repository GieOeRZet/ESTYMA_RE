"""Runda 87: 0x299D HALL Activated - regulacja obrotow dmuchawy (0x080258D8) i alarm 201 (0x08025A0A).
argv: hall(0/1) [kroki]. Start palnika jak state67_probe; loguje stan, 0x2254, 0x299C, flaga BO+0x60, alarmy."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R1
sm=Sim();u=sm.e.uc;AL=[]
u.hook_add(UC_HOOK_CODE,lambda uc,a,s,d:AL.append((sm.t//1000,uc.reg_read(UC_ARM_REG_R1))),begin=0x08025198,end=0x08025198)
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC,UC_ARM_REG_LR
EV=[]
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
hall=int(sys.argv[1]);N=int(sys.argv[2]) if len(sys.argv)>2 else 300
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
sm.sdo_write(0x299D,hall);print('0x299D =',sm.sdo_read(0x299D),flush=True)
def tk(T=30):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk()
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]));sm.sdo_write(10655,0)  # 0x299F Burning type = 0 pellet
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,sz,v,d:EV.append((sm.t//1000,'stan',v&0xff,hex(uc.reg_read(UC_ARM_REG_PC)))),begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,d:EV.append((sm.t//1000,'alarm10_call')),begin=0x08063840,end=0x08063840)
u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,d:EV.append((sm.t//1000,'hold',uc.reg_read(0x42 if False else UC_ARM_REG_R0))),begin=0x08063918,end=0x08063918)
u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,d:EV.append((sm.t//1000,'kasuj',uc.reg_read(UC_ARM_REG_R1))) if uc.reg_read(UC_ARM_REG_R1)==201 else None,begin=0x08025104,end=0x08025104)
u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,d:EV.append((sm.t//1000,'reset_flagi_A46')),begin=0x08025A46,end=0x08025A46)
u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,d:EV.append((sm.t//1000,'do_0 LR',hex(uc.reg_read(UC_ARM_REG_LR)))),begin=0x08063690,end=0x08063690)
prev=None
for i in range(N):
    tk()
    T=BO+0x48
    row=(u.mem_read(BO+0x11c,1)[0],sm.sdo_read(0x2254),struct.unpack('<H',bytes(u.mem_read(T+0xC,2)))[0],u.mem_read(BO+0x60,1)[0],
         struct.unpack('<H',bytes(u.mem_read(T+0x1A,2)))[0]//100,hex(struct.unpack('<I',bytes(u.mem_read(T+0x1C,4)))[0]))
    if row!=prev: print(i,'stan=%d dmuch=%s rpm=%d flaga60=%d licz/100=%d czujnik=%s'%row,flush=True);prev=row
ev2=[];[ev2.append(e) for e in EV if not ev2 or ev2[-1][1:]!=e[1:]];print('zdarzenia:',ev2[:40])
print('alarmy (pierwsze wystapienie):',sorted({k:t for t,k in reversed(AL)}.items()))
