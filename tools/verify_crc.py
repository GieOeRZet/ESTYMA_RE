"""Weryfikacja trailera: STM32 HW CRC (poly 0x04C11DB7, init 0xFFFFFFFF, slowa LE, bez odbicia)
liczone po bajtach 0 .. 0x1EFFFB; porownanie z slowem pod offsetem 0x1EFFFC (adres 0x081FFFFC)."""
import struct,sys
d=open(sys.argv[1] if len(sys.argv)>1 else '/home/user/estyma_re/analiza/FW2213TK_kopia.bin','rb').read()
T=[]
for i in range(256):
    c=i<<24
    for _ in range(8): c=((c<<1)^0x04c11db7)&0xffffffff if c&0x80000000 else (c<<1)&0xffffffff
    T.append(c)
crc=0xffffffff
for (w,) in struct.iter_unpack('<I',d[:-4]):
    crc^=w
    for _ in range(4): crc=((crc<<8)&0xffffffff)^T[crc>>24]
print('policzone %08x  zapisane %08x  %s'%(crc,struct.unpack('<I',d[-4:])[0],'OK' if crc==struct.unpack('<I',d[-4:])[0] else 'ROZNE'))
