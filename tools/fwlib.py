"""Wspolna biblioteka: wczytanie obrazu (baza 0x08000000), wyszukiwanie wskaznikow, disasm."""
import struct, re
BASE=0x08010000  # ustalone: PendSV @plik 0x58118 <-> wektor 0x08068119
PATH='/home/user/estyma_re/analiza/FW2213TK_kopia.bin'
D=open(PATH,'rb').read()
def u32(a): return struct.unpack_from('<I',D,a-BASE)[0]
def u16(a): return struct.unpack_from('<H',D,a-BASE)[0]
def cstr(a,n=200):
    o=a-BASE; e=D.find(b'\0',o,o+n); return D[o:e].decode('latin1')
def refs_to(val):
    """offsety (adresy) slow 4B zawierajacych val, wyrownane do 4"""
    p=struct.pack('<I',val); out=[];i=0
    while True:
        i=D.find(p,i)
        if i<0:break
        if i%4==0: out.append(BASE+i)
        i+=1
    return out
def dis(a,n=40,size=None):
    from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB,CS_MODE_MCLASS
    md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS)
    code=D[a-BASE:a-BASE+(size or n*4)]
    r=[]
    for i in md.disasm(code,a):
        r.append(f'{i.address:08x}: {i.mnemonic} {i.op_str}')
        if len(r)>=n:break
    return r

def lit_users(slot_val_or_addr, is_value=True):
    """funkcje/instrukcje ldr rX,[pc,#i] ladujace dana wartosc (literal) - zwraca adresy instrukcji"""
    import re
    from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB,CS_MODE_MCLASS
    md=Cs(CS_ARCH_ARM,CS_MODE_THUMB|CS_MODE_MCLASS);md.skipdata=True
    out=[]
    for slot in refs_to(slot_val_or_addr):
        lo=max(BASE,slot-0x400)
        for i in md.disasm(D[lo-BASE:slot-BASE+4],lo):
            m=re.match(r'(r\d+), \[pc, #(0x[0-9a-f]+|\d+)\]',i.op_str)
            if m and i.mnemonic.startswith('ldr') and ((i.address+4)&~3)+int(m.group(2),0)==slot: out.append(i.address)
    return sorted(set(out))

def func_start(a,limit=0x1000):
    """przyblizony poczatek funkcji: cofanie do 'push {...lr}' (T1 0xb5xx lub T2 e92d....)"""
    x=a&~1
    while x>a-limit:
        h=u16(x)
        if (h&0xfe00)==0xb400 and (h&0x100): return x   # push {.., lr}
        if h==0xe92d and u16(x+2)&0x4000: return x
        x-=2
    return None
