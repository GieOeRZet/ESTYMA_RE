"""Mapa obiektow urzadzen CAN z dyspozytora 0x08073b80 (adres obiektu, handler, bajty +8..+0x1b po inicjalizacji w emulatorze)."""
import sys,re;sys.path.insert(0,'/home/user/estyma_re/tools')
from boot import *
import cg
def objects():
    ins=[x for x in cg.INS if 0x08073b80<=x[0]<0x08073ca6];rows=[];lit=None
    for a,sz,m,o in ins:
        mm=re.match(r'r0, \[pc, #(0x[0-9a-f]+)\]',o)
        if m=='ldr' and mm: lit=u32(((a+4)&~3)+int(mm.group(1),16))
        if m=='bl': rows.append((lit,int(o[1:],16)))
    return rows
if __name__=='__main__':
    e,_=boot()
    for lit,h in objects():
        b=e.rd(lit,0x20);vt=struct.unpack('<I',b[:4])[0]
        print(f'{lit:#x} h={h:#x} vt={vt:#x} [8..0x1f]={b[8:].hex(" ")}')
