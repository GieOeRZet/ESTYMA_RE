#!/usr/bin/env python3
"""Sprawdzenie TRESCI opisow sterowania (PSEUDOKOD) w emulatorze: kazdy test ma z gory zapisana wartosc oczekiwana z dokumentu
i mierzy obie strony progu (wartosc/tik w chwili zmiany wyjscia, stanu lub alarmu). Tik = 1 przebieg planisty = 100 ms.
Dlugie liczniki: osobno tempo (przyrost na 60 s) i prog (licznik ustawiony tuz przed limitem); takie wyniki maja metode "licznik".
Wynik: docs/auto/weryfikacja_emulacja.json + docs/WERYFIKACJA_EMULACJA.md
Uzycie: python3 tools/verify_dyn.py [nazwa_testu ...]   (bez nazw: wszystkie, po 3 naraz)"""
import os, sys, json, struct, select, time, csv
sys.path.insert(0, '/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R1
R = '/home/user/estyma_re/'
PAR = {int(r['id_hex'], 16): r for r in csv.DictReader(open(R + 'docs/parametry.csv'))}
_c2 = json.load(open(R + 'docs/ntc2_cal.json')) if os.path.exists(R + 'docs/ntc2_cal.json') else None
FMT = {'u8': 'B', 's8': 'b', 'u16': 'H', 's16': 'h', 'u32': 'I', 's32': 'i'}
class World:
    def __init__(s):
        s.sm = Sim(); s.u = s.sm.e.uc; s.p = 0; s.al = []; s.act = set(); s.out = {}; s.ev = []; s.watch = {}
        s.nodes = {0x56}; s.bright = 4500
        s.B = {0x2d6: [raw(300), 0, 0, raw(100)], 0x3d6: [raw(300), 0, raw(250), 0], 0x4d6: [0, 0, 0, 4500]}
        for a in (0x08025104, 0x08025198): s.u.hook_add(UC_HOOK_CODE, s._al, begin=a, end=a)
        s.u.mem_write(0x20020f5b, bytes([1])); s.nf = 0
    @property
    def watch(s): return s._w
    @watch.setter
    def watch(s, d): s._w = d; s.prev = {k: f() for k, f in d.items()}      # stan wyjsciowy od razu, zeby nie zgubic pierwszej zmiany
    def _al(s, uc, a, sz, d):
        c = uc.reg_read(UC_ARM_REG_R1) & 0xffff
        if a == 0x08025198 and c not in s.act: s.act.add(c); s.al.append((s.p, '+', c))
        if a == 0x08025104 and c in s.act: s.act.discard(c); s.al.append((s.p, '-', c))
    def P(s, i):
        r = PAR[i]; f = FMT[r['type']]; return struct.unpack('<' + f, bytes(s.u.mem_read(int(r['ram'], 16), struct.calcsize(f))))[0]
    def m(s, a, f='B'): return struct.unpack('<' + f, bytes(s.u.mem_read(a, struct.calcsize(f))))[0]
    def poke(s, a, v, f='B'): s.u.mem_write(a, struct.pack('<' + f, v))
    def set(s, *kv):
        for i, v in kv: s.sm.sdo_write(i, v)
    def bit(s, fid, b, mask): return int(bool(s.out.get(fid, bytes(8))[b] & mask))
    def feed(s):
        for n in s.nodes: s.sm.inject(0x700 + n, b'\x05', 1)
        for c, w in s.B.items():
            if (c & 0x7f) in s.nodes: s.sm.inject(c, struct.pack('<4H', *[int(x) for x in w]))
    def step(s, n=1):
        """n przebiegow; po kazdym zapis zmian obserwowanych wielkosci do ev: (tik, nazwa, stara, nowa)"""
        for _ in range(n):
            if s.p % 10 == 0: s.feed()
            s.sm.run_estyma(100); s.p += 1
            for t, i, dl, d in s.sm.frames[s.nf:]: s.out[i] = d
            s.nf = len(s.sm.frames)
            for k, f in s.watch.items():
                v = f()
                if k in s.prev and s.prev[k] != v: s.ev.append((s.p, k, s.prev[k], v, {x: s.P(x) for x in s.log}))
                s.prev[k] = v
    log = ()
    def when(s, name, new=None, after=0): return next((e for e in s.ev if e[1] == name and e[0] > after and (new is None or e[3] == new)), None)
    def alw(s, code, kind='+', after=0): return next((t for t, k, c in s.al if c == code and k == kind and t > after), None)
    def until(s, cond, mx):
        t0 = s.p
        while s.p - t0 < mx:
            s.step()
            if cond(): return s.p - t0
        return None
    def ramp(s, cob, w, a, b, dps, cb=None):
        """temperatura [dC] od a do b, dps [dC/s]"""
        n = int(abs(b - a) / dps)
        for k in range(n + 1): s.B[cob][w] = raw(a + (b - a) * k / max(1, n)); s.step(10)
    def state(s): return s.m(BO + 0x11c)
def act(w, c):
    """stan alarmu wprost z pierscienia: bit 0 = aktywny, bit 1 = niepotwierdzony"""
    return max([w.m(0x20021e9c + 12 * k, 'I') >> 16 & 3 for k in range(20) if w.m(0x20021e9c + 12 * k, 'H') == c] or [0])
def ack(w):
    """potwierdzenie wszystkich alarmow: jak GUI ustawia bit 18 (0x40000) w uzytych wpisach; reszte robi menedzer alarmow 0x08024E6C"""
    for k in range(20):
        a = 0x20021e90 + 0xc + 12 * k; v = w.m(a, 'I')
        if v & 0x20000: w.poke(a, v | 0x40000, 'I')
RES = []
def chk(sec, claim, exp, got, tol=0, met='pomiar'):
    ok = got is not None and (abs(got - exp) <= tol if isinstance(exp, (int, float)) and isinstance(got, (int, float)) else got == exp)
    RES.append({'par': sec, 'teza': claim, 'oczekiwane': exp, 'zmierzone': got, 'tolerancja': tol, 'metoda': met, 'ok': bool(ok)})
PK = lambda w: (lambda: w.bit(0x256, 0, 0x20))      # pompa kotla
T = {}; BURN = {}
def test(d):
    def f(fn): d[fn.__name__] = fn; return fn
    return f

# ---------- z rozruchu (palnik nie pracuje) ----------
@test(T)
def brzeczyk(w):
    z = 0x20008d50; w.step(10); n0 = len(w.sm.frames); w.step(100)
    hb = [(t, d[0], dl) for t, i, dl, d in w.sm.frames[n0:] if i == 0x704]
    chk('0a', 'heartbeat 0x704 co 1 s: ramek w 10 s', 10, len(hb)); chk('0a', 'heartbeat: dana 05, DLC 1', [5, 1], list(hb[0][1:]))
    w.set((0x3506, 1)); w.step(20); chk('0a', 'brzeczyk: brak alarmu -> tryb 0', 0, w.m(z + 6))
    w.watch = {'tryb': lambda: w.m(z + 6), 'fala': lambda: w.m(z + 0xf)}
    w.B[0x2d6][0] = 0; w.until(lambda: 1 in w.act, 900); w.step(30)
    chk('0a', 'brzeczyk: alarm czujnika kotla (1) -> tryb 4 lub 5', True, w.m(z + 6) in (4, 5)); tr = w.m(z + 6)
    RES[-1]['uwaga'] = f'tryb {tr}, poziomy {sorted(w.act)}'
    w.set((0x3506, 0)); a = w.p; w.until(lambda: w.m(z + 6) == 0, 60); chk('0a', 'brzeczyk: 0x3506 = 0 -> cisza po 10 przebiegach', 10, w.p - a, 2)
@test(T)
def test_zapalarki(w):
    w.step(40); w.watch = {'zap': lambda: w.bit(0x256, 1, 0x20)}; o = 0x20024200; lim = w.m(o + 0xe, 'H')
    w.set((0x2284, 2)); a = w.p; w.step(20); e = w.when('zap', 1); chk('0a/15', 'test zapalarki 2 -> 0x256 B1 0x20 = 1', True, bool(e))
    w.until(lambda: w.m(o + 8) == 0, 4000); chk('0a', f'test wygasa sam po [+0xE] = {lim} przebiegach', lim, w.p - a, 3)
    w.step(12); chk('0a', 'po wygasnieciu wyjscie = 0', 0, w.bit(0x256, 1, 0x20))
@test(T)
def kociol_temperatury(w):
    w.log = (0x2001,); w.set((0x2002, 3), (0x2003, 65)); w.step(100)
    w.watch = {'pk': PK(w), 'al2': lambda: int(2 in w.act), 'mode': lambda: w.m(BO + 0xf2)}
    w.B[0x2d6][0] = raw(300); w.step(400); w.ramp(0x2d6, 0, 300, 960, 2.5); top = w.p
    e = w.when('al2', 1); chk('2.1', 'alarm 2 gdy T kotla > 90,0 C (rampa 0,25 C/s, sprawdzenie co 1 s)', 901, e and e[4][0x2001], 5)
    e = w.when('mode', 2) ; chk('2', 'mode -> 2 (gas) gdy T >= Z + 0x2291 = 65,0 C', 650, e and e[4][0x2001], 3)
    w.ramp(0x2d6, 0, 960, 250, 2.5)
    e = w.when('al2', 0, top); chk('2.1', 'alarm 2 kasowany gdy T < 88,0 C', 879, e and e[4][0x2001], 3)
    chk('2.1', 'alarm 2 skasowany, ale NIEPOTWIERDZONY: kociol zostaje w mode 0 mimo T < 55 C', 0, w.m(BO + 0xf2)); ack(w); w.step(30); chk('2.1', 'po potwierdzeniu alarmu (bit 18 wpisu): mode 3', 3, w.m(BO + 0xf2)); w.ev.clear()
    w.ramp(0x2d6, 0, 500, 700, 2); b = w.p; w.ramp(0x2d6, 0, 700, 500, 2); e = w.when('mode', 3, b); chk('2', 'mode -> 3 (grzej) gdy T < Z - 0x2208 = 55,0 C', 549, e and e[4][0x2001], 3)
    RES.append({'par': '7', 'teza': 'przebieg pompy kotla bez odbiorow (informacyjnie)', 'oczekiwane': None, 'zmierzone': [(x[2], x[3], x[4][0x2001]) for x in w.ev if x[1] == 'pk'], 'metoda': 'zapis', 'ok': True})
@test(T)
def pompa_kotla(w):
    w.log = (0x2001,); w.set((0x2002, 3), (0x2005, 0), (0x2105, 1), (0x2064, 3), (0x2142, 0)); w.watch = {'pk': PK(w), 'pco': lambda: w.bit(0x256, 0, 2)}
    w.B[0x2d6][0] = raw(400); w.step(500); a = w.p; w.ramp(0x2d6, 0, 400, 500, 1); b = w.p
    chk('7', 'palnik nie pracuje (BO+0x11E = 0)', 0, w.m(BO + 0x11e))
    for k, n in (('pk', 'pompa kotla'), ('pco', 'pompa CO1')):
        e = w.when(k, 1, a); chk('7/8', f'{n} przy stojacym palniku: ON od T >= 0x2207 = 45 C', 450, e and e[4][0x2001], 2)
    w.ramp(0x2d6, 0, 500, 400, 1)
    for k, n in (('pk', 'pompa kotla'), ('pco', 'pompa CO1')):
        e = w.when(k, 0, b); chk('7/8', f'{n} przy stojacym palniku: OFF gdy T < 0x2207 - 1 = 44 C (dobieg do 1 s)', 439, e and e[4][0x2001], 3)
@test(T)
def modul_offline(w):
    w.step(100); w.nodes = set(); a = w.p; w.until(lambda: 110 in w.act, 900); t = w.p - a
    chk('1', 'brak IO BIG -> alarm 110 po 29-32 s', 305, t, 25)
    w.nodes = {0x56}; a = w.p; w.until(lambda: 110 not in w.act, 400); chk('1', 'alarm 110 kasowany do 1 s po powrocie (sprawdzenie co 10 przebiegow)', 10, w.p - a, 10)
@test(T)
def czujniki(w):
    w.step(100)
    for nm, cob, wd, code, back in (('kotla', 0x2d6, 0, 1, raw(300)), ('podajnika', 0x3d6, 2, 4, raw(250))):
        w.B[cob][wd] = 4095; t = w.until(lambda: code in w.act, 900); chk('ALARMY', f'przerwa czujnika {nm} -> alarm {code}', True, t is not None); RES[-1]['uwaga'] = f'po {t} tikach'
        w.B[cob][wd] = back; t = w.until(lambda: code not in w.act, 900); chk('ALARMY', f'alarm {code} kasowany po powrocie czujnika', True, t is not None); RES[-1]['uwaga'] = f'po {t} tikach'
@test(T)
def palnik_temperatura(w):
    w.log = (0x2251,) if 0x2251 in PAR else (); lim = w.m(BO + 0x284); w.step(100); T6 = lambda: w.m(BO + 0x112, 'h'); w.watch = {'al6': lambda: (6 in w.act)}
    seen = {}
    def go(a, b):
        n = int(abs(b - a) / 4)
        for k in range(n + 1):
            w.B[0x3d6][2] = raw(a + (b - a) * k / n)
            for _ in range(10):
                w.step(); x = 6 in w.act
                if x and '+' not in seen: seen['+'] = T6()
                if not x and '+' in seen and '-' not in seen: seen['-'] = T6()
    hi = lim * 10 + 780; go(300, hi); go(hi, 400)
    chk('3/ALARMY', f'alarm 6 gdy T podajnika > {lim} + 70 C', lim * 10 + 701, seen.get('+'), 4); chk('3/ALARMY', f'alarm 6 kasowany < {lim} + 68 C', lim * 10 + 679, seen.get('-'), 4)
@test(T)
def cwu(w):
    w.log = (0x2001, 0x2111, 0x200221d0 if 0x200221d0 in PAR else 0x2001); w.set((0x2106, 1), (0x2014, 3)); w.B[0x2d6][0] = raw(300); w.B[0x3d6][0] = raw(500)
    tc = next((i for i, r in PAR.items() if r['name'].startswith('Hot water 1 measured') or (r['name'].lower().startswith('hot water 1') and 'measured' in r['name'].lower())), None)
    w.log = (0x2001, 0x2111) + ((tc,) if tc else ()); w.step(500)
    chk('9', 'CWU 50 C przy zadanej 45: zapotrzebowanie 0x2111 = 7', 7, w.P(0x2111)); chk('9', 'zadana wynikowa 0x201A = komfort 45', 45, w.P(0x201a))
    w.watch = {'zap': lambda: w.P(0x2111), 'pcwu': lambda: w.bit(0x256, 0, 0x10)}
    a = w.p; w.ramp(0x3d6, 0, 500, 370, 2); w.step(300); e = w.when('zap', None, a)
    chk('9', 'ladowanie start gdy CWU < 45 - 5 = 40,0 C', 399, e and e[4].get(tc), 3); chk('9', 'zapotrzebowanie = 45 + 0x2216 (5) = 50', 50, w.P(0x2111))
    b = w.p; w.ramp(0x2d6, 0, 400, 480, 1); e = w.when('pcwu', 1, b); chk('9', 'pompa CWU (zasobnik 37 C): ON dopiero gdy T kotla >= 0x2207 = 45 C', 450, e and e[4][0x2001], 2)
    b = w.p; w.ramp(0x2d6, 0, 480, 400, 1); e = w.when('pcwu', 0, b); chk('9', 'pompa CWU (zasobnik 37 C): OFF gdy T kotla < 0x2207 - 1 = 44 C (dobieg do 1 s)', 439, e and e[4][0x2001], 3)
    w.set((0x2010, 60)); w.B[0x3d6][0] = raw(500); w.step(500); x = w.P(tc); b = w.p; w.ramp(0x2d6, 0, 500, 600, 1); e = w.when('pcwu', 1, b); chk('9', 'pompa CWU (zasobnik 50 C): ON gdy T kotla >= CWU + 0x2218 (5 C)', x + 50, e and e[4][0x2001], 2)
    b = w.p; w.ramp(0x2d6, 0, 600, 500, 1); e = w.when('pcwu', 0, b); chk('9', 'pompa CWU (zasobnik 50 C): OFF gdy T kotla <= CWU + 4 C (dobieg do 1 s)', x + 40, e and e[4][0x2001], 3); w.set((0x2010, 45)); w.B[0x3d6][0] = raw(370); w.step(500)
    b = w.p; w.ramp(0x3d6, 0, 370, 480, 2); w.step(300); e = w.when('zap', 7, b); chk('9', 'ladowanie koniec gdy CWU >= 45,0 C', 450, e and e[4].get(tc), 3)
    w.B[0x3d6][0] = 4095; t = w.until(lambda: 30 in w.act, 900); chk('9', 'przerwa czujnika CWU -> alarm 30', True, t is not None)
@test(T)
def cyrkulacja(w):
    w.set((0x2106, 1), (0x2014, 3)); w.nodes |= {0x7e}; w.B[0x3d6][0] = raw(500); w.watch = {'c': lambda: w.P(0x3749)}; w.set((0x374c, 10), (0x374b, 2)); w.step(8000)
    on = [e[0] for e in w.ev if e[1] == 'c' and e[3] == 1]; off = [e[0] for e in w.ev if e[1] == 'c' and e[3] == 0 and on and e[0] > on[0]]
    chk('9', 'cyrkulacja: praca 0x374B = 2 min', 1200, off[0] - on[0] if on and off else None, 5)
    chk('9', 'cyrkulacja: pierwsza praca po pauzie 0x374C = 10 min', 6000, on[0] if on else None, 450)
@test(T)
def cyrkulacja_zimna(w):
    w.set((0x2106, 1), (0x2014, 3), (0x374c, 0), (0x374b, 2)); w.nodes |= {0x7e}; w.B[0x3d6][0] = raw(330)
    tc = 0x200a if False else next(i for i, r in PAR.items() if 'hot water 1' in r['name'].lower() and 'measured' in r['name'].lower()); w.log = (tc,)
    w.step(500); w.watch = {'c': lambda: w.P(0x3749)}; w.step(1); a = w.p; w.ramp(0x3d6, 0, 330, 450, 1.5); e = w.when('c', 1, a)
    chk('9', 'cyrkulacja rusza dopiero przy CWU >= 40,0 C', 400, e and e[4][tc], 3)
@test(T)
def paliwo(w):
    w.step(50); w.set((0x3601, 41)); w.step(30); chk('13', 'zapas 41 kg, prog 40: brak alarmu 50', False, 50 in w.act)
    w.set((0x3601, 40)); w.step(30); chk('13', 'zapas 40 kg: brak alarmu 50 (warunek <)', False, 50 in w.act)
    w.set((0x3601, 39)); w.step(30); chk('13', 'zapas 39 kg: alarm 50', True, 50 in w.act)
    w.set((0x3604, 20), (0x3601, 20)); w.step(30); chk('13', 'zapas 20 = prog 0x3604: brak alarmu 51', False, 51 in w.act)
    w.set((0x3601, 19)); w.step(30); chk('13', 'zapas 19 < 0x3604: alarm 51', True, 51 in w.act); chk('3', 'alarm 51 -> palnik w stanie 10', 10, w.state())
    w.set((0x3601, 180)); w.step(30); chk('13', 'po dosypaniu alarmy 50 i 51 skasowane', False, 50 in w.act or 51 in w.act)
@test(T)
def cisnienie(w):
    w.nodes |= {0x57}; w.B[0x1d7] = [0, 0, 0, 900]; w.set((0x2002, 3), (0x2105, 1), (0x2064, 3), (0x350d, 1)); w.log = (0x3333,); w.watch = {'a': lambda: 53 in w.act, 'n': lambda: not 100 <= w.P(0x3333) <= 2000}
    w.step(300); chk('12', 'cisnienie w pasmie: brak alarmu 53', False, 53 in w.act); RES[-1]['uwaga'] = f"{w.P(0x3333)} mbar"; w.ev.clear()
    w.B[0x1d7][3] = 430; w.step(700); n = w.when('n', True); a = w.when('a', True); chk('12', 'ponizej min -> alarm 53 po 300 przebiegach = 30 s', 300, a and n and a[0] - n[0], 15)
    chk('12', 'alarm 53 -> mode 0', 0, w.m(BO + 0xf2)); c = w.p
    for r in range(430, 700, 3): w.B[0x1d7][3] = r; w.step(10)
    e = w.when('a', False, c); chk('12', 'alarm 53 kasowany od min + 0,2 bar (300 mbar)', 300, e and e[4][0x3333], 25); w.step(30); chk('12', 'po skasowaniu 53 kociol sam wraca do grzania (mode 3)', 3, w.m(BO + 0xf2))
@test(T)
def cwiczenie_pompy(w):
    o = 0x20020faa - 6; w.watch = {'pk': PK(w)}; w.B[0x2d6][0] = raw(250); w.step(300); c0 = w.m(o + 0x10, 'I'); w.step(600)
    chk('7', 'licznik postoju pompy kotla: +600 na 60 s', 600, w.m(o + 0x10, 'I') - c0, 2, 'licznik'); lim = struct.unpack('<I', bytes(w.u.mem_read(0x0806970c, 4)))[0]
    chk('7', 'cwiczenie co 12 h = 432 000 tikow', 432000, lim, 1, 'stala w kodzie'); w.poke(o + 0x10, lim - 50, 'I'); a = w.p; w.step(150)
    on = w.when('pk', 1, a); off = w.when('pk', 0, a); chk('7', 'start cwiczenia po osiagnieciu limitu (50 tikow)', 50, on and on[0] - a, 4, 'licznik')
    chk('7', 'cwiczenie trwa 51 przebiegow = 5,1 s', 51, off[0] - on[0] if on and off else None, 5)
@test(T)
def kominiarz(w):
    w.set((0x2002, 3), (0x2105, 1), (0x2106, 1), (0x3750, 1)); w.step(60); chk('2.1', 'kominiarz: zadana kotla 0x2004 = 80', 80, w.P(0x2004))
    chk('2.1', 'kominiarz: pompa CO1 ON', 1, w.bit(0x256, 0, 2)); chk('2.1', 'kominiarz: pompa CWU ON', 1, w.bit(0x256, 0, 0x10)); chk('2.1', 'kominiarz: pompa kotla ON', 1, w.bit(0x256, 0, 0x20))
def _co(w, prog, extra=()):
    w.set((0x2105, 1), (0x2064, prog), *extra); w.B[0x2d6][0] = raw(600)
CALC = 0x22ad
@test(T)
def co_reczny(w):
    _co(w, 3); w.step(500); chk('8', 'CO reczny, program komfort: 0x22AD = 0x2146 = 50 (kociol 60 C)', 50, w.P(CALC)); chk('8', 'zapotrzebowanie = 50 + 0x22B1 (10) = 60', 60, w.P(0x22f5)); chk('8', 'pompa CO1 ON', 1, w.bit(0x256, 0, 2))
    w.set((0x2064, 0)); w.step(200); chk('8', 'program 0 -> zapotrzebowanie 7', 7, w.P(0x22f5)); chk('8', 'program 0 -> pompa CO1 OFF', 0, w.bit(0x256, 0, 2))
    w.set((0x2064, 3), (0x2146, 80)); w.step(100); chk('8', 'calc obciete do 0x22D5 = 70', 70, w.P(CALC))
@test(T)
def co_pogodowy(w):
    _co(w, 3, ((0x2142, 1), (0x3505, 1), (0x2315, 0), (0x3720, 0)))
    for t, ex in ((-200, 55), (-100, 50), (0, 45), (50, 37), (100, 30)):
        w.B[0x2d6][3] = raw(t); w.step(700); x = w.P(0x215f); y = w.P(CALC); xp = [(-200, 55), (-100, 50), (0, 45), (100, 30)]
        import bisect; k = min(max(bisect.bisect([p[0] for p in xp], x) - 1, 0), 2); (a, b), (c, d) = xp[k], xp[k + 1]
        chk('8', f'krzywa CO: T zewn {t / 10:.0f} C -> ok. {ex} C', round(b + (x - a) * (d - b) / (c - a), 1), y, 1); RES[-1]['uwaga'] = f'odczyt {x / 10:.1f} C'
@test(T)
def alarm36(w):
    w.set((0x3505, 1)); w.step(300); w.B[0x2d6][3] = 4095; t = w.until(lambda: 36 in w.act, 1500); chk('8.1', 'przerwa czujnika zewn. -> alarm 36', True, t is not None); RES[-1]['uwaga'] = f'po {t} tikach'
@test(T)
def lato(w):
    w.set((0x3505, 1), (0x3720, 0)); w.B[0x2d6][3] = raw(140); w.log = (0x3721, 0x215f); w.step(500); w.watch = {'l': lambda: w.P(0x3729)}; w.step(1); a = w.p; w.ramp(0x2d6, 3, 140, 210, .8); b = w.p; w.ramp(0x2d6, 3, 210, 130, .8)
    e = w.when('l', 1, a); chk('8.1', 'lato gdy srednia T zewn >= 0x372A = 18,0 C (0x3720 = 0)', 180, e and e[4][0x3721], 2); e = w.when('l', 0, b); chk('8.1', 'zima gdy srednia <= 16,0 C', 160, e and e[4][0x3721], 2)
# ---------- z pracujacego palnika (stan 5) ----------
def go5(w):
    """zimny start pellet z pomiarem czasow kolejnych stanow; zostawia palnik w stanie 5"""
    w.set((0x2002, 3), (0x2105, 1), (0x2064, 3), (0x2003, 65)); w.step(50); w.poke(BO + 0x1cb, 0); w.poke(BO + 0x11c, 0)
    w.watch = {'st': w.state, 'pz': lambda: w.bit(0x456, 0, 1), 'pp': lambda: w.bit(0x356, 2, 1), 'zap': lambda: w.bit(0x256, 1, 0x20), 'dm': lambda: w.P(0x4007)}
    for _ in range(9000):
        w.step(); s = w.state(); e = w.when('st', 1)
        if e: w.B[0x4d6][3] = 3000 if w.p > e[0] + 300 else 4500; w.B[0x2d6][0] = raw(300 + min(300, max(0, w.p - e[0]) / 5))
        if s == 5: break
def cold(w):
    st = {e[3]: e[0] for e in reversed(w.ev) if e[1] == 'st'}; t1 = st.get(1); t2 = st.get(2); t5 = st.get(5)
    ev = lambda n, v, a: (w.when(n, v, a) or (None,))[0]; d = lambda a, b: a - b if a and b else None
    chk('3', 'stan 1: zapalarka od tiku 5', 5, d(ev('zap', 1, t1 - 2), t1), 4); a = ev('pz', 1, t1 - 3); chk('3', 'stan 1: dawka zasobnika 0x2256*10 = 150 tikow', 150, d(ev('pz', 0, a), a), 4)
    a = ev('pp', 1, t1 - 3); chk('3', 'stan 1: podajnik palnika od tiku 20', 20, d(a, t1), 4); chk('3', 'stan 1: podajnik palnika przez 0x2256*10 + 200 = 350 tikow', 350, d(ev('pp', 0, a), a), 4)
    a = next((e[0] for e in w.ev if e[1] == 'dm' and e[0] > t1 + 5 and e[3] > 0), None); chk('3', 'stan 1: dmuchawa od 0x370D*10 = 300 tikow (proba 1)', 300, d(a, t1), 5)
    chk('3', 'stan 1 -> 2 dopiero po 0x370C*600 = 600 tikach mimo plomienia od 30 s', 600, d(t2, t1), 12); chk('3', 'stan 2 -> 5 po 0x2290*600 = 600 tikach', 600, d(t5, t2), 5)
@test(BURN)
def stan1_2(w): cold(w)
@test(BURN)
def dozowanie(w):
    w.set((0x2002, 3)); w.watch = dict(w.watch, mc=lambda: w.m(BO + 0xee)); w.step(600); a = w.p; w.step(1000); mo = w.P(0x4006); on = [e[0] for e in w.ev if e[1] == 'pz' and e[3] == 1 and e[0] > a]; off = [e[0] for e in w.ev if e[1] == 'pz' and e[3] == 0 and on and e[0] > on[0]]
    pn = [e[0] for e in w.ev if e[1] == 'pp' and e[3] == 1 and e[0] > a]; pf = [e[0] for e in w.ev if e[1] == 'pp' and e[3] == 0 and pn and e[0] > pn[0]]; mc = next((e[3] for e in reversed(w.ev) if e[1] == 'mc' and e[0] <= on[-2]), None) if len(on) > 1 else 0; off = [x for x in off if x < on[-1]]
    chk('5', 'cykl dozowania 0x3700 = 200 tikow', 200, on[-1] - on[-2] if len(on) > 1 else None, 1); d1 = off[-1] - on[len(off) - 1] if off else None
    chk('5', f'ON1 = moc BO+0xEE ({mc} %) * 0x2257 (30) / 100 [tiki]', mc * 30 // 100, d1, 1); chk('5', 'ON2 = ON1 * 0x370B (400 %)', 4 * d1 if d1 else None, pf[-1] - pn[len(pf) - 1] if pf and pn else None, 2); RES[-2]['uwaga'] = f'regulator {mo}'
@test(BURN)
def dmuchawa(w):
    w.watch = {}; w.step(700); mc = w.P(0x4005); cur = [w.P(0x2261 + k) for k in range(5)]; x = max(20, min(100, mc)); k = min(int((x - 20) // 20), 3); exp = cur[k] + (cur[k + 1] - cur[k]) * (x - 20 - 20 * k) / 20
    chk('6', f'stan 5: dmuchawa z krzywej {cur} przy mocy sredniej 0x4005 = {mc} %', round(exp), w.P(0x4007), 1); d0 = w.P(0x4007); w.set((0x2273, 10)); w.step(40); chk('6', 'korekta 0x2273 = +10 dodaje 10 pkt', d0 + 10, w.P(0x4007), 1)
    v = w.P(0x4007); chk('6/15', '0x556 B0-1 = %*1024/100', v * 1024 // 100, struct.unpack('<H', w.out[0x556][:2])[0], 11); chk('6/15', '0x201 B2-3 = %*36', v * 36, struct.unpack('<H', w.out[0x201][2:4])[0], 40)
@test(BURN)
def brak_plomienia(w):
    w.step(100); w.B[0x4d6][3] = 4500; br = lambda: w.P(0x2250); w.until(lambda: br() <= 20, 400); a = w.p; t = w.until(lambda: 140 in w.act, 3400)
    chk('3', 'stan 5 bez plomienia: alarm 140 po 51 probkach + 3001 tikach', 3052, t, 15); w.step(5); chk('3', 'alarm 140 -> stan 10', 10, w.state()); w.step(60)
    chk('3', 'stan 10: podajniki i zapalarka OFF', [0, 0, 0], [w.bit(0x456, 0, 1), w.bit(0x356, 2, 1), w.bit(0x256, 1, 0x20)])
@test(BURN)
def wygaszanie(w):
    w.log = (0x4007,); w.step(100); w.set((0x2003, 60)); w.ev.clear(); w.ramp(0x2d6, 0, 600, 680, 2.5); w.until(lambda: w.state() == 6, 600); a = w.when('st', 6)[0]; chk('3', 'T >= zadana, 0x3715 = 0: 5 -> 6 (stan 8 przejsciowy)', True, w.state() == 6); w.step(20); chk('3', 'stan 6: dmuchawa 0x300C = 50 %', 50, w.P(0x4007), 1)
    w.step(a + 1500 - w.p); pp = w.when('pp', 0, a); chk('3', 'stan 6: podajnik palnika 0x370F = 60 s', 600, pp and pp[0] - a, 3); chk('3', 'stan 6 z plomieniem po 150 s: dmuchawa nadal 50 %', 50, w.P(0x4007), 1)
    w.watch = dict(w.watch, br=lambda: w.P(0x2250) > 20); w.B[0x4d6][3] = 4500; w.step(1200); b = w.when('br', False)[0] + 50
    e = w.when('dm', 100, b); chk('3', 'stan 6: dmuchawa 100 % po 600 tikach od zaniku plomienia', 600, e and e[0] - b, 5); w.until(lambda: w.state() != 6, 2000)
    chk('3', 'stan 6 -> 0 po 0x226B*600 = 1800 tikach od zaniku plomienia', 1800, w.p - b, 5); w.step(5); chk('3', 'po stanie 6 bez zadania: stan 0', 0, w.state())
@test(BURN)
def pompa_kotla_palnik(w):
    w.log = (0x2001,); w.set((0x2064, 0)); w.watch = {'pk': PK(w)}; w.ramp(0x2d6, 0, 580, 380, 8); w.step(400); a = w.p; w.ramp(0x2d6, 0, 380, 300, 1); chk('7', 'BO+0x11E = 1 w stanie 5', 1, w.m(BO + 0x11e))
    e = w.when('pk', 0, a); chk('7', 'pompa kotla przy pracujacym palniku: OFF gdy T < 0x2207 - 12 = 33 C', 329, e and e[4][0x2001], 3); b = w.p; w.ramp(0x2d6, 0, 300, 380, 1); e = w.when('pk', 1, b)
    chk('7', 'pompa kotla przy pracujacym palniku: ON gdy T >= 0x2207 - 10 = 35 C', 350, e and e[4][0x2001], 3)
@test(BURN)
def limit_pracy(w):
    c = BO + 0x13e; w.step(5); c0 = w.m(c, 'H'); w.step(1200); chk('3', 'licznik pracy ciaglej: +2 na 120 s', 2, w.m(c, 'H') - c0, 0, 'licznik'); w.poke(c, 179, 'H'); w.step(1250); 
    st = w.state(); chk('3', 'licznik 180 min (0x2999 = 3 h) nie konczy, 181 konczy: stan 6', 6, st, 0, 'licznik'); RES[-1]['uwaga'] = f'licznik {w.m(c, "H")}'
    e = w.when('st', 6); RES[-1]['uwaga'] += f', wejscie w 6 po {e and e[0]}'
@test(BURN)
def limit_pracy_przed(w):
    w.poke(BO + 0x13e, 179, 'H'); w.until(lambda: w.m(BO + 0x13e, 'H') == 180, 700); w.step(300); chk('3', 'licznik = 180 min: jeszcze stan 5', 5, w.state(), 0, 'licznik')
@test(BURN)
def wygaszanie_blad(w):
    w.set((0x2003, 60)); w.ramp(0x2d6, 0, 600, 680, 5); w.until(lambda: w.state() == 6, 600); a = w.p; w.step(100); cand = []
    x = bytes(w.u.mem_read(BO + 0x1e0, 0x20)); w.step(100); y = bytes(w.u.mem_read(BO + 0x1e0, 0x20))
    for k in range(0, 0x20, 2):
        if struct.unpack_from('<H', y, k)[0] - struct.unpack_from('<H', x, k)[0] == 100: cand.append(0x1e0 + k)
    chk('3', 'stan 6: licznik +100 na 10 s', True, bool(cand), 0, 'licznik'); RES[-1]['uwaga'] = 'BO+' + ','.join(map(hex, cand))
    if cand:
        w.poke(BO + cand[0], 36001 - 100, 'H'); w.step(80); chk('3', 'tuz przed 36001 tikow: brak alarmu 131', False, 131 in w.act, 0, 'licznik'); t = w.until(lambda: 131 in w.act, 60); chk('3', 'stan 6 z plomieniem: alarm 131 przy 36001 tikach (1 h)', 20, t, 4, 'licznik'); w.step(3); chk('3', 'alarm 131 -> stan 10', 10, w.state())
@test(BURN)
def blokada_51(w):
    w.step(50); w.set((0x3604, 100), (0x3601, 90)); t = w.until(lambda: w.state() == 10, 60); chk('3', 'alarm 51 w stanie 5 -> stan 10 (do 2 s)', True, t is not None); RES[-1]['uwaga'] = f'po {t} tikach'
    w.set((0x3601, 180)); w.until(lambda: 51 not in w.act, 60); w.step(200); a = w.state(); chk('14', 'alarm 51 skasowany: palnik wychodzi ze stanu 10 SAM, bez potwierdzenia', True, a != 10)
@test(BURN)
def blokada_4(w):
    w.step(50); w.B[0x3d6][2] = 4095; w.until(lambda: 4 in w.act, 600); w.step(20); chk('3', 'alarm 4 -> stan 10', 10, w.state()); w.B[0x3d6][2] = raw(250); w.until(lambda: 4 not in w.act, 600); w.step(200)
    chk('14', 'alarm 4 skasowany, bez potwierdzenia: palnik nadal w stanie 10', 10, w.state()); ack(w); w.step(50); chk('14', 'po potwierdzeniu alarmu 4 palnik wychodzi ze stanu 10', True, w.state() != 10); RES[-1]['uwaga'] = f'stan {w.state()}'
@test(BURN)
def blokada_140(w):
    w.B[0x4d6][3] = 4500; w.until(lambda: 140 in w.act, 3700); w.step(100); chk('3', 'alarm 140 -> stan 10', 10, w.state()); chk('14', 'alarm 140 bez potwierdzenia trzyma stan 10', True, bool(act(w, 140))); ack(w); w.step(30); chk('14', 'potwierdzenie kasuje alarm 140 (tablica 0x08025230)', 0, act(w, 140)); chk('14', 'po potwierdzeniu 140 palnik wychodzi ze stanu 10', True, w.state() != 10)
@test(BURN)
def przegrzanie_w_pracy(w):
    w.step(50); w.watch = dict(w.watch, md=lambda: w.m(BO + 0xf2), pk=PK(w), pc=lambda: w.bit(0x256, 0, 2)); w.B[0x2d6][0] = raw(960); w.until(lambda: 2 in w.act, 600); w.step(20); chk('2', 'alarm 2 -> mode 0', 0, w.m(BO + 0xf2)); chk('2.1', 'alarm 2 -> pompa kotla i pompa CO1 ON', [1, 1], [w.bit(0x256, 0, 0x20), w.bit(0x256, 0, 2)])
    RES.append({'par': '3', 'teza': 'stan palnika 2 s po alarmie 2', 'oczekiwane': None, 'zmierzone': w.state(), 'metoda': 'zapis', 'ok': True})
@test(BURN)
def dmuchawa_hall(w):
    w.nodes |= {0x57}; w.B[0x1d7] = [0, 0, 0, 900]; w.step(20); w.set((0x299d, 1)); a = w.p; t = w.until(lambda: 201 in w.act, 900); chk('6', 'HALL = 1, 0 obr/min: alarm 201 po 600 tikach', 600, t, 30); w.step(20); chk('6', 'alarm 201 -> stan 10', 10, w.state()); w.step(300); chk('14', 'alarm 201 bez potwierdzenia trzyma stan 10 (dmuchawa stoi, 0 obr/min)', 10, w.state()); ack(w); w.step(50); chk('14', 'po potwierdzeniu 201 palnik wychodzi ze stanu 10', True, w.state() != 10)
@test(BURN)
def tlen_203(w):
    w.nodes |= {0x50}; w.set((0x2123, 1), (0x3605, 0)); w.watch = {'lo': lambda: w.P(0x371f) < 50}
    _o2(w, 1000); w.step(900); a = w.p; _o2(w, 100)
    w.until(lambda: 203 in w.act, 10800); e = [a]; chk('3', 'tlen chwilowy < 5 % przez 9001 tikow (15 min) -> alarm 203', 9001, w.p - e[0] if e and 203 in w.act else None, 15); chk('3', 'alarm 203 nie zatrzymuje palnika', 5, w.state())
@test(BURN)
def io_offline(w):
    w.step(50); w.nodes = set(); t = w.until(lambda: w.state() == 0, 600); chk('3', 'utrata IO BIG w stanie 5 -> stan 0 razem z alarmem 110 (29-32 s)', 305, t, 25); w.nodes = {0x56}; t = w.until(lambda: w.state() != 0, 400); chk('3', 'po powrocie modulu, trwajace zadanie -> stan 7', 7, w.state()); w.step(150); chk('3', 'plomien wykryty w stanie 7 (proba 0) -> stan 6', 6, w.state())
def _o2(w, x, t=750, gotowa=0x10):
    """ramki sondy lambda (wezel 0x50): 0x2D0 w1 = grzanie sondy, w3 = O2 [0,01 %]; 0x1D0 B0 bit 4 = sonda gotowa"""
    w.B[0x1d0] = [gotowa, 0, 0, 0]; w.B[0x2d0] = [0, t, 0, x]
def _lam(w, o2, sg, nm):
    k = BO + 0x156; w.nodes |= {0x50}; w.set((0x2123, 1), (0x3605, 1)); w.watch = {'k': lambda: w.m(k, 'h')}; _o2(w, 1000); w.step(800); _o2(w, o2); w.step(650); a = w.p; w.step(950); t = [e for e in w.ev if e[1] == 'k' and e[0] > a]
    chk('6 lambda', f'{nm}: krok korekty {sg:+d}', [sg] * max(1, len(t)), [e[3] - e[2] for e in t] or None); chk('6 lambda', f'{nm}: odstep krokow 300 tikow = 30 s', 300, t[1][0] - t[0][0] if len(t) > 1 else None, 2)
    RES[-1]['uwaga'] = f"O2 {w.P(0x371f) / 10} %, cel {w.P(0x371d) / 10} %"; w.poke(k, 14 * sg, 'h'); w.step(950); chk('6 lambda', f'{nm}: kres korekty {15 * sg:+d}', 15 * sg, w.m(k, 'h'))
@test(BURN)
def lambda_duzo(w): _lam(w, 1900, -1, 'za duzo tlenu')
@test(BURN)
def lambda_malo(w): _lam(w, 300, 1, 'za malo tlenu')
@test(BURN)
def lambda_waznosc(w):
    v = 0x200242c0; k = BO + 0x156; w.nodes |= {0x50}; w.set((0x2123, 1), (0x3605, 1)); _o2(w, 2100); w.step(50); chk('6 lambda', 'O2 = 21,0 % (powietrze): pomiar niewazny', 0, w.m(v + 0xa)); _o2(w, 1000); w.step(550); chk('6 lambda', 'pomiar niewazny przed uplywem 60 s z O2 < 21,0 %', 0, w.m(v + 0xa)); w.step(100); chk('6 lambda', 'pomiar wazny po 60 s', 1, w.m(v + 0xa))
    for t, ex in ((600, 0), (601, 1), (899, 1), (900, 0)): _o2(w, 1000, t); w.step(30); chk('6 lambda', f'0x2D0 w1 = {t}: waznosc {ex}', ex, w.m(v + 0xa))
    _o2(w, 1000, 750, 0); w.step(30); chk('6 lambda', '0x1D0 B0 bit 4 = 0: pomiar niewazny', 0, w.m(v + 0xa)); _o2(w, 1900, 750, 0); w.step(300); a = w.m(k, 'h'); w.step(900); b = w.m(k, 'h')
    chk('6 lambda', 'pomiar niewazny przy O2 19 %: korekta mimo to rosnie +1 co 30 s (blad oryginalu)', 3, b - a)
@test(BURN)
def regulator(w):
    w.watch = {'pid': lambda: w.P(0x4006)}; w.step(1900); t = [e[0] for e in w.ev if e[1] == 'pid']; RES.append({'par': '4', 'teza': 'regulator mocy liczy co 60 s (odstepy zmian sa wielokrotnoscia 600 tikow)', 'oczekiwane': True, 'zmierzone': [(b - a) for a, b in zip(t, t[1:])] or w.P(0x4006), 'metoda': 'pomiar', 'ok': len(t) > 2 and all((b - a) % 600 in (0, 1, 599) for a, b in zip(t, t[1:]))})
# ---------- nieudane rozpalanie ----------
@test(T)
def nieudane_rozpalanie(w):
    w.set((0x2002, 3), (0x2105, 1), (0x2064, 3), (0x2003, 65)); w.step(50); w.poke(BO + 0x1cb, 0); w.poke(BO + 0x11c, 0); w.watch = {'st': w.state, 'pz': lambda: w.bit(0x456, 0, 1)}
    cnt = None; seq = []
    for pr in (1, 2, 3):
        w.until(lambda: w.state() == 1, 9000); a = w.p
        if pr == 1: w.until(lambda: w.state() != 1, 6200); chk('3', 'proba bez plomienia trwa 6001 tikow', 6001, w.p - a, 5)
        else:
            w.step(700); z = [e for e in w.ev if e[1] == 'pz' and e[0] >= a - 2]; on = next((e[0] for e in z if e[3] == 1), None); off = next((e[0] for e in z if e[3] == 0 and on and e[0] > on), None)
            chk('3', f'proba {pr}: dawka zasobnika 0x2256*10/{pr}', 150 // pr, off - on if on and off else None, 3)
            if cnt is None:
                x = bytes(w.u.mem_read(BO + 0x1c0, 0x40)); w.step(50); y = bytes(w.u.mem_read(BO + 0x1c0, 0x40)); cnt = [0x1c0 + k for k in range(0, 0x40, 2) if struct.unpack_from('<H', y, k)[0] - struct.unpack_from('<H', x, k)[0] == 50 and struct.unpack_from('<H', y, k)[0] > 600]
            if cnt: w.poke(BO + cnt[0], 5950, 'H')
            w.until(lambda: w.state() != 1, 6200)
        seq.append(w.state()); a = w.p
        if pr == 1: w.until(lambda: w.state() == 1, 2000); chk('3', 'miedzy probami: stan 7 ok. 40 s', 400, w.p - a, 15)
        elif pr == 3: w.step(5); chk('3', 'po 3 nieudanych: alarm 139', True, 139 in w.act, 0, 'licznik'); chk('3', 'alarm 139 -> stan 10', 10, w.state(), 0, 'licznik')
    RES[-1]['uwaga'] = f'po probach stany {seq}, licznik BO+{cnt and hex(cnt[0])}'

def raport():
    ok = [x for x in OUT if x['ok'] and x['oczekiwane'] is not None]; f = lambda v: str(v).replace('|', '/'); L = ['# Weryfikacja treści opisów w emulatorze', '',
        'Plik generowany: `python3 tools/verify_dyn.py` (palnik, kocioł, pompy, CWU, CO, alarmy) i `python3 tools/verify_dyn2.py` (mieszacze, bufor, solar, kaskada, drewno), `python3 tools/verify_dyn3.py` (ramki CAN, kocioł podrzędny, rzadkie alarmy, harmonogramy, czyszczenie, magazyn), `python3 tools/verify_dyn4.py` (warianty modułów od startu, węzeł 0x57, Wi-Fi, bramka nadawania, korekta pokojowa, alarmy 1/36/201/250, cisza rusztu). Oczekiwane = wartość z `PSEUDOKOD_STEROWNIKA.md`, zmierzone = zachowanie oryginalnego firmware w emulatorze.',
        'Tik = 100 ms. Metoda „licznik”: tempo i próg sprawdzone osobno (licznik ustawiony tuż przed limitem), pełny czas nie był odczekany. Temperatury w 0,1 °C. Emulacja nie zastępuje testu na sprzęcie.', '',
        f"**Zgodne: {len(ok)} z {sum(x['oczekiwane'] is not None for x in OUT)}.**", '', '| § | Teza | Oczekiwane | Zmierzone | Metoda | Wynik | Uwaga |', '|---|---|---|---|---|---|---|']
    for x in sorted(OUT, key=lambda x: (x['test'])): L.append(f"| {x['par']} | {x['teza']} | {'–' if x['oczekiwane'] is None else f(x['oczekiwane'])} | {f(x['zmierzone'])} | {x['metoda']} | {'zapis' if x['oczekiwane'] is None else 'OK' if x['ok'] else '**NIE**'} | {f(x.get('uwaga', ''))} |")
    open(R + 'docs/WERYFIKACJA_EMULACJA.md', 'w').write('\n'.join(L) + '\n')
ACT = {}; OUT = []; NAMES = []
def spawn(w, name, fn):
    while len(ACT) >= 3: collect()
    r, wr = os.pipe(); pid = os.fork()
    if pid == 0:
        os.close(r); RES.clear(); t = time.time()
        try: fn(w)
        except Exception as e:
            import traceback; RES.append({'par': '-', 'teza': 'BLAD TESTU', 'oczekiwane': None, 'zmierzone': traceback.format_exc()[-400:], 'metoda': '-', 'ok': False})
        with os.fdopen(wr, 'w') as f: json.dump({'t': round(time.time() - t), 'r': [dict(x, test=name) for x in RES], 'al': w.al[-12:], 'ev': [e[:4] for e in w.ev[-14:]]}, f)
        os._exit(0)
    os.close(wr); ACT[pid] = (name, r)
def collect():
    fd = select.select([r for _, r in ACT.values()], [], [])[0][0]; pid = next(p for p, (_, r) in ACT.items() if r == fd); n, r = ACT.pop(pid)
    with os.fdopen(r) as f: d = f.read()
    os.waitpid(pid, 0)
    if not d: print('PADL', n, flush=True); return
    d = json.loads(d); OUT.extend(d['r']); bad = [x for x in d['r'] if not x['ok']]; print(f"== {n} {d['t']} s: {len(d['r']) - len(bad)}/{len(d['r'])}", flush=True)
    for x in d['r'] if os.environ.get('V') else bad: print('  ', 'OK ' if x['ok'] else 'NIE', x['teza'], '| oczek.', x['oczekiwane'], '| zmierz.', x['zmierzone'], x.get('uwaga', ''), flush=True)
    if bad: print('   alarmy', d['al'], 'zdarzenia', d['ev'], flush=True)
J = R + 'docs/auto/weryfikacja_emulacja.json'
def main(tt, bb):
    """uruchamia wybrane testy; wyniki podmienia w JSON po nazwie testu i przebudowuje raport z calosci"""
    sel = sys.argv[1:]; t0 = time.time(); w = World(); w.sm.run_estyma(4000); w.nf = len(w.sm.frames)
    zle = [n for n in sel if n not in tt and n not in bb]
    if zle: sys.exit(f'nieznane testy: {zle}')
    b = {k: f for k, f in bb.items() if not sel or k in sel}
    for k, f in tt.items():
        if not sel or k in sel: spawn(w, k, f)
    if b:
        go5(w); print('stan', w.state(), 'po', round(time.time() - t0), 's', flush=True)
        for k, f in b.items(): spawn(w, k, f)
    while ACT: collect()
    print(f"RAZEM {sum(x['ok'] for x in OUT)}/{len(OUT)} w {round(time.time() - t0)} s"); nowe = {x['test'] for x in OUT}
    if os.environ.get('BEZ_ZAPISU'): return
    OUT.extend(x for x in (json.load(open(J)) if os.path.exists(J) else []) if x['test'] not in nowe); OUT.sort(key=lambda x: x['test'])
    raport(); json.dump(OUT, open(J, 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__': main(T, BURN)
