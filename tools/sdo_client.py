"""Klient SDO panelu igneoTOUCH (wezel 4): odczyt/zapis parametrow po CAN (0x604 -> 0x584).
Transport: dowolny obiekt z .request(can_id, data8) -> lista (can_id,data8) odpowiedzi. Dostarczone: EmuTransport (emulator)
oraz python-can (SocketCAN) w SocketCanTransport. Parametry: docs/parametry.csv."""
import csv,struct,os
PARAMS={}
def load(path=os.path.join(os.path.dirname(__file__),'..','docs','parametry.csv')):
    for r in csv.DictReader(open(path)):
        PARAMS[int(r['id'])]=r;PARAMS[r['name']]=r
    return PARAMS
class SdoError(Exception): pass
class Panel:
    REQ=0x604;RSP=0x584
    def __init__(s,transport): s.t=transport
    def _txn(s,data):
        for cid,d in s.t.request(s.REQ,bytes(data)):
            if cid==s.RSP and d[1:3]==bytes(data[1:3]): return d
        raise SdoError('brak odpowiedzi')
    def read_raw(s,idx):
        d=s._txn([0x40,idx&255,idx>>8,1,0,0,0,0])
        if d[0]==0x80: raise SdoError('abort %s'%d[4:8].hex())
        if d[0]!=0x42: raise SdoError('nieoczekiwana odpowiedz %s'%d.hex())
        return struct.unpack('<I',d[4:8])[0]
    def read(s,idx,typ=None):
        v=s.read_raw(idx)
        t=typ or (PARAMS.get(idx) or {}).get('type')
        if t=='s16': v=struct.unpack('<h',struct.pack('<H',v&0xffff))[0]
        elif t=='s32': v=struct.unpack('<i',struct.pack('<I',v))[0]
        elif t=='u8': v&=0xff
        elif t=='u16': v&=0xffff
        return v
    def write(s,idx,val):
        pm=PARAMS.get(idx)
        if pm:
            if pm['writable']!='1': raise SdoError('parametr tylko do odczytu (flaga rejestru)')
            if not (int(pm['min'])<=val<=int(pm['max'])) and pm['type'] not in('u32','s32'): raise SdoError('poza zakresem %s..%s'%(pm['min'],pm['max']))
        d=s._txn([0x23,idx&255,idx>>8,1]+list(struct.pack('<I',val&0xffffffff)))
        if d[0]==0x80:
            code=struct.unpack('<I',d[4:8])[0]
            raise SdoError('odmowa panelu (cmd 0x80, kod bajtow 4-7 NIEWIARYGODNY: %08x)'%code)
        if d[0]!=0x60: raise SdoError('nieoczekiwana odpowiedz %s'%d.hex())
class EmuTransport:
    """Podlacza klienta do emulowanego panelu (tools/fuzz_rx.py)."""
    def __init__(s):
        import sys;sys.path.insert(0,os.path.dirname(__file__))
        from fuzz_rx import boot,snapshot,restore,inject,attach
        s.e,_=boot();s.fr=[];attach(s.e,s.fr);s.inject=inject
    def request(s,cid,data):
        s.fr.clear();s.inject(s.e,cid,data)
        return [(f[0],bytes(f[2])) for f in s.fr]
if __name__=='__main__':
    load();p=Panel(EmuTransport())
    print('0x2003 =',p.read(0x2003));p.write(0x2003,70);print('po zapisie 70 ->',p.read(0x2003))
    for bad in (100,10):
        try: p.write(0x2003,bad)
        except SdoError as ex: print('zapis',bad,'->',ex)
    try: p.write(0x2001,5)
    except SdoError as ex: print('zapis RO 0x2001 ->',ex)
    print('0x215f s16 =',p.read(0x215f),'| 0xffff:',end=' ')
    try: p.read(0xffff)
    except SdoError as ex: print(ex)
