"""Mini-HLE FreeRTOS: uruchamia petle zadania aplikacji (EstymaTask 0x08072C94) w emulatorze.
vTaskDelayUntil (0x080677C2) zastapione: przesuwa prev i licznik ticków, zwraca natychmiast. Zbiera ramki TX z czasem symulacji."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from canlog import *
import os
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
            uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
            if s.t>=s.t_end: uc.emu_stop(); s.stop=True
        u.hook_add(UC_HOOK_CODE,delay_hook,begin=DELAYUNTIL,end=DELAYUNTIL+1)
    started=False
    def run_estyma(s,ticks=1000,maxins=4_000_000_000):
        s.t_end=s.t+ticks
        u=s.e.uc
        if not s.started:
            u.reg_write(UC_ARM_REG_LR,0x08001001);pc=0x08072c94|1;s.started=True
        else: pc=u.reg_read(UC_ARM_REG_PC)|1
        # count>0 dokleja licznik do KAZDEJ instrukcji (~3x wolniej); zatrzymanie i tak robi delay_hook (emu_stop).
        # EMU_COUNT=1 przywraca stary limit instrukcji (bezpiecznik na zawieszenie).
        cnt=maxins if os.environ.get('EMU_COUNT','0')=='1' else 0
        try: u.emu_start(pc,0x08001000,count=cnt,timeout=int(os.environ.get('EMU_TIMEOUT_S','600'))*1000000)
        except UcError as ex: print('ERR',ex,hex(u.reg_read(UC_ARM_REG_PC)))
    def inject(s,fid,data,dlc=8):
        """wstrzykuje ramke RX miedzy krokami (zachowuje kontekst zadania)"""
        u=s.e.uc;ctx=u.context_save()
        fr=struct.pack('<HB',fid,dlc)+bytes(data).ljust(8,b'\0')+b'\0'
        try: s.e.call(0x08073b80,struct.unpack('<3I',fr),maxins=500000)
        except UcError: pass
        u.context_restore(ctx)
    def sdo_write(s,idx,val): s.inject(0x604,bytes([0x23,idx&255,idx>>8,1])+struct.pack('<I',val&0xffffffff))
    def sdo_read(s,idx):
        n=len(s.frames);s.inject(0x604,bytes([0x40,idx&255,idx>>8,1,0,0,0,0]))
        for f in s.frames[n:]:
            if f[1]==0x584 and f[3][1:3]==bytes([idx&255,idx>>8]): return struct.unpack('<I',f[3][4:8])[0]
if __name__=='__main__':
    sm=Sim();sm.run_estyma(int(sys.argv[1]) if len(sys.argv)>1 else 1000)
    print('t',sm.t,'frames',len(sm.frames))
    import collections
    c=collections.Counter((f[1],f[3].hex(' ')) for f in sm.frames)
    for (i,d),n in sorted(c.items())[:60]: print(f'{i:03x} {d} x{n}')
