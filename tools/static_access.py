#!/usr/bin/env python3
"""Runda 87: statyczna mapa dostepow do pol obiektow (uzupelnienie hookow dynamicznych, ktore nie widza
nieodwiedzonych galezi - np. 0x226B czytany tylko po zgasnieciu plomienia).

Metoda: liniowy przebieg po all.asm; w obrebie funkcji (granica = push / powrot) rejestry sa sledzone
symbolicznie jako (baza, przesuniecie): baza = 'a0'..'a3' (argumenty przy wejsciu) albo 'abs' (literal z
puli pc). Obslugiwane: mov, adds/add/add.w/addw/subs/sub z imm, add rd,rs (gdy jeden staly), mov(w) imm,
ldr pc-rel. bl/blx niszczy r0-r3,r12; zaladowanie do rejestru go niszczy. Dostep ldr*/str* [rn,#imm](!)
-> (funkcja, baza, offset, R/W, rozmiar). Przeplyw sterowania ignorowany (aproksymacja liniowa).

Uzycie: static_access.py ASM [PID ...]  -> dla PID (hex): RAM z parametry.csv; drukuje dostepy
  a) abs == RAM,  b) baza argN, offset == RAM - obj dla obiektow z OBJ (obiekt = 'this' funkcji).
Kalibracja: 0x226B (BO+0x111) -> 0x080637AC ldrb [r6,#5], r6 = a0+0x10C."""
import re, sys, csv, struct, collections
sys.path.insert(0, '/home/user/estyma_re/tools')
from fwlib import u32, BASE, D

ASM = sys.argv[1] if len(sys.argv) > 1 and __name__ == '__main__' else '/tmp/claude-0/s/997974345281/scratchpad/all.asm'
OBJ = {'BO': 0x20020C4C, 'kociol': 0x20020ED4, 'CWU': 0x20022148, 'solar': 0x200221E0,
       'bufor': 0x20022090, 'paliwo': 0x20022300, 'CO1': 0x200208EC}
REG = re.compile(r'^(r\d+|sb|sl|fp|ip|r12|lr)$')
ALIAS = {'sb': 'r9', 'sl': 'r10', 'fp': 'r11', 'ip': 'r12'}
def R(x): x = x.strip().rstrip(','); return ALIAS.get(x, x)
def imm(x): x = x.strip().lstrip('#'); return int(x, 0)

line_re = re.compile(r'^([0-9a-f]{8}):\s+(\S+)\s*(.*)$')
mem_re = re.compile(r'^(\w+),\s*\[(\w+)(?:,\s*#(-?0x[0-9a-f]+|-?\d+))?\](!?)')

acc = []  # (func, addr, mnem, base, off)
calls = []  # (func, addr, target, r0sym, r1sym)
st = {}; func = None
def reset(a):
    global st, func
    func = a; st = {f'r{i}': ('a%d' % i, 0) for i in range(4)}
for ln in open(ASM):
    m = line_re.match(ln)
    if not m: continue
    a = int(m.group(1), 16); mn = m.group(2); ops = m.group(3)
    if func is None: reset(a)
    base_mn = mn.split('.')[0]
    if base_mn == 'push' or base_mn == 'stmdb' and 'sp!' in ops:
        reset(a); continue
    o = [R(x) for x in re.split(r',\s*', ops)] if ops else []
    # dostep do pamieci
    if base_mn.startswith(('ldr', 'str')) and '[' in ops and not base_mn.startswith(('ldrd', 'strd', 'ldm', 'stm')):
        mm = mem_re.match(ops.replace('sb', 'r9').replace('sl', 'r10').replace('fp', 'r11'))
        if mm:
            rt, rn, off, wb = R(mm.group(1)), R(mm.group(2)), mm.group(3), mm.group(4)
            off = int(off, 0) if off else 0
            if rn == 'pc' and base_mn.startswith('ldr'):
                lit = ((a + 4) & ~3) + off
                try: st[rt] = ('abs', u32(lit))
                except Exception: st.pop(rt, None)
                continue
            if rn in st:
                b, k = st[rn]
                if b == 'abs': acc.append((func, a, mn, 'abs', k + off))
                else: acc.append((func, a, mn, b, k + off))
                if wb: st[rn] = (b, k + off)
            if base_mn.startswith('ldr'): st.pop(rt, None)
            continue
    if base_mn == 'bl' and ops.startswith('#'):
        calls.append((func, a, int(ops[1:], 16), st.get('r0'), st.get('r1')))
    if base_mn in ('bl', 'blx'):
        for r in ('r0', 'r1', 'r2', 'r3', 'r12'): st.pop(r, None)
        continue
    if base_mn == 'b' and ops.startswith('#') and mn in ('b', 'b.w'):
        calls.append((func, a, int(ops[1:], 16), st.get('r0'), st.get('r1')))   # tail call (filtr: cel = poczatek funkcji)
        continue
    if (mn == 'bx' and 'lr' in ops) or (base_mn == 'pop' and 'pc' in ops):
        func = None; continue
    if base_mn == 'pop':
        continue
    try:
        if base_mn in ('mov', 'movs', 'movw') and len(o) == 2:
            if o[1].startswith('#'): st[o[0]] = ('c', imm(o[1]))
            elif o[1] in st: st[o[0]] = st[o[1]]
            else: st.pop(o[0], None)
            continue
        if base_mn in ('add', 'adds', 'addw', 'sub', 'subs', 'subw') and o:
            sg = -1 if base_mn.startswith('sub') else 1
            if len(o) == 3 and o[2].startswith('#'):
                s = st.get(o[1])
                if s: st[o[0]] = (s[0], s[1] + sg * imm(o[2]))
                else: st.pop(o[0], None)
            elif len(o) == 2 and o[1].startswith('#'):
                s = st.get(o[0])
                if s: st[o[0]] = (s[0], s[1] + sg * imm(o[1]))
            elif len(o) in (2, 3) and sg == 1:
                x, y = (o[0], o[1]) if len(o) == 2 else (o[1], o[2])
                sx, sy = st.get(x), st.get(y)
                if sx and sy and sx[0] == 'c': st[o[0]] = (sy[0], sy[1] + sx[1])
                elif sx and sy and sy[0] == 'c': st[o[0]] = (sx[0], sx[1] + sy[1])
                else: st.pop(o[0], None)
            else: st.pop(o[0], None)
            continue
        if o and REG.match(o[0]) and base_mn not in ('cmp', 'cmn', 'tst', 'teq', 'b', 'cbz', 'cbnz', 'it', 'itt', 'ite', 'ittt', 'itte', 'itet', 'iteee'):
            st.pop(o[0], None)
    except ValueError:
        if o: st.pop(o[0], None)

def main():
    par = {int(r['id_hex'], 16): r for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
    print(f'# dostepow: {len(acc)}', file=sys.stderr)
    for p in [int(x, 16) for x in sys.argv[2:]]:
        ram = int(par[p]['ram'], 16); nm = par[p]['name']
        hits = [x for x in acc if x[3] == 'abs' and x[4] == ram]
        for on, ob in OBJ.items():
            X = ram - ob
            if 0 <= X < 0x400:
                hits += [x + (on,) for x in acc if x[3].startswith('a') and x[4] == X]
        print(f'0x{p:04X} {nm!r} RAM 0x{ram:08X}: {len(hits)}')
        for h in hits[:12]:
            print('   f=0x%08X @0x%08X %-8s %s+0x%X %s' % (h[0], h[1], h[2], h[3], h[4], h[5] if len(h) > 5 else ''))

if __name__ == '__main__': main()
