import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
for o in (0,4,8):
    print(hex(o),hex(struct.unpack('<I',bytes(u.mem_read(BO+o,4)))[0]))
