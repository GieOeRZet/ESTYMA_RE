"""Podsluch ramek CAN w emulatorze: hak na CanSend (0x0807e59c): r1 = {u16 id; u8 dlc; u8 data[8]}."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from boot import *
SEND=0x0807e59c
def attach(e,frames):
    def h(uc,addr,size,ud):
        if addr==SEND:
            p=uc.reg_read(UC_ARM_REG_R1);b=bytes(uc.mem_read(p,11))
            frames.append((struct.unpack('<H',b[:2])[0],b[2],b[3:11],uc.reg_read(UC_ARM_REG_LR)))
            uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)&~1)  # return
    e.uc.hook_add(UC_HOOK_CODE,h,begin=SEND,end=SEND+1)
def fmt(f): return f'id={f[0]:03x} dlc={f[1]} data={f[2].hex(" ")} (lr={f[3]:#x})'
if __name__=='__main__':
    e,_=boot();fr=[];attach(e,fr)
    reg=0x20008d84
    for i in range(3):
        try: e.call(0x0802117c,(reg,),maxins=3_000_000)
        except UcError as ex: print('ERR',ex);break
    print(len(fr))
    for f in fr[:40]: print(fmt(f))
