#!/usr/bin/env python3
"""Trzecia czesc sprawdzania TRESCI opisow (runda 98): ramki CAN panelu, rola kotla podrzednego, rzadkie alarmy, harmonogramy,
czyszczenie wymiennika, magazyn paliwa. Zasady jak w verify_dyn.py. Zegar RTC jest podstawiany (rtc()).
Uzycie: python3 tools/verify_dyn3.py [nazwa ...]; wyniki sa DOPISYWANE do docs/auto/weryfikacja_emulacja.json."""
import sys, collections; sys.path.insert(0, '/home/user/estyma_re/tools')
import verify_dyn as vd
from verify_dyn2 import *
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_LR, UC_ARM_REG_PC
T3 = {}; B3 = {}
PDO = lambda *b: list(struct.unpack('<4H', bytes(b).ljust(8, b'\0')))
def rtc(w, wd=0, h=12, m=0, s=0, d=23):
    """podstawia HAL_RTC_GetTime/GetDate; w.clk = [dzien tyg. jak zapisuje go panel (0x08049324): 0 = pon. .. 6 = nd., godz, min, sek, dzien, miesiac, rok]; zegar stoi, zmienia go test"""
    w.clk = [wd, h, m, s, d, 12, 26]
    def hk(uc, a, sz, u):
        c = w.clk; uc.mem_write(uc.reg_read(UC_ARM_REG_R1), bytes(c[1:4]) if a == 0x08028f18 else bytes([c[0], c[5], c[4], c[6]]))
        uc.reg_write(UC_ARM_REG_R0, 0); uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1)
    for a in (0x08028f18, 0x08028ff8): w.u.hook_add(UC_HOOK_CODE, hk, begin=a, end=a)
def teraz(w): return w.m(0x20008d1c + 0xc, 'I')          # znacznik czasu liczony przez panel z RTC

# ---------- ramki CAN ----------
OKR = {**{0x240 + n: 50 for n in range(8)}, 0x256: 50, **{0x340 + n: 51 for n in range(8)}, 0x356: 51, **{0x440 + n: 52 for n in range(8)}, 0x456: 52, **{0x540 + n: 53 for n in range(8)}, 0x556: 53,
       **{0x278 + n: 50 for n in (0, 2, 3, 4, 5, 6, 7)}, **{0x378 + n: 51 for n in (0, 2, 3, 4, 5, 6, 7)}, 0x201: 10, 0x250: 2, 0x254: 10, 0x255: 10, 0x26f: 10, 0x270: 10, 0x271: 10, 0x704: 10}
def zbierz(w, n):
    g = collections.defaultdict(list); k = len(w.sm.frames); p = w.p
    for _ in range(n):
        w.step(); [g[i].append((w.p - p, dl, d[:dl])) for t, i, dl, d in w.sm.frames[k:]]; k = len(w.sm.frames)
    return g
@test(T3)
def ramki_okresowe(w):
    w.step(260); g = zbierz(w, 1280); per = {i: collections.Counter(b[0] - a[0] for a, b in zip(v, v[1:])).most_common(1)[0][0] for i, v in g.items() if i in OKR and len(v) > 1}
    chk('CAN', 'zestaw ID okresowych (bez 0x584 i 0x601-0x67F) = tabela', sorted(map(hex, OKR)), sorted(hex(i) for i in g if i != 0x584 and not 0x601 <= i <= 0x67f)); chk('CAN', 'okresy [tiki] = tabela', True, per == OKR); RES[-1]['uwaga'] = str({hex(i): p for i, p in per.items() if OKR[i] != p})
    chk('CAN', 'DLC 4 tylko w 0x24n i 0x256, DLC 1 w 0x704, reszta 8', True, all({x[1] for x in v} == {4 if 0x240 <= i < 0x248 or i == 0x256 else 1 if i == 0x704 else 8} for i, v in g.items()))
    s = [(t, i) for i, v in g.items() if 0x601 <= i <= 0x67f for t, dl, d in v if d[:4].hex() == '40181002']; s.sort(); chk('CAN', 'skaner wezlow 0x1018:02: 1 ramka na tik, obieg 128 tikow (127 wezlow + 1 pusty)', [1270, True], [len(s), all(sum(i == j for _, i in s) == 10 for j in range(0x601, 0x680))], 0)
    chk('CAN', 'heartbeat: dana 05', ['05'], sorted({d.hex() for _, _, d in g[0x704]}))
@test(T3)
def ramki_brak_modulow(w):
    w.nodes = set(); w.step(400); g = zbierz(w, 200); chk('CAN', 'bez zadnego modulu panel nadaje te same ID (tlem nie steruje obecnosc)', sorted(map(hex, OKR)), sorted(hex(i) for i in g if i != 0x584 and not 0x601 <= i <= 0x67f))
def _zm(w, i, par, v):
    w.nodes |= {0x40, 0x7e}; w.step(120); k = len(w.sm.frames); w.until(lambda: any(q[1] == i for q in w.sm.frames[k:]), 80); w.step(3 if i == 0x201 else 13); w.set((par, v)); g = zbierz(w, 80)
    chk('CAN', f'0x{i:03X}: zmiana danych -> ramka w nastepnym tiku, potem pelny okres', [1, 1 + OKR[i]], [x[0] for x in g[i][:2]])
for _i, _p in ((0x256, 0x229d), (0x356, 0x2295), (0x456, 0x2293), (0x556, 0x2283), (0x201, 0x2283), (0x340, 0x229f), (0x27e, 0x2285)): T3[f'ramka_zmiana_{_i:x}'] = lambda w, i=_i, p=_p: _zm(w, i, p, 2)
BR = 0x2002466C                                          # +9 = inny panel nadaje, +0xA = rozruch zakonczony
@test(T3)
def bramka_nadawania(w):
    ok = lambda: w.m(BR + 9) == 0 and w.m(BR + 0xa) == 1; chk('CAN', 'praca normalna: nadawanie dozwolone', True, ok())
    for i, ex in ((0x23f, True), (0x240, False), (0x257, False), (0x258, True)):
        w.sm.inject(i, bytes(4), 4); w.step(2); chk('CAN', f'odebrana ramka 0x{i:03X} -> nadawanie {"dalej dozwolone" if ex else "WSTRZYMANE (poza 0x604)"}', ex, ok()); t = w.until(ok, 200) if not ex else None
        if not ex: chk('CAN', f'powrot nadawania po ciszy na 0x240-0x257', 101, t, 3)
@test(T3)
def slave_ramki(w):
    """zadana slave wpisana wprost do 0x200D (kaskada wylaczona, wiec nikt jej nie nadpisuje); temperatura z odpowiedzi SDO 0x585"""
    def go(z, t):
        w.poke(int(PAR[0x200d]['ram'], 16), z, 'H')
        for _ in range(40):
            if w.p % 10 == 0: w.sm.inject(0x585, bytes([0x42, 1, 0x20, 1]) + struct.pack('<i', t))
            w.step()
        return w.P(0x200a), next(d[4] for _, i, dl, d in reversed(w.sm.frames) if i == 0x605 and d[0] == 0x20), w.out[0x26f][0]
    w.step(30); chk('CAN', 'temperatura slave z odpowiedzi 0x585 na odczyt 0x2001; 0x605 zapis 0x3004 = zadana; 0x26F B0 = 1, gdy T < zadana - 5', [700, 85, 1], list(go(85, 700)))
    for t, e in ((820, 1), (860, 0), (820, 0), (790, 1)): chk('CAN', f'0x26F B0 przy zadanej 85 i T = {t / 10}: histereza 80/85', e, go(85, t)[2])
    chk('CAN', 'komenda 7 (stop): 0x26F B0 = 0', 0, go(7, 700)[2]); w.step(300); chk('CAN', 'slave zamilkl: po 10 s bez SDO panel bierze ostatni odczyt z 0x1EF, a gdy go nie bylo, 0x200A = 19990 (brak danych), bez alarmu', [19990, []], [w.P(0x200a), sorted(w.act)])
    for _ in range(60):
        if w.p % 10 == 0: w.sm.inject(0x1ef, struct.pack('<4H', int(raw(500)), 0, 0, 0))
        w.step()
    chk('CAN', 'bez SDO: zapasowo 0x1EF w0 = surowy odczyt NTC (50,0 C)', 500, w.P(0x200a), 5)

@test(T3)
def bity_stale(w):
    f = lambda: (w.out[0x256][2], w.out[0x445][6], w.out[0x546][:2].hex()); w.nodes |= {0x45, 0x46}; w.step(150); o = [f()]
    for z in (lambda: w.set((0x2005, 0)), lambda: w.set((0x2005, 1), (0x299e, 1)), lambda: w.set((0x299e, 2)), lambda: w.set((0x299e, 0), (0x2286, 1)), lambda: w.B.__setitem__(0x1d6, PDO(1)), lambda: w.B[0x2d6].__setitem__(0, raw(950)), lambda: setattr(w, 'nodes', set())): z(); w.step(120); o.append(f())
    chk('CAN', '0x256 B2 = 20, 0x445 B6 = 01, 0x546 B0-1 = 21 42 stale: kociol wyl., 0x299E 0/1/2, test pompy, STB, przegrzanie, brak modulow', [[32, 1, '2142']], [list(x) for x in sorted(set(o))]); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}'

# ---------- kocioł podrzedny (panel jako SLAVE) ----------
@test(T3)
def podrzedny(w):
    bez_cwu(w); w.set((0x2002, 2), (0x2064, 0)); w.B[0x2d6][0] = raw(500); w.step(100); chk('12', 'bez zadan: 0x2004 = 7', 7, w.P(0x2004))
    def go(v, n):
        for _ in range(n):
            if w.p % 10 == 0 and v is not None: w.set((0x3004, v))
            w.step()
    go(85, 60); chk('12', 'zapis 0x3004 = 85 co 1 s -> zadana 0x2004 obcieta do 80, mode 3 (grzej)', [80, 3], [w.P(0x2004), w.m(BO + 0xf2)]); go(65, 60); chk('12', '0x3004 = 65 -> zadana 65', 65, w.P(0x2004)); go(30, 60); chk('12', '0x3004 = 30 -> zadana podniesiona do 60', 60, w.P(0x2004))
    go(65, 20); a = w.p; t = w.until(lambda: w.P(0x2004) == 7, 500); chk('12', 'master zamilkl -> zadana 7 po 300 tikach od ostatniego zapisu >= 8', 300, t, 12)
    go(65, 20); w.set((0x3004, 7)); w.step(1); a = w.p
    while w.P(0x2004) != 7 and w.p - a < 500: go(7, 1)
    chk('12', 'komenda 7 (stop) nie wylacza od razu: tez dopiero po 300 tikach', 300, w.p - a, 12); w.step(20); w.B[0x2d6][0] = raw(500); g = zbierz(w, 30); chk('12', 'podrzedny nadaje jako ten sam wezel 4 (0x704, 0x584)', [True, True], [0x704 in g, 0x584 in g])

# ---------- alarmy ----------
@test(T3)
def stb(w):
    w.set((0x2002, 3), (0x2003, 65), (0x2105, 1)); w.step(60); chk('14', 'przed: mode 3', 3, w.m(BO + 0xf2)); w.B[0x1d6] = PDO(0xfe); w.step(60); chk('14', '0x1D6 B0 bity 1-7 bez wplywu na STB', False, 5 in w.act)
    w.B[0x1d6] = PDO(1); a = w.p; w.until(lambda: 5 in w.act, 100); chk('14', 'STB = 0x1D6 B0 bit 0 = 1 -> alarm 5 do 6 s', True, w.p - a <= 60); w.step(20); chk('14', 'alarm 5 -> mode 0', 0, w.m(BO + 0xf2)); RES[-1]['uwaga'] = f'po {w.p - a - 20} tikach; pompa kotla {PK(w)()}, CO1 {w.bit(0x256, 0, 2)}'
    w.B[0x1d6] = PDO(0); w.step(60); chk('14', 'STB ustapil: wpis nieaktywny, ale mode 0 do potwierdzenia', [False, 0], [5 in w.act, w.m(BO + 0xf2)]); ack(w); w.step(30); chk('14', 'po potwierdzeniu mode 3', 3, w.m(BO + 0xf2))
@test(T3)
def czujnik_powrotu(w):
    w.set((0x2002, 3), (0x2003, 65), (0x2105, 1), (0x2064, 3), (0x350a, 1)); w.B[0x2d6][0] = raw(500); w.B[0x3d6][1] = raw(400); w.step(300); chk('14', 'czujnik powrotu sprawny: brak alarmu 3, mode 3', [False, 3], [3 in w.act, w.m(BO + 0xf2)]); w.B[0x3d6][1] = 0; w.step(700); chk('14', 'czujnik powrotu 0 -> alarm 3', True, 3 in w.act); RES[-1]['uwaga'] = f'mode {w.m(BO + 0xf2)}, pompa kotla {PK(w)()}'
    chk('14', 'alarm 3 nie zatrzymuje kotla (nie jest w zbiorze blokujacych)', True, w.m(BO + 0xf2) != 0)
@test(T3)
def przeglad_52(w):
    rtc(w); w.step(30); n = teraz(w); chk('14', 'zegar panelu liczony z RTC (znacznik czasu unixowy)', True, abs(n - 1797998398 - 0) < 40 * 86400); w.set((0x3718, n - 100)); w.set((0x3719, n - 13 * 86400)); w.step(30); o = 0x20021fc4
    chk('14', 'termin minal, potwierdzenie 13 dni temu -> brak 52', False, 52 in w.act); w.set((0x3719, n - 15 * 86400)); w.step(30); chk('14', 'potwierdzenie 15 dni temu -> alarm 52', True, 52 in w.act)
    chk('14', 'alarm 52 nie zatrzymuje kotla', True, w.m(BO + 0xf2) != 0); ack(w); w.step(30); chk('14', 'potwierdzenie kasuje 52 i zapisuje 0x3719 = teraz', [False, teraz(w)], [bool(act(w, 52) & 1), w.P(0x3719)], 0); w.set((0x3718, 0)); w.step(30); chk('14', 'termin 0 -> brak 52', 0, act(w, 52) & 1)
@test(T3)
def przeglad_przyszly(w): rtc(w); w.step(30); w.set((0x3718, teraz(w) + 1000)); w.step(60); chk('14', 'termin w przyszlosci -> brak 52', False, 52 in w.act)
def _mod(w, nm, kv, node, kod, tp=()):
    w.set(*kv); w.step(400); chk('14', f'{nm}: modul 0x{node:02X} potrzebny, a nieobecny -> alarm {kod}', True, kod in w.act); chk('14', f'alarm {kod} nie zatrzymuje kotla', True, w.m(BO + 0xf2) != 0)
    for c, v in tp: w.B[c] = v
    w.nodes |= {node}; a = w.p; w.until(lambda: kod not in w.act, 400); chk('14', f'alarm {kod}: kasowany po powrocie modulu (do 2 s)', True, w.p - a <= 20); w.step(100); w.nodes -= {node}; a = w.p; t = w.until(lambda: kod in w.act, 1000); RES.append({'par': '14', 'teza': f'zapis: alarm {kod} po zaniku modulu [tiki]', 'oczekiwane': None, 'zmierzone': t, 'metoda': 'zapis', 'ok': True})
@test(T3)
def modul_100(w): _mod(w, 'CO3', ((0x2105, 3),), 0x40, 100, ((0x1c0, PDO(0)), (0x2c0, PDO(0))))
@test(T3)
def modul_105(w): _mod(w, 'solar', ((0x2108, 1),), 0x45, 105, ((0x1c5, PDO(0)), (0x2c5, PDO(0)), (0x3c5, PDO(0)), (0x4c5, PDO(0))))
@test(T3)
def modul_115(w): _mod(w, 'lambda', ((0x2123, 1),), 0x50, 115, ((0x1d0, PDO(0, 17)), (0x2d0, [0, 0, 0, 1000])))
@test(T3)
def modul_123(w): _mod(w, 'magazyn paliwa', ((0x3525, 1),), 0x7f, 123, ((0x1ff, PDO(0)), (0x2ff, PDO(0))))
@test(T3)
def serwis_160_161(w):
    S = 0x20022314; w.set((0x3124, 1), (0x3123, 1)); w.step(30)
    for v, e in ((299, []), (300, [161]), (1499, [161]), (1500, [160, 161])):
        w.poke(S, v, 'I'); w.step(20); chk('13', f'suma paliwa {v} kg -> alarmy serwisowe {e}', e, sorted(w.act & {160, 161}), 0, 'licznik')
    chk('13', 'chwila zgloszenia zapisana jako nowa podstawa (0x3125 = 1500)', 1500, w.m(0x200210e8, 'I')); ack(w); w.step(20); chk('14', 'potwierdzenie kasuje 160 i 161', [0, 0], [act(w, 160) & 1, act(w, 161) & 1]); w.poke(S, 1798, 'I'); w.step(20); chk('13', 'palnik: nastepny alarm dopiero po kolejnych 300 kg', 0, act(w, 161) & 1); w.poke(S, 1800, 'I'); w.step(20); chk('13', 'palnik: 1800 kg -> znow 161', 1, act(w, 161) & 1)
@test(T3)
def serwis_wylaczony(w): w.step(20); w.poke(0x20022314, 5000, 'I'); w.step(30); chk('13', '0x3123 = 0x3124 = 0 (domyslnie): alarmow 160/161 nie ma', [], sorted(w.act & {160, 161}))
@test(T3)
def rezerwa_151(w):
    rtc(w); w.nodes |= {0x7f}; w.set((0x3525, 1), (0x3529, 1)); w.B[0x1ff] = PDO(0)
    for v, p, z in ((2100, 0, True), (1900, 1, False), (2100, 0, True)): w.B[0x2ff] = [0, 60000, v, 0]; w.step(40); chk('14', f'rezerwa: 0x2FF w2 = {v} -> 0x352A = {p}, alarm 151 {"jest" if z else "brak"} (prog 2000)', [p, z], [w.P(0x352a), 151 in w.act])
    chk('14', 'alarm 151 nie zatrzymuje kotla', True, w.m(BO + 0xf2) != 0); w.set((0x3529, 0)); w.step(40); chk('14', '0x3529 = 0 -> brak 151', False, 151 in w.act)
@test(T3)
def magazyn_czujnik(w):
    rtc(w); w.nodes |= {0x7f}; w.set((0x3525, 1), (0x3529, 0)); w.B[0x1ff] = PDO(0)
    for v, p in ((60000, 0), (2100, 0), (1900, 1), (0, 1)): w.B[0x2ff] = [0, v, 0, 0]; w.step(40); chk('13.1', f'czujnik pelnego: 0x2FF w1 = {v} -> 0x3524 = {p} (pelny ponizej 2000)', p, w.P(0x3524))
    w.B[0x2ff] = [0, 60000, 0, 0]; w.B[0x1ff] = PDO(255, 255); w.step(40); chk('13.1', '0x1FF w0 nie wplywa na czujnik pelnego', 0, w.P(0x3524))
@test(T3)
def dzien_tygodnia(w):
    import datetime; cap = []
    def h(uc, a, s, d): p = uc.reg_read(UC_ARM_REG_R1); cap.append(bytes(uc.mem_read(p, 4))); uc.reg_write(UC_ARM_REG_R0, 0); uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1)
    w.u.hook_add(UC_HOOK_CODE, h, begin=0x08028f78, end=0x08028f78); z = []
    for k in [*range(14), 69, 70, 71, 430, 800, 1165]:
        x = datetime.date(2026, 12, 21) + datetime.timedelta(k); c = w.u.context_save(); w.sm.e.call(0x08049324, struct.unpack('<2I', struct.pack('<BBBBHH', 0, x.day, x.month, 0, x.year, 0)), maxins=100000); w.u.context_restore(c); z.append(cap[-1][0] == x.weekday())
    chk('8', 'ustawianie daty (0x08049324): do RTC trafia dzien 0 = poniedzialek .. 6 = niedziela (20 dat, takze luty 2028)', 20, sum(z))
@test(T3)
def antylegionella(w):
    rtc(w, 1, 0, 59, 50); w.set((0x2106, 1), (0x2297, 1), (0x2014, 3)); w.B[0x3d6][0] = raw(400); w.step(100); w.clk[1:4] = [1, 0, 0]; w.step(30); chk('9', 'antylegionella: wtorek (1) 01:00:00 -> nie rusza', 45, w.P(0x201a)); w.clk[:4] = [2, 0, 59, 50]; w.step(30); w.clk[1:4] = [1, 0, 0]; w.step(30); chk('9', 'antylegionella: sroda (2) 01:00:00 -> zadana CWU 0x201C = 70', 70, w.P(0x201a))
RZ, RP = 0x20022288, 0x20010b48                          # odbiorniki ramek radiowych: zewnetrzny (0x48), pokojowy 1 (0x49)
def radio(w):
    """czujniki radiowe: wybor obiektu czujnika nastepuje przy starcie panelu, wiec tu wskazniki przepiete recznie"""
    w.set((0x3505, 2), (0x22a1, 5), (0x2105, 1), (0x2064, 3)); w.poke(0x20024630 + 8, RZ, 'I'); w.poke(0x20020904, RP, 'I'); w.nodes |= {0x48, 0x49}; w.B[0x1c8] = w.B[0x1c9] = PDO(0, 215, 0, 0xb8, 0x0b); w.step(60)
@test(T3)
def radio_dane(w):
    radio(w); chk('CAN', 'czujnik radiowy TPDO1: bajty 1-2 = temperatura 0,1 C, bajty 3-4 = bateria mV', [215, 3000, 215, 3000], [w.P(0x215f), w.P(0x3724), w.P(0x2016), w.P(0x2309)]); chk('14', 'odczyt poprawny -> brak alarmow 20 i 36', [], sorted(w.act & {20, 36}))
@test(T3)
def radio_bateria(w):
    radio(w); c1, c2 = 0x20020970 + 0x22 - 0, 0x20024794; w.B[0x1c8] = PDO(0, 215, 0, *struct.pack('<H', 2499)); w.B[0x1c9] = PDO(0, 215, 0, *struct.pack('<H', 1999)); a = w.m(0x20020970 + 0x22, 'H'); w.step(20); x = w.m(0x20020970 + 0x22, 'H'); w.step(600); y = w.m(0x20020970 + 0x22, 'H'); chk('14', 'bateria pokojowego < 2000 mV: licznik 10800 maleje o 1/s', 60, x - y, 1); w.poke(0x20020970 + 0x22, 3, 'H'); w.step(30); chk('14', 'licznik 0 -> alarm 251 nie wczesniej', False, 251 in w.act); w.step(30); chk('14', 'po 10800 s -> alarm 251', True, 251 in w.act, 0, 'licznik')
    w.B[0x1c9] = PDO(0, 215, 0, *struct.pack('<H', 2000)); w.step(30); chk('14', 'bateria 2000 mV -> 251 kasowany', False, 251 in w.act)
@test(T3)
def radio_cisza(w):
    radio(w); chk('14', 'limit ciszy czujnika radiowego = 108000 tikow (3 h)', 108000, w.m(RZ + 0x28, 'I')); w.nodes -= {0x48, 0x49}; w.step(50); [w.poke(r + 0x20, 107990, 'I') for r in (RZ, RP)]; w.step(5); chk('14', 'przed limitem: brak 20 i 36', [], sorted(w.act & {20, 36})); w.step(400); chk('14', 'po 3 h ciszy -> alarmy 20 i 36', [20, 36], sorted(w.act & {20, 36}), 0, 'licznik')

# ---------- harmonogramy ----------
def _har(w, odczyt, nm, komf, eko, maski, par):
    """maski: {dzien 0..6: maska}; sprawdza kazda krawedz i zmiane dnia"""
    w.set(*[(par[d], m) for d, m in maski.items()])
    for wd, h, mi, ex in ((0, 5, 59, 0), (0, 6, 0, 1), (0, 21, 59, 1), (0, 22, 0, 0), (1, 6, 0, 0), (1, 23, 59, 1), (2, 0, 0, 1), (2, 1, 0, 0), (6, 12, 0, 1), (6, 13, 0, 0), (7, 12, 0, 1)):
        w.clk[:3] = [wd, h, mi]; w.step(60); chk('8', f'{nm}: dzien {wd} (0 = pon., 7 = znow pon.), {h:02d}:{mi:02d} -> {"komfort" if ex else "eco"}', komf if ex else eko, odczyt())
MK = {0: 4194240, 1: 1 << 23, 2: 1, 6: 1 << 12}
@test(T3)
def harmonogram_co(w): rtc(w); w.set((0x2105, 1), (0x2064, 2), (0x2142, 0), (0x2146, 45)); w.B[0x2d6][0] = raw(600); _har(w, lambda: w.P(0x2166), 'CO1', 210, 180, MK, {d: 0x2126 + 4 * d for d in range(7)})
@test(T3)
def harmonogram_cwu(w): rtc(w); w.set((0x2106, 1), (0x2014, 2)); w.B[0x3d6][0] = raw(350); _har(w, lambda: w.P(0x201a), 'CWU', 45, 30, MK, dict(zip(range(7), (0x2154, 0x2155, 0x2156, 0x2157, 0x2158, 0x2159, 0x2160))))
@test(T3)
def harmonogram_kociol(w): rtc(w); bez_cwu(w); w.set((0x2002, 1), (0x2003, 65)); _har(w, lambda: w.P(0x2004), 'kociol, program 1', 65, 7, MK, {d: 0x2209 + d for d in range(7)})
@test(T3)
def harmonogram_kociol_auto(w):
    rtc(w); bez_cwu(w); w.set((0x2002, 0), (0x2105, 1), (0x2064, 3), (0x2142, 0), (0x2146, 60)); w.B[0x2d6][0] = raw(500); w.set((0x2209, 1 << 12)); w.step(100); chk('2.1', 'program 0 (auto wg harmonogramu), godzina aktywna: zadana z odbiorow (60 + 10)', 70, w.P(0x2004)); w.clk[1] = 13; w.step(100); chk('2.1', 'program 0, godzina nieaktywna: zadana 7 mimo zapotrzebowania CO', 7, w.P(0x2004)); w.set((0x2002, 2)); w.step(100); chk('2.1', 'program 2 (auto): harmonogram kotla nie dziala', 70, w.P(0x2004))

# ---------- czyszczenie wymiennika ----------
W = lambda w: w.bit(0x27e, 0, 2)
def czy(w, *kv): rtc(w); w.nodes |= {0x7e}; w.B[0x1fe] = PDO(0); w.set((0x3121, 20), (0x2002, 3), (0x2003, 65), (0x3122, 10), *kv); w.B[0x2d6][0] = raw(300); w.watch = {'c': lambda: W(w)}
@test(T3)
def czyszczenie_start(w): czy(w); w.step(600); d = dur(w, 'c', 1); chk('12', 'po starcie systemu, gdy kociol ma grzac: jedno czyszczenie', 1, len(d)); chk('12', 'dlugosc czyszczenia 0x3121 = 20 s', 200, d and d[0][1], 2)
if 1:
    @test(T3)
    def czyszczenie_cisza(w): czy(w, (0x216b, 1)); w.clk[1] = 23; w.step(400); chk('12', '0x216B = 1, godz. 23 (cisza 22-6): czyszczenie wstrzymane', 0, len(dur(w, 'c', 1))); w.clk[1] = 6; w.step(400); chk('12', 'koniec ciszy (6:00) -> zalegle czyszczenie rusza', 1, len(dur(w, 'c', 1)))
    @test(T3)
    def czyszczenie_cisza_wyl(w): czy(w, (0x216b, 0)); w.clk[1] = 23; w.step(400); chk('12', '0x216B = 0: czyszczenie takze w godzinach ciszy', 1, len(dur(w, 'c', 1)))
    @test(T3)
    def czyszczenie_zero(w): czy(w, (0x3121, 0)); w.step(400); chk('12', '0x3121 = 0 (domyslnie w 180): wyjscie nie rusza', 0, len(dur(w, 'c', 1)))
    @test(T3)
    def czyszczenie_bez_grzania(w): czy(w, (0x2005, 0)); w.step(600); chk('12', 'kociol wylaczony (mode != 3): czyszczenie po starcie nie rusza', 0, len(dur(w, 'c', 1)))
@test(B3)
def czyszczenie_okres(w):
    rtc(w); w.nodes |= {0x7e}; w.B[0x1fe] = PDO(0); w.step(20); w.set((0x3121, 20), (0x3122, 10)); w.watch = {'c': lambda: W(w), 'pal': lambda: w.m(BO + 0x11e)}; w.step(6600); d = [x[0] for x in dur(w, 'c', 1)]; w.step(5900); d = [x[0] for x in dur(w, 'c', 1)]
    chk('12', 'palnik pracuje: czyszczenie co 0x3122 = 10 min pracy palnika (6000 tikow)', 6000, d[-1] - d[-2] if len(d) > 1 else None, 15); RES[-1]['uwaga'] = f'poczatki {d}'

# ---------- magazyn paliwa ----------
M1, M2 = (lambda w: w.bit(0x27f, 0, 2)), (lambda w: w.bit(0x27f, 0, 4))
def mag(w, kg, *kv, h=12):
    rtc(w, h=h); w.nodes |= {0x7f}; w.B[0x1ff] = PDO(0); w.B[0x2ff] = [0, 60000, 0, 0]; w.set((0x3601, kg), (0x3600, 100), *kv); w.step(30); w.watch = {'1': lambda: M1(w), '2': lambda: M2(w)}; w.set((0x3525, 1))
@test(T3)
def magazyn_cykl(w):
    mag(w, 40); w.step(1200); a, b = dur(w, '1', 1), dur(w, '2', 1)
    for t, e, g in (('silnik 1 pracuje 5 + 30 + 5 = 40 s', 400, a[0][1]), ('okres cyklu 55 s', 550, a[1][0] - a[0][0]), ('silnik 2 startuje 5 s po silniku 1', 50, b[0][0] - a[0][0]), ('silnik 2: praca 10 s', 100, b[0][1]), ('silnik 2: okres 20 s', 200, b[1][0] - b[0][0])): chk('13.1', 'zapas 40 %: ' + t, e, g, 1)
@test(T3)
def magazyn_progi(w): mag(w, 51); w.step(150); chk('13.1', 'zapas 51 % poza cisza -> nie rusza', 0, M1(w)); w.set((0x3601, 49)); w.step(150); chk('13.1', 'zapas 49 % -> rusza', 1, M1(w))
@test(T3)
def magazyn_cisza(w): mag(w, 70); w.step(150); chk('13.1', '70 % poza cisza -> nie rusza', 0, M1(w)); w.clk[1] = 22; w.step(150); chk('13.1', 'poczatek ciszy (22:00), 70 % < 80 % -> doladowanie', 1, M1(w))
@test(T3)
def magazyn_w_ciszy(w): mag(w, 90, h=23); w.step(100); w.set((0x3601, 30)); w.step(200); chk('13.1', 'w trakcie ciszy spadek do 30 % -> brak nowego startu', 0, M1(w)); w.clk[1] = 6; w.step(200); chk('13.1', 'po ciszy (6:00) 30 % -> rusza', 1, M1(w))
@test(T3)
def magazyn_pelny(w):
    mag(w, 40); w.step(200); w.B[0x2ff] = [0, 0, 0, 0]; a = w.p; w.step(560); e = w.when('2', 0, a); chk('13.1', 'pelny w trakcie cyklu: po 10 s podajnik magazynu stoi na stale', 0, len([x for x in dur(w, '2', 1) if x[0] > a + 105])); t = w.until(lambda: w.P(0x3601) == 100, 300); chk('13.1', 'po 60 s pelnosci zapas = pojemnosc', 600, w.p - a, 15); w.step(700); chk('13.1', 'pelny: brak kolejnych cykli', 0, M1(w))
if __name__ == '__main__': vd.main(T3, B3)
