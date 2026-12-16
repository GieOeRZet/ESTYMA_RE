#!/usr/bin/env python3
"""Runda 87: mapa funkcja -> obiekt(y) 'this' + statyczne dostepy do pol parametrow.

1) Ziarno (emulator, po rozruchu): wektor obiektow planisty 0x080247C8 (this+4 begin, +8 end); dla
   kazdego obiektu vtable = [obj]; sloty vtable (wskazniki do kodu) -> funkcja z this = obj.
   Dodatkowo obiekty dyspozytora CAN 0x08073B80 (objmap).
2) Propagacja statyczna (static_access.calls): w funkcji z this=O wywolanie 'bl f' z r0 = a0+k -> f.this += O+k.
   Iteracja do punktu stalego.
3) Dostep (func, a0+off) z this=O -> adres O+off -> parametr (parametry.csv, kolumna ram).
Wynik: docs/static_param_access.json {PID_hex: [[func, insn, mnem, 'R'/'W'], ...]} + raport parametrow,
ktore sa czytane statycznie, a ktore hooki dynamiczne uznaly za nieczytane (PARAMETRY_MARTWE)."""
import sys, json, csv, struct, collections
sys.path.insert(0, '/home/user/estyma_re/tools')
import static_access as A
from fwlib import u32

def seed():
    from sched import Sim
    from unicorn import UC_HOOK_CODE
    from unicorn.arm_const import UC_ARM_REG_R0
    sm = Sim(); u = sm.e.uc; got = []
    u.hook_add(UC_HOOK_CODE, lambda uc, a, s, d: got.append(uc.reg_read(UC_ARM_REG_R0)) if not got else None,
               begin=0x080247C8, end=0x080247C8)
    u.mem_write(0x20020f5b, bytes([1]))
    sm.run_estyma(3000)
    rd = lambda a: struct.unpack('<I', bytes(u.mem_read(a, 4)))[0]
    sch = got[0]; b, e = rd(sch + 4), rd(sch + 8)
    objs = [rd(x) for x in range(b, e, 4)]
    this = collections.defaultdict(set)
    for o in objs:
        vt = rd(o)
        if not (0x08010000 <= vt < 0x08100000): continue
        for k in range(64):
            f = u32(vt + 4 * k)
            if not (0x08010000 <= f < 0x08100000) or not f & 1: break
            this[f & ~1].add(o)
    return sch, objs, this

def propagate(this):
    funcs = set(f for f, *_ in A.calls) | set(f for f, *_ in A.acc)   # poczatki funkcji (push / po powrocie)
    changed = True; it = 0
    while changed and it < 20:
        changed = False; it += 1
        for f, a, tgt, r0, r1 in A.calls:
            if f in this and r0 and r0[0] == 'a0' and tgt in funcs and tgt != f:
                new = {o + r0[1] for o in this[f]}
                if not new <= this[tgt]:
                    this[tgt] |= new; changed = True
    return it

def main():
    sch, objs, this = seed()
    n0 = len(this); it = propagate(this)
    print(f'# planista 0x{sch:08X}: {len(objs)} obiektow; funkcje z this: ziarno {n0}, po propagacji {len(this)} ({it} iteracji)')
    par = list(csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')))
    ram = {}
    for r in par:
        if r['ram'].startswith('0x'):
            a0 = int(r['ram'], 16); n = {'u8': 1, 's8': 1, 'u16': 2, 's16': 2}.get(r['type'], 4)
            for k in range(n): ram.setdefault(a0 + k, int(r['id_hex'], 16))
    hit = collections.defaultdict(set)
    for f, a, mn, b, off in A.acc:
        addrs = {off} if b == 'abs' else ({o + off for o in this.get(f, ())} if b == 'a0' else set())
        for ad in addrs:
            if ad in ram:
                hit[ram[ad]].add((f, a, mn, 'R' if mn.startswith('ldr') else 'W'))
    # odfiltruj funkcje rejestracji/tabeli parametrow (0x08011xxx-0x08018xxx: konstruktor tabeli) i ogolny odczyt 0x08021664
    out = {}
    for p, s in hit.items():
        s = sorted(x for x in s if not (0x08011000 <= x[0] < 0x08019000))
        if s: out['0x%04X' % p] = [['0x%08X' % f, '0x%08X' % a, mn, rw] for f, a, mn, rw in s]
    json.dump(out, open('/home/user/estyma_re/docs/static_param_access.json', 'w'), indent=0)
    readers = {p for p, v in out.items() if any(x[3] == 'R' for x in v)}
    print(f'# parametrow z odczytem statycznym: {len(readers)}')
    # porownanie z lista martwych
    dead = []
    for ln in open('/home/user/estyma_re/docs/PARAMETRY_MARTWE.md'):
        if ln.startswith('## ') and dead and 'nieczytane' not in ln.lower(): break
        if ln.startswith('| 0x'): dead.append(ln.split('|')[1].strip().upper().replace('0X', '0x'))
        if ln.startswith('## ') and 'nieczytane' not in ln.lower() and not dead: continue
    names = {('0x%04X' % int(r['id_hex'], 16)): r['name'] for r in par}
    sd = [p for p in dead if p in readers]
    print(f'# z listy "zapisywalne nieczytane" ({len(dead)}): odczyt statyczny dla {len(sd)}')
    for p in sd:
        print(p, repr(names.get(p)), [x[:3] for x in out[p] if x[3] == 'R'][:4])

if __name__ == '__main__': main()
