"""Katalog napisow ASCII (>=5 znakow, NUL-terminated) z adresami w mapie flash (baza 0x08010000)."""
import sys,re;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
out=[]
for m in re.finditer(rb'[\x20-\x7e]{5,}\x00',D):
    s=m.group().decode()[:-1]
    if sum(c.isalpha() for c in s)>=4: out.append(f'{BASE+m.start():#010x}\t{m.start():#07x}\t{s}')
open('/home/user/estyma_re/docs/napisy.tsv','w').write('addr\tfile_off\ttext\n'+'\n'.join(out)+'\n')
print(len(out))
