"""Mapa pol struktury na parametry: python3 tools/structmap.py <id_param_hex> <offset_pola_hex_tego_param> [od] [do]
np. 'structmap.py 0x2064 0xa 0 0x30' -> nazwy pol [r7+off] wokol parametru 0x2064 przy offsecie 0xa (adresy RAM parametrow z rejestru)."""
import sys,csv
P={int(r['id']):r for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
by={int(r['ram'],16):r for r in P.values()}
pid=int(sys.argv[1],16);off=int(sys.argv[2],16);lo=int(sys.argv[3],16) if len(sys.argv)>3 else 0;hi=int(sys.argv[4],16) if len(sys.argv)>4 else 0x40
base=int(P[pid]['ram'],16)-off
for o in range(lo,hi):
    r=by.get(base+o)
    if r: print('+0x%x  %s  %s [%s %s..%s def %s] RW=%s'%(o,r['id_hex'],r['name'],r['type'],r['min'] if int(r['min'])<100000 else '?',r['max'],r['default'],r['writable']))
