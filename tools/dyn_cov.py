#!/usr/bin/env python3
"""Pokrycie dynamiczne funkcji: ktore funkcje wykonuja sie w danym scenariuszu (hook CODE na wejsciach funkcji)
+ migawka RAM do rozwiazywania wskaznikow w tools/re_auto.py.
Scenariusze: start jalowy; fork() na kazdym nowym stanie palnika w trakcie rozgrzewki pellet; ze stanu 5: bufor+solar+CWU, CO1-4, kaskada,
drewno, wylaczenie, magazyn/cisnienie/przeglad, brak modulow.
Wynik: docs/auto/dyn_cov.json (scenariusz -> funkcja -> pary r0, r1 z wejscia) i docs/auto/ram.bin.gz (0x20000000..0x20030000 po starcie, bez sekretow).
Uzycie: python3 tools/dyn_cov.py"""
import os, sys, json, csv, gzip, collections, select, time
sys.path.insert(0, '/home/user/estyma_re/tools')
from tx_taint2 import *
import fn_list
FN = [r['addr'] for r in fn_list.load() if r['klasa_v4'] != 'DANE' and (r['addr'] < 0x08080000 or r['klasa_v4'] == 'NOWA')]
HIT = collections.defaultdict(set)   # funkcja -> {(r0, r1)}, najwyzej 40 par
CNT = collections.Counter(); HK = {}
def hit(uc, ad, s, d):
    CNT[ad] += 1; h = HIT[ad]
    if len(h) < 40: h.add((uc.reg_read(UC_ARM_REG_R0), uc.reg_read(UC_ARM_REG_R1)))
def hooks_on():
    for a in FN: HK[a] = sm.e.uc.hook_add(UC_HOOK_CODE, hit, begin=a, end=a + 1)
def prune():
    """Zdejmij hooki funkcji goracych (nasycone albo > 3000 wywolan): dalsze trafienia nic nie wnosza, a kosztuja czas."""
    for a in [a for a in HK if len(HIT[a]) >= 40 or CNT[a] > 3000]: sm.e.uc.hook_del(HK.pop(a))
def snap(): return {hex(k): sorted(v) for k, v in sorted(HIT.items()) if v}
def save_ram(u):
    lo, n = 0x20000000, 0x30000
    b = bytearray(u.mem_read(lo, n))
    for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):       # wyczysc sekrety (Wi-Fi, PIN)
        i = int(r['id'])
        if 0x3730 <= i <= 0x373B or i == 0x2170:
            a = int(r['ram'], 16) - lo
            if 0 <= a < n: b[a:a + 4] = b'\0' * 4
    with gzip.GzipFile('/home/user/estyma_re/docs/auto/ram.bin.gz', 'wb', mtime=0) as f: f.write(bytes(b))
ACT = {}; OUT = {}
def spawn(name, sdos, base, nodes, secs):
    while len(ACT) >= 3: collect()
    r, w = os.pipe(); pid = os.fork()
    if pid == 0:
        os.close(r); hooks_on()
        for i, v in sdos: sm.sdo_write(i, v)
        B = {k: list(v) for k, v in BASE.items()}; B.update(base)
        for _ in range(secs):
            for n in nodes: sm.inject(0x700 + n, b'\x05', 1)
            for c, ws in B.items(): sm.inject(c, struct.pack('<4H', *ws))
            sm.run_estyma(1000); prune()
        with os.fdopen(w, 'w') as f: f.write(json.dumps(snap()))
        os._exit(0)
    os.close(w); ACT[pid] = (name, r)
def collect():
    fd = select.select([r for _, r in ACT.values()], [], [])[0][0]
    pid = next(p for p, (_, r) in ACT.items() if r == fd); n, r = ACT.pop(pid)
    with os.fdopen(r) as f: d = f.read()
    st = os.waitpid(pid, 0)[1]
    if st or not d: print('BLAD', n, st, flush=True); return
    OUT[n] = json.loads(d); print(n, len(OUT[n]), flush=True)
if __name__ == '__main__':
    sm = Sim(); u = sm.e.uc; T0 = time.time()
    hooks_on(); u.mem_write(0x20020f5b, bytes([1])); sm.run_estyma(4000); save_ram(u)
    OUT['start_jalowy'] = snap(); print('start', len(HIT), flush=True)
    for h in HK.values(): u.hook_del(h)
    HK.clear(); HIT.clear(); CNT.clear()
    for i, v in ((8194, 3), (8453, 1), (8292, 3), (8195, 65)): sm.sdo_write(i, v)
    for _ in range(5): feed(sm)
    u.mem_write(BO + 0x1cb, bytes([0])); u.mem_write(BO + 0x11c, bytes([0]))
    t1 = None; prev = None
    for t in range(1500):
        BASE[0x4d6][3] = 3000 if (t1 is not None and t >= t1 + 120) else 4500
        BASE[0x2d6][0] = raw((30 + min(35, max(0, (t - (t1 or t)) / 4.0))) * 10) if t1 else raw(300)
        s = u.mem_read(BO + 0x11c, 1)[0]
        if s != prev: spawn(f'pellet_stan_{s}', [], {}, (0x56,), 20); prev = s       # odgalezienie na kazdym nowym stanie palnika
        feed(sm); s = u.mem_read(BO + 0x11c, 1)[0]
        if s == 1 and t1 is None: t1 = t
        if s == 5 and t > (t1 or 0) + 130: break
    print('stan', s, 't', t, round(time.time() - T0), 's', flush=True)
    BASE[0x2d6][0] = raw(650); BASE[0x4d6][3] = 3000
    b45 = {0x2c5: [raw(350), raw(400), raw(300), 0], 0x3c5: [raw(330), raw(900), raw(400), raw(300)], 0x4c5: [raw(300), raw(310), 0, 0]}
    c40 = {0x2c0: [raw(300)] * 4, 0x3c0: [raw(300)] * 4, 0x4c0: [raw(300)] * 4}
    SC = {'pellet_stan_5': ([], {}, (0x56,), 40),
          'bufor_solar_CWU': ([(0x2107, 1), (0x2108, 1), (0x2106, 1), (0x2014, 3)], b45, (0x56, 0x45), 40),
          'CO1-4_mieszacze': ([(0x2105, 4), (0x3502, 1)] + [(0x2064 + k, 3) for k in range(4)] + [(0x22a5 + k, 1) for k in range(4)], c40, (0x56, 0x40), 40),
          'kaskada': ([(0x2107, 1), (0x350c, 1), (0x351a, 3), (0x3517, 1)], b45, (0x56, 0x45, 0x6f, 0x70, 0x71), 40),
          'wylaczenie': ([(0x2005, 0)], {}, (0x56,), 60),
          'drewno': ([(0x299f, 1), (0x3001, 1)], {}, (0x56,), 60),
          'magazyn_cisnienie_przeglad': ([(0x3525, 1), (0x350d, 1), (0x3718, 1)], {}, (0x56, 0x57, 0x7f), 60),
          'brak_modulow': ([], {k: [0, 0, 0, 0] for k in BASE}, (), 60)}
    for n, a in SC.items(): spawn(n, *a)
    while ACT: collect()
    json.dump(OUT, open('/home/user/estyma_re/docs/auto/dyn_cov.json', 'w'), separators=(',', ':')); print('koniec', round(time.time() - T0), 's')
