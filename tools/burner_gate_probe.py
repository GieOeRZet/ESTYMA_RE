"""Sonda łańcucha bram uruchamiajacych palnik: SDO write "Burning type" (10655) -> BO+0x1C4,
nastepnie sprawdzenie mode(BO+0xF2)/+0x15a/+0x1CB wymaganych do wejscia w burner_fireup (0x80631c6).
Patrz: docs/LOGIKA_PALNIKA.md, sekcja "Kolejna bariera znaleziona"."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
BO=0x20020c4c

def probe(skip_mode_overwrite=False, ticks=30000, step=3000):
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b, bytes([1]))       # boiler on/off=1
    u.mem_write(0x200210b6, struct.pack('<H',80))  # manual temp 80C
    u.mem_write(0x20020f50, struct.pack('<h',200)) # measured temp 20.0C
    if skip_mode_overwrite:
        def skip(uc,addr,size,ud): uc.reg_write(UC_ARM_REG_PC,(addr+4)|1)
        u.hook_add(UC_HOOK_CODE, skip, begin=0x8068c72, end=0x8068c72+4)
    sm.run_estyma(2500)
    u.mem_write(BO+0xf2, bytes([3]))   # mode=3 (wariant wymagany przez handler stanu 0)
    u.mem_write(BO+0x1cb, bytes([0]))  # odblokowanie
    u.mem_write(BO+0x15a, bytes([0]))
    sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))  # "Burning type" przez prawdziwa ramke SDO 0x604
    out=[]
    for i in range(ticks//step):
        sm.run_estyma(step)
        out.append((sm.t, u.mem_read(BO+0x11c,1)[0], u.mem_read(BO+0xf2,1)[0],
                     u.mem_read(BO+0x1c4,1)[0], sm.sdo_read(8788)))
    return out

if __name__=='__main__':
    print('bez pomijania nadpisania mode:')
    for row in probe(False, 9000): print(row)
    print('z pomijaniem 0x8068c72 (diagnostyka):')
    for row in probe(True, 9000): print(row)
