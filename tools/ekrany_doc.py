"""Scala /tmp/cr/ekr_*.json (tools/ekrany_zasoby.py) -> docs/ekrany_zasoby.json, docs/EKRANY_ZASOBY.md, zasoby/ekrany/*.png"""
import json,glob,collections,csv,os
from PIL import Image,ImageDraw
R='/home/user/estyma_re/'
TXT={}
for r in csv.DictReader(open(R+'docs/TEKSTY_UI.tsv'),delimiter='\t'): TXT[int(r['id'])]=(r['pl'],r['en'])
PM={int(r['id']):r for r in csv.DictReader(open(R+'docs/parametry.csv'))}
BM={}
for l in list(open(R+'zasoby/bitmapy.tsv'))[1:]:
    p=l.rstrip('\n').split('\t');BM[int(p[0])]=(int(p[3]),int(p[4]),p[5],p[7])
scr=collections.OrderedDict()
for f in sorted(glob.glob('/tmp/cr/ekr_*.json')):
    for n in json.load(open(f)):
        if not n['key_ok']: continue
        k=tuple(sorted(n['text_ids']))
        s=scr.setdefault(k,dict(text_ids=list(k),names=[],cfgs=[],paths=[],bitmaps=collections.Counter(),rows=[],shot=n['shot'],variants=0))
        s['variants']+=1;s['names'].append(n['name']);s['cfgs'].append(n['cfg']);s['paths'].append(n['path'])
        for b,c in n['bitmaps'].items(): s['bitmaps'][int(b)]=max(s['bitmaps'][int(b)],c)
        for r in n['rows']:
            if r not in s['rows']: s['rows'].append(r)
N=len(scr)
freq=collections.Counter(b for s in scr.values() for b in s['bitmaps'])
common={b for b,c in freq.items() if c>=0.3*N}
keyname={k:i+1 for i,k in enumerate(scr)}
def tit(s):
    ids=[i for i in s['text_ids']]
    return ' / '.join(TXT[i][0].strip()[:28] for i in ids[:3] if i in TXT) or '(brak tekstu)'
os.makedirs(R+'zasoby/ekrany',exist_ok=True)
bimg={}
def bit(i):
    if i not in bimg:
        import glob as g;bimg[i]=Image.open(g.glob(R+'zasoby/bitmapy/bmp_%03d_*.png'%i)[0])
    return bimg[i]
doc=['# Ekrany GUI ↔ zasoby (bitmapy, teksty, parametry)\n',
 'Generowane przez `tools/ekrany_zasoby.py` + `tools/ekrany_doc.py` z drzew menu `docs/menu_tree_*.json` (crawl w emulatorze, **12 konfiguracji**).',
 'Metoda: ekran odtworzony ze ścieżki dotknięć; zbierane odczyty tablicy tekstów i tablicy `BitmapData` (0x08064450) w oknie rysowania. Pewność: **[W]** dla „bitmapa/tekst rysowane na ekranie”, **[Ś]** dla roli (wniosek z nazwy tekstu/wyglądu).',
 'Ekrany zależne od konfiguracji/modułów, których emulator nie odtworzył, **nie są ujęte** (np. ekrany wymagające wykrytych modułów CAN, alarmów, historii).\n',
 '**Ramka UI** (bitmapy obecne na ≥30% ekranów): '+', '.join('#%d'%b for b in sorted(common))+'.\n',
 '## Ekrany (%d unikalnych)\n'%N]
for k,s in scr.items():
    i=keyname[k];shot=s['shot']
    sh=Image.open(R+'docs/menu_shots/%s.png'%shot).convert('RGB') if shot and os.path.exists(R+'docs/menu_shots/%s.png'%shot) else Image.new('RGB',(480,272))
    own=[b for b in sorted(s['bitmaps']) if b not in common]
    th=[]
    for b in own:
        im=bit(b);t=im.copy();t.thumbnail((88,70));bg=Image.new('RGB',t.size,(40,40,48));bg.paste(t,mask=t.split()[3]);th.append((b,bg))
    cols=6;rows=(len(th)+cols-1)//cols
    W=480+10+cols*96;Hh=max(272,rows*88+4)
    cv=Image.new('RGB',(W,Hh),(24,24,30));cv.paste(sh,(0,0));d=ImageDraw.Draw(cv)
    for j,(b,t) in enumerate(th):
        x=490+(j%cols)*96;y=(j//cols)*88;cv.paste(t,(x,y+12));d.text((x,y),'#%d'%b,fill=(255,255,0))
    cv.save(R+'zasoby/ekrany/ekran_%02d.png'%i)
    s['id']=i;s['own']=own
    doc.append('### Ekran %d: %s\n'%(i,tit(s)))
    doc.append('![](../zasoby/ekrany/ekran_%02d.png)\n'%i)
    doc.append('- Wystąpienia: %d konfiguracji; ścieżka: `%s`'%(s['variants'],' → '.join('(%s)'%','.join(map(str,p[1])) for p in s['paths'][0]) or 'ekran główny'))
    doc.append('- **Teksty** (ID: pl): '+'; '.join('%d: %s'%(t,TXT[t][0].strip()) for t in s['text_ids'] if t in TXT))
    doc.append('- **Bitmapy specyficzne** ('+str(len(own))+'): '+', '.join('#%d (%dx%d)'%(b,BM[b][0],BM[b][1]) for b in own)+'  \n  Bitmapy ramki UI: '+', '.join('#%d'%b for b in sorted(s['bitmaps']) if b in common))
    rr=[]
    for r in s['rows']:
        if r['kind']=='nav':
            ch=r.get('child');cn=None
            try: cn=keyname.get(tuple(sorted(eval(ch)))) if ch else None
            except Exception: pass
            rr.append('| (%d,%d)%s | nawigacja → %s |  |'%(r['tap'][0],r['tap'][1],' (przewinięcie %d)'%r['scroll'] if r['scroll'] else '','ekran %d'%cn if cn else '?'))
        else:
            ps=r.get('params') or {}
            pn='; '.join('%s `%s` (%s)'%(PM[int(h,16)]['name'] if int(h,16) in PM else '?',h,PM[int(h,16)]['min']+'…'+PM[int(h,16)]['max'] if int(h,16) in PM else '') for h in ps)
            rr.append('| (%d,%d)%s | %s | %s |'%(r['tap'][0],r['tap'][1],' (przewinięcie %d)'%r['scroll'] if r['scroll'] else '',r['kind'],pn))
    if rr: doc.append('\n| dotknięcie | rodzaj | parametr |\n|---|---|---|\n'+'\n'.join(rr))
    doc.append('')
inv=collections.defaultdict(list)
for k,s in scr.items():
    for b in s['bitmaps']: inv[b].append(s['id'])
doc+=['## Bitmapa → ekrany\n','| # | rozmiar | alfa | ekrany |','|---|---|---|---|']
for b in sorted(BM):
    doc.append('| %d | %dx%d | %s | %s |'%(b,BM[b][0],BM[b][1],BM[b][2],', '.join(map(str,inv[b])) if b in inv else '— (nie zaobserwowana w odtworzonych ekranach)'))
unseen=[b for b in BM if b not in inv]
doc.append('\nBitmap niezaobserwowanych na żadnym odtworzonym ekranie: **%d z %d** (ekrany zależne od modułów/alarmów/stanu kotła, animacje, stany przycisków).'%(len(unseen),len(BM)))
open(R+'docs/EKRANY_ZASOBY.md','w').write('\n'.join(doc)+'\n')
json.dump([dict(id=s['id'],text_ids=s['text_ids'],cfgs=s['cfgs'],bitmaps={str(b):c for b,c in s['bitmaps'].items()},own=s['own']) for s in scr.values()],open(R+'docs/ekrany_zasoby.json','w'),ensure_ascii=False,indent=1)
print('ekranow',N,'wspolne',sorted(common),'niezaobserwowane',len(unseen))
