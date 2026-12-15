"""Argumenty SetPower (0x08063E48) w stanie 5: r1=PID, r2=Min, r3=pulap; odbiornik wirtualny 0x300F = argv[1]. Log rozkladu wywolan i BO+0x276."""
import sys,struct,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
C=collections.Counter()
def h(uc,a,s,ud):
    if a==0x8063e48: C[(uc.reg_read(UC_ARM_REG_R1)&0xffff,uc.reg_read(UC_ARM_REG_R2)&0xffff,uc.reg_read(UC_ARM_REG_R3)&0xffff)]+=1
u.hook_add(UC_HOOK_CODE,h,begin=0x8063e00,end=0x8063e60)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65);sm.sdo_write(12303,int(sys.argv[1]))
def tk(T):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,1)
t=0
while u.mem_read(BO+0x11c,1)[0]!=5 and t<1200: tk(40);t+=1
sm.sdo_write(10655,0);C.clear()
for i in range(240):
    tk(70)
print('argv',sys.argv[1],'wywolania (PID,Min,cap):',C.most_common(8),'BO+0x276',int.from_bytes(bytes(u.mem_read(BO+0x276,2)),'little'),'moc',sm.sdo_read(16389),flush=True)
