import sys,time,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from emu import *
def boot(maxrounds=200,chunk=3_000_000,verbose=False):
    e=Emu();u=e.uc
    u.reg_write(UC_ARM_REG_SP,u32(0x08010000))
    e.wr(0xE000ED08,struct.pack('<I',0x08010000))
    pc=u32(0x08010004)&~1;seen=[]
    for i in range(maxrounds):
        try: u.emu_start(pc|1,0,count=chunk)
        except UcError as ex: print('ERR',ex,hex(u.reg_read(UC_ARM_REG_PC)));break
        pc=u.reg_read(UC_ARM_REG_PC)&~1;seen.append(pc)
        if e.svc: break
    return e,seen
if __name__=='__main__':
    t=time.time();e,seen=boot()
    print('svc',e.svc,[hex(x) for x in seen[-4:]],round(time.time()-t,1))
