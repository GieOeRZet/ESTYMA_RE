"""Wyciaga tablice tekstow UI (TouchGFX): 8 jezykow x 495 tekstow, tablica wskaznikow @0x080697B8 (UTF-16LE). Zapis docs/TEKSTY_UI.tsv"""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
def u16s(a):
    o=a-BASE;e=o
    while D[e:e+2]!=b'\0\0': e+=2
    return D[o:e].decode('utf-16le','replace')
N=495;L=['cs','es','et','en','lt','pl','ro','sk']
S=[[u16s(u32(0x080697b8+4*(l*N+i))) for i in range(N)] for l in range(8)]
if __name__=='__main__':
    with open('/home/user/estyma_re/docs/TEKSTY_UI.tsv','w') as f:
        f.write('id\t'+'\t'.join(L)+'\n')
        for i in range(N): f.write(str(i)+'\t'+'\t'.join(S[l][i].replace('\n','\\n').replace('\t',' ') for l in range(8))+'\n')
