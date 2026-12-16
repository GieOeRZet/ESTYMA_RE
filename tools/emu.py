"""Emulator Unicorn dla FW2213TK (STM32F4, Cortex-M4). Mapuje flash 0x08010000, RAM, CCM, peryferia jako RAM
z hakami (RCC ready). Pozwala uruchomic Reset (init danych __main), a potem dowolne funkcje."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from unicorn import *
from unicorn.arm_const import *
from fwlib import *
import struct,os
MMIO=os.environ.get('EMU_MMIO','0')=='1'  # opcja: peryferia przez mmio_map (~25% szybciej), ALE przebieg nie jest identyczny (petla RCC_BDCR 0x08028AF4) - domyslnie wylaczone
class Emu:
    def __init__(s):
        s.uc=Uc(UC_ARCH_ARM,UC_MODE_THUMB|UC_MODE_MCLASS)
        try: s.uc.ctl_set_cpu_model(UC_CPU_ARM_CORTEX_M4)
        except Exception as e: print('cpu model',e)
        u=s.uc
        u.mem_map(0x08010000,0x1f0000);u.mem_write(0x08010000,D)
        u.mem_map(0x08000000,0x10000)           # bootloader (pusty)
        if os.environ.get('EMU_EE_FF','1')=='1':
            # strony emulacji EEPROM (ST EE: 0x08008000 / 0x0800C000): stan skasowany 0xFF, strona 0 = VALID (0x0000).
            # Przy zerach funkcja 0x08024C58 przeszukiwala cala strone przy kazdym zapisie (70% czasu emulacji).
            # Zweryfikowane: identyczne wartosci 639 parametrow po starcie i po 20 s (runda 83).
            u.mem_write(0x08008000,b'\xff'*0x8000);u.mem_write(0x08008000,b'\x00\x00')
        u.mem_map(0x20000000,0x40000);u.mem_map(0x10000000,0x10000)
        s.mmio=MMIO
        if MMIO:
            s.pmem=bytearray(0x2000000)   # pamiec peryferiow 0x40000000-0x41FFFFFF
            u.mmio_map(0x40000000,0x2000000,s._mr,None,s._mw,None)
        else:
            u.mem_map(0x40000000,0x2000000)  # peryferia (RAM)
        u.mem_map(0xE0000000,0x100000);u.mem_map(0x1FFF0000,0x10000);u.mem_write(0x1FFF7A10,bytes(range(0x11,0x1d)))
        u.mem_map(0xA0000000,0x1000);u.mem_map(0xC0000000,0x800000);u.mem_map(0xD0000000,0x800000)
        u.mem_map(0x60000000,0x10000);u.mem_map(0x90000000,0x10000)
        s.log=[];s.svc=0;s.spin={};s.periph_reads=[]
        if MMIO:
            u.mmio_map(0x42000000,0x2000000,lambda uc,o,sz,d:s._bb_rd(0x42000000+o),None,lambda uc,o,sz,v,d:s._bb_wr(0x42000000+o,v),None)
            u.mmio_map(0x22000000,0x2000000,lambda uc,o,sz,d:s._bb_rd(0x22000000+o),None,lambda uc,o,sz,v,d:s._bb_wr(0x22000000+o,v),None)
        else:
            u.mem_map(0x42000000,0x2000000);u.mem_map(0x22000000,0x2000000)
            u.hook_add(UC_HOOK_MEM_WRITE,s._bbw,begin=0x42000000,end=0x43ffffff)
            u.hook_add(UC_HOOK_MEM_WRITE,s._bbw,begin=0x22000000,end=0x23ffffff)
            u.hook_add(UC_HOOK_MEM_READ,s._bbr,begin=0x42000000,end=0x43ffffff)
            u.hook_add(UC_HOOK_MEM_READ,s._bbr,begin=0x22000000,end=0x23ffffff)
            u.hook_add(UC_HOOK_MEM_WRITE,s._w,begin=0x40023800,end=0x40023bff)
            u.hook_add(UC_HOOK_MEM_READ,s._pr,begin=0x40000000,end=0x5fffffff)
        u.hook_add(UC_HOOK_INTR,s._intr)
        u.hook_add(UC_HOOK_MEM_READ_UNMAPPED|UC_HOOK_MEM_WRITE_UNMAPPED|UC_HOOK_MEM_FETCH_UNMAPPED,s._unm)
    # --- tryb MMIO: peryferia w bytearray, logika identyczna jak w hakach (_w, _pr, _bbw, _bbr) ---
    def _pget(s,a,n): o=a-0x40000000; return int.from_bytes(s.pmem[o:o+n],'little')
    def _pset(s,a,n,v): o=a-0x40000000; s.pmem[o:o+n]=(v&((1<<(8*n))-1)).to_bytes(n,'little')
    def _mr(s,uc,off,size,ud):
        a=0x40000000+off
        if a not in (0x40023800,0x40023808):
            pc=uc.reg_read(UC_ARM_REG_PC);k=(pc,a);n=s.spin.get(k,0)+1;s.spin[k]=n
            if n>50: s._pset(a,size,0xffffffff if (n//50)%2==1 else 0)
        return s._pget(a,size)
    def _rcc(s,v):
        if v&(1<<16): v|=1<<17
        if v&(1<<24): v|=1<<25
        if v&(1<<26): v|=1<<27
        if v&(1<<28): v|=1<<29
        if v&1: v|=2
        return v
    def _mw(s,uc,off,size,val,ud):
        # jak w trybie hakow: hak _w dzialal PRZED zapisem, wiec zwykly zapis go nadpisywal -> zwykly RAM
        s._pset(0x40000000+off,size,val)
    def _bb_rd(s,addr):
        wa,bit=s._bbdec(addr)
        if wa>=0x40000000:
            v=(s._pget(wa,4)>>bit)&1
            # tryb hakow: _pr obejmowal tez alias 0x42000000 (przelaczanie petli oczekiwania)
            pc=s.uc.reg_read(UC_ARM_REG_PC);k=(pc,addr);n=s.spin.get(k,0)+1;s.spin[k]=n
            if n>50: v=0xffffffff if (n//50)%2==1 else 0
            return v
        return (struct.unpack('<I',bytes(s.uc.mem_read(wa,4)))[0]>>bit)&1
    def _bb_wr(s,addr,val):
        wa,bit=s._bbdec(addr)
        if wa>=0x40000000:
            cur=s._pget(wa,4);v=((cur|(1<<bit)) if (val&1) else (cur&~(1<<bit)))&0xffffffff
            if wa==0x40023800: v=s._rcc(v)
            s._pset(wa,4,v)
        else:
            cur=struct.unpack('<I',bytes(s.uc.mem_read(wa,4)))[0];v=((cur|(1<<bit)) if (val&1) else (cur&~(1<<bit)))&0xffffffff
            s.uc.mem_write(wa,struct.pack('<I',v))
    @staticmethod
    def _bbdec(addr):
        ab=0x42000000 if addr>=0x40000000 else 0x22000000
        bb=0x40000000 if ab==0x42000000 else 0x20000000
        off=addr-ab;return bb+((off>>5)&~3),(off>>2)&0x1f
    def _bbw(s,uc,access,addr,size,val,ud):
        wa,bit=s._bbdec(addr);cur=struct.unpack('<I',bytes(uc.mem_read(wa,4)))[0]
        v=(cur|(1<<bit)) if (val&1) else (cur&~(1<<bit));v&=0xffffffff
        uc.mem_write(wa,struct.pack('<I',v))
        if wa==0x40023800: s._w(uc,0,wa,4,v,None)
    def _bbr(s,uc,access,addr,size,val,ud):
        wa,bit=s._bbdec(addr);cur=struct.unpack('<I',bytes(uc.mem_read(wa,4)))[0]
        uc.mem_write(addr&~3,struct.pack('<I',(cur>>bit)&1))
    def _w(s,uc,access,addr,size,val,ud):
        # RCC: odbicie ready
        if addr==0x40023800:
            v=val&0xffffffff
            if v&(1<<16): v|=1<<17
            if v&(1<<24): v|=1<<25
            if v&(1<<26): v|=1<<27
            if v&(1<<28): v|=1<<29
            if v&1: v|=2
            uc.mem_write(addr,struct.pack('<I',v)); 
        elif addr==0x40023808:
            v=val&0xffffffff; v=(v&~0xc)|((v&3)<<2); uc.mem_write(addr,struct.pack('<I',v))
    def _pr(s,uc,access,addr,size,val,ud):
        # petla oczekiwania: ten sam PC czyta ten sam adres wielokrotnie -> przelaczaj 0/0xFFFFFFFF
        pc=uc.reg_read(UC_ARM_REG_PC);k=(pc,addr);n=s.spin.get(k,0)+1;s.spin[k]=n
        if n>50 and addr not in (0x40023800,0x40023808):
            v=0xffffffff if (n//50)%2==1 else 0
            uc.mem_write(addr,struct.pack('<I',v)[:4] if size>=4 else struct.pack('<I',v)[:size])
    def _intr(s,uc,no,ud):
        s.svc+=1; s.last_intr=no; uc.emu_stop()
    def _unm(s,uc,acc,addr,size,val,ud):
        # bit-band (0x42000000 -> 0x40000000, 0x22000000 -> 0x20000000)
        for ab,bb in ((0x42000000,0x40000000),(0x22000000,0x20000000)):
            if ab<=addr<ab+0x2000000:
                off=addr-ab;pa=bb+(off>>5);bit=(off>>2)&7|((off>>2)&0x18 and 0)
                bit=(off>>2)&0x1f  # numer bitu 0..31 w slowie
                wa=bb+((off>>5)&~3);bit=((off>>2)&0x1f)
                cur=struct.unpack('<I',bytes(uc.mem_read(wa,4)))[0]
                if acc in (UC_MEM_WRITE_UNMAPPED,):
                    v=(cur|(1<<bit)) if (val&1) else (cur&~(1<<bit))
                    uc.mem_write(wa,struct.pack('<I',v&0xffffffff))
                    if wa==0x40023800: s._w(uc,0,wa,4,v&0xffffffff,None)
                else:
                    uc.mem_write(addr&~3,struct.pack('<I',(cur>>bit)&1)) if False else None
                return True
        print('UNMAPPED',acc,hex(addr),hex(uc.reg_read(UC_ARM_REG_PC))); return False
    def r(s,reg): return s.uc.reg_read(reg)
    def w(s,reg,v): s.uc.reg_write(reg,v)
    def rd(s,a,n):
        if s.mmio and 0x40000000<=a<0x42000000: o=a-0x40000000; return bytes(s.pmem[o:o+n])
        return bytes(s.uc.mem_read(a,n))
    def wr(s,a,b):
        if s.mmio and 0x40000000<=a<0x42000000: o=a-0x40000000; s.pmem[o:o+len(b)]=b; return
        s.uc.mem_write(a,b)
    def u32(s,a): return struct.unpack('<I',s.rd(a,4))[0]
    def call(s,addr,args=(),maxins=2_000_000,lr=0x08001001):
        u=s.uc
        for i,a in enumerate(args[:4]): u.reg_write(UC_ARM_REG_R0+i,a)
        u.reg_write(UC_ARM_REG_LR,lr)
        u.emu_start(addr|1,lr&~1,count=maxins)
        return u.reg_read(UC_ARM_REG_R0)
