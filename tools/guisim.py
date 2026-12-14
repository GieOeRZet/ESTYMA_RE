"""Emulacja GUI (TouchGFX) FW2213TK: GUITask w Unicorn, HLE kolejki DMA (blit/fill) i kolejek FreeRTOS; zrzut ramki LTDC do PNG."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
import struct
W,H=480,272;FBSZ=W*H*2
class Gui:
    def __init__(s,sm=None):
        s.sm=sm or Sim();s.u=s.sm.e.uc;s.ops=0;s.qr=0;s.hooks={}
        s.sm.run_estyma(2000)
        s.ctx=s.u.context_save()
        u=s.u
        u.hook_add(UC_HOOK_CODE,s._qr,begin=0x080673b4,end=0x080673b5)
        u.hook_add(UC_HOOK_CODE,s._enq,begin=0x08066df0,end=0x08066df1)
        s.pc=None
    def _qr(s,uc,a,sz,ud):
        s.qr+=1
        uc.reg_write(UC_ARM_REG_R0,1);uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
    def _enq(s,uc,a,sz,ud):
        p=uc.reg_read(UC_ARM_REG_R1);b=bytes(uc.mem_read(p,25))
        op,src,dst,ns,nl,ss,ds,col=struct.unpack_from('<IIIHHHHI',b,0);alpha=b[24]
        s.ops+=1
        try:
            if op==1:
                for y in range(nl):
                    uc.mem_write(dst+y*ds*2,bytes(uc.mem_read(src+y*ss*2,ns*2)))
            elif op==2:
                row=struct.pack('<H',col&0xffff)*ns
                for y in range(nl): uc.mem_write(dst+y*ds*2,row)
        except UcError as e: print('dma op err',op,hex(src),hex(dst),ns,nl)
        uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
    def start(s):
        s.u.context_restore(s.ctx);s.u.reg_write(UC_ARM_REG_LR,0x08001001);s.pc=0x08072c8b|1
    def run(s,n):
        try: s.u.emu_start(s.pc,0x08001000,count=n)
        except UcError as e: print('ERR',e,hex(s.u.reg_read(UC_ARM_REG_PC)))
        s.pc=s.u.reg_read(UC_ARM_REG_PC)|1
    def fb(s,addr=None):
        a=addr or s.sm.e.u32(0x40016800+0xAC)
        return bytes(s.u.mem_read(a,FBSZ))
    def png(s,path,addr=None):
        from PIL import Image
        d=s.fb(addr);px=struct.unpack('<%dH'%(W*H),d)
        im=Image.new('RGB',(W,H));im.putdata([(((p>>11)&31)*255//31,((p>>5)&63)*255//63,(p&31)*255//31) for p in px]);im.save(path)
if __name__=='__main__':
    g=Gui();g.start()
    for i in range(int(sys.argv[1])): g.run(20_000_000)
    print('ops',g.ops,'q',g.qr,'pc',hex(g.pc),'fb',hex(g.sm.e.u32(0x40016800+0xAC)))
    g.png('/tmp/f0.png',0xc0000000);g.png('/tmp/f1.png',0xc003fc00)
