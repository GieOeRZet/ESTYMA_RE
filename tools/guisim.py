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
        s.pc=None;s.touch=None;s.tids=[]
        u.hook_add(UC_HOOK_MEM_READ,s._txr,begin=0x080697b8,end=0x080697b8+3960*4-1)
        s.p2id={};s.drawn=[]
        for i in range(3960): s.p2id[s.sm.e.u32(0x080697b8+4*i)]=i%495
        u.hook_add(UC_HOOK_MEM_READ,s._str,begin=0x08074a2c,end=0x080a60b8)
        u.hook_add(UC_HOOK_CODE,s._i2c,begin=0x08072280,end=0x08072281)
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
        except UcError as e: s.dmaerr=getattr(s,'dmaerr',0)+1
        uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
    def _str(s,uc,acc,addr,size,val,ud):
        k=s.p2id.get(addr)
        if k is not None: s.drawn.append(k)
    def _txr(s,uc,acc,addr,size,val,ud):
        k=(addr-0x080697b8)//4;s.tids.append(k%495)
    def _i2c(s,uc,a,sz,ud):
        buf=uc.reg_read(UC_ARM_REG_R2);s.i2c=getattr(s,'i2c',0)+1
        if s.touch: x,y=s.touch;x=x*8//3+1;y=y*1000//354+1;d=bytes([0x80|(x>>8)&0x3f,x&255,(y>>8)&0x3f,y&255])
        else: d=bytes([0xc0,0,0xff,0xff])
        uc.mem_write(buf,d)
        uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
    def tap(s,x,y,down=3,after=6,chunk=4_000_000):
        s.touch=(x,y)
        for i in range(down): s.run(chunk)
        s.touch=None
        for i in range(after): s.run(chunk)
    def swipe(s,x1,y1,x2,y2,steps=8,chunk=3_000_000,after=6):
        for i in range(steps+1):
            s.touch=(x1+(x2-x1)*i//steps,y1+(y2-y1)*i//steps);s.run(chunk)
        s.touch=None
        for i in range(after): s.run(chunk)
    def settle(s,n=6,chunk=6_000_000):
        for i in range(n): s.run(chunk)
    def shot(s,path):
        s.png(path,0xc0000000)
    REG=[(0x20000000,0x40000),(0x10000000,0x10000),(0xC0000000,0x100000),(0x40024000,0x1000),(0x40016800,0x400)]
    def snap(s):
        return (s.u.context_save(),[bytes(s.u.mem_read(a,n)) for a,n in s.REG],s.pc,s.touch)
    def restore(s,sn):
        s.u.context_restore(sn[0])
        for (a,n),b in zip(s.REG,sn[1]): s.u.mem_write(a,b)
        s.pc,s.touch=sn[2],sn[3]
    def fbhash(s):
        import zlib
        d=s.fb(0xc0000000);rows=[d[y*960+160:(y+1)*960] for y in range(0,40)]+[d[y*960:(y+1)*960] for y in range(40,272)]
        return zlib.crc32(b''.join(rows))
    def settle2(s,chunk=4_000_000,maxn=14,same=2):
        h=None;k=0
        for i in range(maxn):
            s.run(chunk);n=s.fbhash()
            if n==h:
                k+=1
                if k>=same: return i
            else: k=0;h=n
        return maxn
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
