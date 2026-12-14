"""Mini-HLE FreeRTOS: uruchamia petle zadania aplikacji (EstymaTask 0x08072C94) w emulatorze.
vTaskDelayUntil (0x080677C2) zastapione: przesuwa prev i licznik ticków, zwraca natychmiast. Zbiera ramki TX z czasem symulacji."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from canlog import *
DELAYUNTIL=0x080677c2
TICKBASE=u32(((0x080677de+4)&~3)+0x570)
class Sim:
    def __init__(s):
        s.e,_=boot();s.frames=[];s.t=0;s.stop=False
        s.tick_addr=TICKBASE+0x3c
        u=s.e.uc
        def send_hook(uc,addr,size,ud):
            p=uc.reg_read(UC_ARM_REG_R1);b=bytes(uc.mem_read(p,11))
            s.frames.append((s.t,struct.unpack('<H',b[:2])[0],b[2],b[3:11]))
            uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
        u.hook_add(UC_HOOK_CODE,send_hook,begin=SEND,end=SEND+1)
        def delay_hook(uc,addr,size,ud):
            pa=uc.reg_read(UC_ARM_REG_R0);inc=uc.reg_read(UC_ARM_REG_R1)
            prev=struct.unpack('<I',bytes(uc.mem_read(pa,4)))[0];new=(prev+inc)&0xffffffff
            uc.mem_write(pa,struct.pack('<I',new));uc.mem_write(s.tick_addr,struct.pack('<I',new))
            s.t=new
            if s.t>=s.t_end: uc.emu_stop(); s.stop=True
            else: uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
        u.hook_add(UC_HOOK_CODE,delay_hook,begin=DELAYUNTIL,end=DELAYUNTIL+1)
    def run_estyma(s,ticks=1000,maxins=400_000_000):
        s.t_end=s.t+ticks
        u=s.e.uc
        u.reg_write(UC_ARM_REG_LR,0x08001001)
        try: u.emu_start(0x08072c94|1,0x08001000,count=maxins)
        except UcError as ex: print('ERR',ex,hex(u.reg_read(UC_ARM_REG_PC)))
if __name__=='__main__':
    sm=Sim();sm.run_estyma(int(sys.argv[1]) if len(sys.argv)>1 else 1000)
    print('t',sm.t,'frames',len(sm.frames))
    import collections
    c=collections.Counter((f[1],f[3].hex(' ')) for f in sm.frames)
    for (i,d),n in sorted(c.items())[:60]: print(f'{i:03x} {d} x{n}')
