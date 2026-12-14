"""Skan serwera SDO panelu (wezel 4) w emulatorze: odczyt kazdego ID z rejestru + proba zapisu. Wynik: docs/sdo_scan.csv"""
import sys,csv,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from fuzz_rx import *
e,_=boot();snap=snapshot(e);fr=[];attach(e,fr)
reg=0x20008d84
ids=[]
# lista ID z rejestru po inicjalizacji (stride 0x2c od +8, 0x294 wpisow)
raw=e.rd(reg+8,0x2c*0x294)
ents=[]
for i in range(0x294):
    b=raw[i*0x2c:(i+1)*0x2c];pid=struct.unpack('<H',b[:2])[0]
    ents.append((i,pid,b))
def sdo(cmd,idx,sub,val=b'\0\0\0\0',fid=0x604):
    restore(e,snap);fr.clear()
    inject(e,fid,bytes([cmd,idx&255,idx>>8,sub])+val)
    return [bytes(f[2]) for f in fr if f[0]==0x584]
rows=[]
for i,pid,b in ents:
    if pid==0: continue
    r=sdo(0x40,pid,1)
    r0=r[0] if r else b''
    typ=''
    if r0 and r0[0]==0x42: kind='ok';val=struct.unpack('<I',r0[4:8])[0]
    elif r0 and r0[0]==0x80: kind='abort';val=struct.unpack('<I',r0[4:8])[0]
    else: kind='none';val=''
    w=sdo(0x23,pid,1,r0[4:8] if kind=='ok' else b'\0\0\0\0')
    w0=w[0] if w else b''
    wk=('ack' if w0[:1]==b'\x60' else 'abort' if w0[:1]==b'\x80' else 'none')
    wv=struct.unpack('<I',w0[4:8])[0] if w0 else ''
    rows.append((hex(pid),i,b[2:0x2c].hex(),kind,hex(val) if val!='' else '',wk,hex(wv) if wv!='' else ''))
with open('/home/user/estyma_re/docs/sdo_scan.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['param_id','slot','entry_bytes_after_id','read','read_value_or_abort','write_same_value','write_resp_data']);w.writerows(rows)
import collections
print(len(rows),collections.Counter((r[3],r[5]) for r in rows))
print(collections.Counter(r[4] for r in rows if r[3]=='abort'),collections.Counter(r[6] for r in rows))
