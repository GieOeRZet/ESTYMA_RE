#!/usr/bin/env python3
"""Statyczna mapa dostepow do pol obiektow (uzupelnienie hookow dynamicznych, ktore nie widza
nieodwiedzonych galezi - np. 0x226B czytany tylko po zgasnieciu plomienia).

Wersja 2 (runda 88): analiza przeplywu danych po grafie sterowania zamiast przebiegu liniowego.
- Zakres funkcji: od 'push'/'stmdb sp!' do nastepnego 'push' (powroty w srodku nie koncza zakresu).
- Krawedzie: b/b.w (bezwarunkowy: tylko cel; cel poza zakresem = tail call), b<cc>/cbz/cbnz (cel + nastepna),
  tbb/tbh (tablica skokow czytana z binarki; liczba wpisow z poprzedzajacego 'cmp rX,#n'),
  powrot (bx lr, pop {..pc}, ldr pc): brak nastepnika. Instrukcje w bloku IT: wynik = scalenie (wykonana / nie).
- Stan rejestru: (baza, przesuniecie), baza = 'a0'..'a3' (argumenty przy wejsciu), 'abs' (literal z puli pc),
  'c' (stala). Scalenie na zbiegu sciezek = czesc wspolna (rowne wartosci).
- Kod nieosiagalny z wejscia zakresu (funkcje lisciowe bez push po powrocie poprzedniej) dostaje wlasne wejscie
  z argumentami (jak w wersji 1).
Wersja 1 gubila m.in. odczyty krzywej dmuchawy 0x2263..0x2265 w 0x08063E5C (stan r2 przenoszony liniowo przez
'movs r2,#0x28; b ...' na blok osiagany z 'bhs').

Wynik w module: acc = [(func, addr, mnem, base, off)], calls = [(func, addr, target, r0sym, r1sym)].
Uzycie: static_access.py ASM [PID ...]  -> dla PID (hex) drukuje dostepy (abs == RAM albo argN+off == RAM-obiekt).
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
COND = ('eq', 'ne', 'cs', 'hs', 'cc', 'lo', 'mi', 'pl', 'vs', 'vc', 'hi', 'ls', 'ge', 'lt', 'gt', 'le')
NOWRITE = ('cmp', 'cmn', 'tst', 'teq', 'b', 'cbz', 'cbnz', 'it', 'nop')

def seed_state():
    return {f'r{i}': ('a%d' % i, 0) for i in range(4)}

def transfer(st, a, mn, ops, rec):
    """Zwraca nowy stan; rec(kind, data) zapisuje dostep/wywolanie."""
    st = dict(st); base_mn = mn.split('.')[0]
    for bb in ('movs', 'movw', 'mov', 'adds', 'addw', 'add', 'subs', 'subw', 'sub'):
        if base_mn.startswith(bb) and base_mn[len(bb):] in COND: base_mn = bb; break   # moveq/addne w bloku IT
    o = [R(x) for x in re.split(r',\s*', ops)] if ops else []
    if base_mn.startswith(('ldr', 'str')) and '[' in ops and not base_mn.startswith(('ldrd', 'strd', 'ldm', 'stm')):
        mm = mem_re.match(ops.replace('sb', 'r9').replace('sl', 'r10').replace('fp', 'r11'))
        if mm:
            rt, rn, off, wb = R(mm.group(1)), R(mm.group(2)), mm.group(3), mm.group(4)
            off = int(off, 0) if off else 0
            if rn == 'pc' and base_mn.startswith('ldr'):
                try: st[rt] = ('abs', u32(((a + 4) & ~3) + off))
                except Exception: st.pop(rt, None)
                return st
            if rn in st and st[rn][0] != 'c':
                b, k = st[rn]; rec('acc', (a, mn, b, k + off))
                if wb: st[rn] = (b, k + off)
            if base_mn.startswith('ldr'): st.pop(rt, None)
            return st
    if base_mn == 'bl' and ops.startswith('#'):
        rec('call', (a, int(ops[1:], 16), st.get('r0'), st.get('r1')))
    if base_mn in ('bl', 'blx'):
        for r in ('r0', 'r1', 'r2', 'r3', 'r12'): st.pop(r, None)
        return st
    if base_mn in ('b', 'pop', 'push', 'it', 'cbz', 'cbnz', 'tbb', 'tbh') or base_mn.startswith('it'):
        return st
    try:
        if base_mn in ('mov', 'movs', 'movw') and len(o) == 2:
            if o[1].startswith('#'): st[o[0]] = ('c', imm(o[1]))
            elif o[1] in st: st[o[0]] = st[o[1]]
            else: st.pop(o[0], None)
            return st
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
            return st
        if o and REG.match(o[0]) and base_mn not in NOWRITE:
            st.pop(o[0], None)
    except ValueError:
        if o: st.pop(o[0], None)
    return st

def merge(x, y):
    if x is None: return dict(y)
    return {k: v for k, v in x.items() if y.get(k) == v}

def cond_branch(mn):
    b = mn.split('.')[0]
    return b.startswith('b') and b[1:] in COND

def is_return(mn, ops):
    b = mn.split('.')[0]
    return (b == 'bx' and 'lr' in ops) or (b == 'pop' and 'pc' in ops) or \
           (b.startswith('ldr') and ops.startswith('pc')) or (b == 'mov' and ops.startswith('pc'))

def jump_table(ins, i):
    a, mn, ops = ins[i]; b = mn.split('.')[0]
    n = None
    for j in range(i - 1, max(i - 5, -1), -1):
        m = re.match(r'cmp\S*', ins[j][1])
        if m:
            mm = re.match(r'\w+,\s*#(\S+)', ins[j][2])
            if mm:
                try: n = int(mm.group(1), 0) + 1
                except ValueError: pass
            break
    if not n or n > 64: return []
    t = []
    for k in range(n):
        try:
            v = D[a + 4 + k - BASE] if b == 'tbb' else struct.unpack_from('<H', D, a + 4 + 2 * k - BASE)[0]
        except Exception: return t
        t.append(a + 4 + 2 * v)
    return t

def analyse(ins):
    """ins: lista (addr, mnem, ops) jednego zakresu. Zwraca (acc, calls)."""
    idx = {a: i for i, (a, _, _) in enumerate(ins)}
    succ = []; itmask = [0] * len(ins); itcond = [None] * len(ins); itstart = [None] * len(ins)
    INV = {'eq': 'ne', 'ne': 'eq', 'cs': 'cc', 'hs': 'lo', 'cc': 'cs', 'lo': 'hs', 'mi': 'pl', 'pl': 'mi',
           'vs': 'vc', 'vc': 'vs', 'hi': 'ls', 'ls': 'hi', 'ge': 'lt', 'lt': 'ge', 'gt': 'le', 'le': 'gt'}
    for i, (a, mn, ops) in enumerate(ins):
        b = mn.split('.')[0]
        if re.fullmatch(r'it[te]{0,3}', b) and ops.strip() in INV:
            c = ops.strip(); pat = 't' + b[2:]
            for q, j in enumerate(range(i + 1, min(i + 1 + len(pat), len(ins)))):
                itmask[j] = 1; itcond[j] = c if pat[q] == 't' else INV[c]; itstart[j] = i + 1
    def taken_state(i):
        """b<cc> tuz po bloku IT z instrukcjami warunku cc: na krawedzi skoku te instrukcje na pewno wykonane."""
        b = ins[i][1].split('.')[0]
        if not (i > 0 and itmask[i - 1] and cond_branch(ins[i][1])): return None
        cc = b[1:]; k = itstart[i - 1]
        if st_in[k] is None or not any(itcond[j] == cc for j in range(k, i)): return None
        st = st_in[k]
        for j in range(k, i):
            nst = transfer(st, ins[j][0], ins[j][1], ins[j][2], lambda *_: None)
            flags_later = any(re.match(r'(cmp|cmn|tst|teq)', ins[q][1]) for q in range(j + 1, i))
            st = nst if (itcond[j] == cc and not flags_later) else merge(nst, st)
        return st
    for i, (a, mn, ops) in enumerate(ins):
        b = mn.split('.')[0]; nxt = [i + 1] if i + 1 < len(ins) else []
        s = nxt
        if is_return(mn, ops):
            s = nxt if itmask[i] else []
        elif b == 'b' and ops.startswith('#') and not cond_branch(mn):
            t = int(ops[1:], 16); s = ([idx[t]] if t in idx else []) + (nxt if itmask[i] else [])
        elif (cond_branch(mn) or b in ('cbz', 'cbnz')) and '#' in ops:
            t = int(ops.split('#')[-1], 16); s = ([idx[t]] if t in idx else []) + nxt
        elif b in ('tbb', 'tbh'):
            s = [idx[t] for t in jump_table(ins, i) if t in idx]
        succ.append(s)
    st_in = [None] * len(ins); entry_of = [None] * len(ins)
    acc, calls = set(), set()
    pending = [0]; st_in[0] = seed_state(); entry_of[0] = ins[0][0]
    done = set()   # osiagniete z wczesniejszych wejsc: kod z kolejnych wejsc (np. bajty tablic tbb) ich nie zmienia
    while True:
        work = collections.deque(pending); inq = set(pending); pending = []
        while work:
            i = work.popleft(); inq.discard(i)
            a, mn, ops = ins[i]
            out = transfer(st_in[i], a, mn, ops, lambda *_: None)
            if itmask[i]: out = merge(out, st_in[i])
            tk = taken_state(i)
            for j in succ[i]:
                if j in done: continue
                o2 = transfer(tk, a, mn, ops, lambda *_: None) if (tk is not None and j != i + 1) else out
                new = merge(st_in[j], o2)
                if st_in[j] is None or new != st_in[j] or entry_of[j] is None:
                    st_in[j] = new
                    if entry_of[j] is None: entry_of[j] = entry_of[i]
                    if j not in inq: work.append(j); inq.add(j)
        done |= {i for i in range(len(ins)) if st_in[i] is not None}
        nv = [i for i in range(len(ins)) if st_in[i] is None]
        if not nv: break
        i = nv[0]; st_in[i] = seed_state(); entry_of[i] = ins[i][0]; pending = [i]
    for i, (a, mn, ops) in enumerate(ins):
        f = entry_of[i]
        def rec(kind, d, f=f):
            if kind == 'acc': acc.add((f,) + d)
            else: calls.add((f,) + d)
        transfer(st_in[i], a, mn, ops, rec)
        b = mn.split('.')[0]
        if b == 'b' and ops.startswith('#') and not cond_branch(mn):
            t = int(ops[1:], 16)
            if t not in idx: calls.add((f, a, t, st_in[i].get('r0'), st_in[i].get('r1')))   # tail call
    return acc, calls

def load(path):
    ins = []
    for ln in open(path):
        m = line_re.match(ln)
        if m: ins.append((int(m.group(1), 16), m.group(2), m.group(3)))
    return ins

def run(path):
    ins = load(path); acc, calls = set(), set()
    starts = [0] + [i for i, (a, mn, ops) in enumerate(ins)
                    if mn.split('.')[0] == 'push' or (mn.split('.')[0] == 'stmdb' and 'sp!' in ops)]
    starts = sorted(set(starts)) + [len(ins)]
    for s, e in zip(starts, starts[1:]):
        if e > s:
            x, y = analyse(ins[s:e]); acc |= x; calls |= y
    return sorted(acc), sorted(calls, key=lambda c: (c[0], c[1]))

acc, calls = run(ASM)

def main():
    par = {int(r['id_hex'], 16): r for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
    print(f'# dostepow: {len(acc)}, wywolan: {len(calls)}', file=sys.stderr)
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
