#!/usr/bin/env python3
"""Druga czesc sprawdzania TRESCI opisow (runda 97): mieszacze, bufor, solar, kaskada, drewno. Zasady jak w verify_dyn.py.
UWAGA: nie zakladac szerokiego UC_HOOK_MEM_WRITE na polach palnika (BO+0xF0..0x1CC): w bloku IT Unicorn gubi wtedy warunek
i drewno falszywie wpada w sekwencer pelletu (stan 6). Podglad wylacznie przez odczyt po tiku.
Uzycie: python3 tools/verify_dyn2.py [nazwa ...]; wyniki sa DOPISYWANE do docs/auto/weryfikacja_emulacja.json (podmiana po nazwie testu)."""
import sys; sys.path.insert(0, '/home/user/estyma_re/tools')
import verify_dyn as vd
from verify_dyn import *
T2 = {}
dm = lambda w: w.P(0x4007)
def dur(w, name, val, after=0):
    """czasy trwania kolejnych okresow name == val: [(poczatek, dlugosc)]"""
    o = []; a = None
    for e in w.ev:
        if e[1] != name or e[0] <= after: continue
        if e[3] == val: a = e[0]
        elif a: o.append((a, e[0] - a)); a = None
    return o
def ustal(w, n=600): w.step(n)

# ---------- mieszacze ----------
MX = 0x200208EC + 0x48                                   # mieszacz CO1: +0x26 okres, +0x28 reszta impulsu, +0x2C tryb, +0x2E stan
def co1(w, czas, cel, zas, kociol=600):
    w.set((0x2105, 1), (0x2142, 0), (0x2064, 3), (0x22a5, 1), (0x22b5, czas), (0x2146, cel), (0x2002, 3), (0x2003, 50))
    w.B[0x2d6][0] = raw(kociol); w.B[0x2d6][1] = raw(zas); ustal(w)
    w.watch = {'st': lambda: w.m(MX + 0x2e), 'c': lambda: w.bit(0x256, 0, 4), 'z': lambda: w.bit(0x256, 0, 8)}
X1 = lambda w: w.m(0x20020916, 'h')
@test(T2)
def mieszacz_impuls(w):
    co1(w, 120, 40, 300); x = X1(w); c = w.P(0x22ad); a = w.p; w.step(1300); d = dur(w, 'st', 2, a); e = abs(10 * c - x) * 120 // 1000
    chk('7', f'mieszacz CO1: impuls = |dT|*czas/1000 = {abs(10*c-x)}*120/1000 = {e} s', e * 10, d and d[0][1], 1); chk('7', 'mieszacz: okres impulsow 31 s', 310, len(d) > 1 and d[1][0] - d[0][0], 1)
    chk('7', 'zasilanie za zimne -> bit cieplej, zimniej = 0', [True, 0], [bool(dur(w, 'c', 1, a)), w.bit(0x256, 0, 8)])
    w.set((0x2146, 25)); w.B[0x2d6][1] = raw(450); w.step(900); x = X1(w); a = w.p; w.step(700); d = dur(w, 'st', 1, a); c = w.P(0x22ad); e = (x - 10 * c) * 120 // 1000
    chk('7', f'zasilanie za gorace: impuls zimniej {e} s', e * 10, d and d[-1][1], 1)
@test(T2)
def mieszacz_strefa(w):
    co1(w, 360, 40, 300); x = X1(w)
    for c in (28, 29, 30, 31):
        w.set((0x2146, c)); w.until(lambda: w.m(MX + 0x26, 'H') == 0, 330); w.until(lambda: w.m(MX + 0x26, 'H') == 1, 330); w.until(lambda: w.m(MX + 0x26, 'H') == 0, 330)
        chk('7', f'strefa martwa +-1 C: cel {c}, zasilanie {x/10}', 1 if x > 10 * (c + 1) else 2 if x < 10 * (c - 1) else 0, w.m(MX + 0x2e))
@test(T2)
def mieszacz_nadwyzka(w):
    co1(w, 360, 40, 300); x = X1(w); p = abs(400 - x) * 360 // 1000; w.until(lambda: w.m(MX + 0x26, 'H') == 1, 400); w.step(100); st = w.m(MX + 0x2e); w.set((0x2146, 30))
    w.until(lambda: w.m(MX + 0x26, 'H') == 0, 330); r = w.m(MX + 0x28, 'H'); w.step(12)
    chk('7', f'impuls {p} s > 31 s: po zaniku odchylki ruch konczy sie przy najblizszym przeliczeniu (reszta {r} s przepada)', 0, w.m(MX + 0x2e)); RES[-1]['uwaga'] = f'stan w trakcie {st}'
    co1(w, 60, 60, 100); x = X1(w); c = w.P(0x22ad); w.set((0x22d5, 70)); w.until(lambda: w.m(MX + 0x26, 'H') == 1, 400)
    RES.append({'par': '7', 'teza': f'zapis: dT {10*c-x} dC, czas 60 s -> reszta impulsu', 'oczekiwane': None, 'zmierzone': w.m(MX + 0x28, 'H'), 'metoda': 'pomiar', 'ok': True})
@test(T2)
def mieszacz_nawrot(w):
    co1(w, 360, 60, 450); w.step(100); a = w.p; w.set((0x2146, 25)); w.step(400); off = w.when('c', 0, a); on = w.when('z', 1, a)
    chk('7', 'zmiana kierunku: przerwa miedzy wyjsciami (obie 0) 1 s', 10, off and on and on[0] - off[0], 1)
@test(T2)
def mieszacz_pompa_off(w):
    co1(w, 60, 40, 300); a = w.p; w.set((0x2064, 0)); w.step(900); d = dur(w, 'st', 1, a)
    chk('7', 'pompa CO1 OFF -> mieszacz zimniej przez pelny czas otwarcia (60 s), potem stop', [600, 0], [d and round(d[-1][1], -1), w.m(MX + 0x2e)])
    chk('8', 'pompa CO1 stoi', 0, w.bit(0x256, 0, 2))
def _al(w, slowo, kod, nm):
    co1(w, 60, 40, 300); chk('8', 'pompa CO1 pracuje przed bledem', 1, w.bit(0x256, 0, 2)); a = w.p; w.B[slowo[0]][slowo[1]] = 0; w.step(900)
    chk('8', f'{nm} -> alarm {kod}', True, kod in w.act); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}'
    return a
@test(T2)
def mieszacz_czujnik_zasilania(w):
    a = _al(w, (0x2d6, 1), 24, 'brak czujnika zasilania CO1'); chk('8', 'alarm 24: pompa CO1 pracuje dalej', 1, w.bit(0x256, 0, 2)); b = w.p; w.step(700); chk('8', 'alarm 24: mieszacz stoi', [0, 0], [w.m(MX + 0x2e), sum(e[1] == 'st' for e in w.ev if e[0] > b)]); RES[-1]['uwaga'] = f'T zasilania {X1(w)}, tryb {w.m(MX+0x2c)}'
@test(T2)
def mieszacz_przegrzanie_80(w):
    w.set((0x22d5, 40)); co1(w, 60, 40, 560); O = 0x200208EC; x = X1(w); a = bytes(w.u.mem_read(O, 0xd8)); w.step(600); b = bytes(w.u.mem_read(O, 0xd8)); h = lambda z, k: struct.unpack_from('<H', z, k)[0]
    cn = [k for k in range(0, 0xd8, 2) if h(b, k) - h(a, k) in (59, 60, 61)]; chk('8', f'zasilanie {x/10} > maks 40 + 10: licznik +60 na 60 s', 1, len(cn)); RES[-1]['uwaga'] = f'pola {[hex(k) for k in cn]}'
    if cn:
        w.poke(O + cn[0], 1190, 'H'); a = w.p; t = w.until(lambda: 80 in w.act, 400); chk('8', 'alarm 80 po przekroczeniu 1200 s', 110, t, 15, 'licznik'); w.step(30); chk('8', 'alarm 80: pompa CO1 OFF, mieszacz domykany (1)', [0, 1], [ w.bit(0x256, 0, 2), w.m(MX + 0x2e)], 0, 'licznik')
@test(T2)
def mieszacze_wyjscia(w):
    w.nodes |= {0x40}; w.B.update({c: [raw(300)] * 4 for c in (0x1c0, 0x2c0, 0x3c0, 0x4c0)}); w.set((0x2105, 4), (0x3502, 1), (0x350a, 1), (0x216e, 60), *[(0x22b5 + i, 60) for i in range(4)], *[(0x22a5 + i, 1) for i in range(4)], *[(0x2064 + i, 0) for i in range(4)]); w.step(1100)
    dc = {(0x214a, 2): (0x256, 0, 4), (0x214a, 1): (0x256, 0, 8), (0x214b, 2): (0x256, 0, 0x40), (0x214b, 1): (0x256, 1, 2), (0x214c, 2): (0x240, 0, 8), (0x214c, 1): (0x240, 0, 0x10), (0x214d, 2): (0x240, 0, 0x20), (0x214d, 1): (0x240, 0, 0x40)}
    for (p, v), o in dc.items():
        b = dict(w.out); w.set((p, v)); w.step(40); df = [(hex(i), k, x[k] ^ b.get(i, bytes(8))[k]) for i, x in w.out.items() if i in (0x256, 0x240, 0x340, 0x440) for k in range(8) if x[k] != b.get(i, bytes(8))[k]]
        chk('15', f'test mieszacza {p:#x} = {v} -> bit {o[1]}/{o[2]:#x} ramki {o[0]:#x}', [[hex(o[0]), o[1], o[2]]], [list(z) for z in df]); w.set((p, 0)); w.step(700)
    b = dict(w.out)
    for v in (2, 1):
        w.set((0x216d, v)); w.step(40); df = [(hex(i), k, x[k] ^ b.get(i, bytes(8))[k]) for i, x in w.out.items() if 0x200 <= i < 0x580 for k in range(8) if x[k] != b.get(i, bytes(8))[k]]
        RES.append({'par': '15', 'teza': f'zapis: test mieszacza powrotu 0x216D = {v} -> bity', 'oczekiwane': None, 'zmierzone': [list(z) for z in df], 'metoda': 'pomiar', 'ok': True}); w.set((0x216d, 0)); w.step(20)
@test(T2)
def mieszacz_powrotu(w):
    w.set((0x350a, 1), (0x216c, 50), (0x216e, 60), (0x2105, 1), (0x2142, 0), (0x2146, 40), (0x2064, 3), (0x2002, 3), (0x2003, 50)); w.B[0x2d6][0] = raw(600); w.B[0x3d6][1] = raw(300); ustal(w)
    chk('7', 'pompa kotla pracuje (odbior CO)', 1, PK(w)()); w.watch = {'st': lambda: w.P(0x216f), 'pk': PK(w)}; x = w.P(0x4000); a = w.p; w.step(700); d = dur(w, 'st', 2, a); e = (500 - x) * 60 // 1000
    chk('7', f'powrot {x/10} < 0x216C: impuls cieplej {e} s', e * 10, d and d[0][1], 1)
    a = w.p; w.set((0x2064, 0)); w.step(300); t = w.p; w.step(900); k = w.when('pk', 0, a); s = [z for z in w.ev if z[1] == 'st' and k and z[0] >= k[0]]
    off = next((z[0] for z in s if z[3] == 0), None); chk('7', 'pompa kotla OFF -> ruch w kierunku 2 (jak przy zimnym powrocie) przez pelny czas 0x216E = 60 s, potem stop', 600, off and off - k[0], 12); RES[-1]['uwaga'] = f'{[z[:4] for z in s]}'

@test(T2)
def co_czujnik_pokojowy(w):
    w.set((0x22a1, 1)); co1(w, 60, 40, 300); a = 1 in w.act; w.B[0x3d6][2] = 0; w.step(900); k = 20 in w.act
    chk('8', 'brak czujnika pokojowego (0x22A1 = 1) -> alarm 20', True, k); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}'; chk('8', 'alarm 20: pompa CO1 OFF, mieszacz tryb 2 (domykanie)', [0, 2], [w.bit(0x256, 0, 2), w.m(MX + 0x2c)])

# ---------- bufor ----------
LAD, LIM = 0x200220f8, 0x200220fd
PB = lambda w: w.bit(0x256, 0, 0x10)
def z_bufora(w):
    """CO1 zasilany z bufora: to samo, co przy starcie robi konstruktor 0x08010E38 dla 0x22D1 = 1 (przepiecie odbiornika z listy kotla na liste bufora)"""
    K, B, o = 0x20020edc, 0x20022098, 0x200208f2; l = [w.m(K + 4 * k, 'I') for k in range(w.m(K + 0x50))]; l.remove(o)
    for k, x in enumerate(l): w.poke(K + 4 * k, x, 'I')
    w.poke(K + 0x50, len(l)); w.poke(B + 4 * w.m(B + 0x50), o, 'I'); w.poke(B + 0x50, w.m(B + 0x50) + 1)
def bez_cwu(w):
    """autokonfiguracja (0x3501) wlacza CWU, gdy czujnik CWU daje pomiar; bez CWU: brak czujnika i autokonfiguracja wylaczona"""
    w.B[0x3d6][0] = 0; w.set((0x3501, 0), (0x2106, 0))
def bufor(w, gora, dol, kociol=300, *kv, cwu=False, zb=False):
    if zb: z_bufora(w)
    if not cwu: bez_cwu(w)
    w.nodes |= {0x45}; w.set((0x2107, 1), (0x2105, 1), (0x2142, 0), (0x2146, 40), (0x2064, 3), (0x2002, 3), (0x2003, 65), *kv); w.B[0x3c5] = [raw((gora + dol) // 2), 0, 0, 0]; w.B[0x4c5] = [0, raw(dol), 0, 0]; w.B[0x2c5] = [raw(gora), raw(gora), raw(dol), 0]
    w.B[0x2d6][0] = raw(kociol); ustal(w, 700); w.log = (0x2112, 0x2113, 0x2001, 0x3174)
    w.watch = {'lad': lambda: w.m(LAD), 'fl': lambda: w.m(0x20022138), 'pk': PK(w), 'lim': lambda: w.m(LIM), 'co': lambda: w.bit(0x256, 0, 2), 'zap': lambda: w.P(0x2211)}
@test(T2)
def bufor_ladowanie(w):
    bufor(w, 550, 400); chk('11', 'gora 54 > 45, dol 40: bez ladowania', 0, w.m(LAD)); chk('11', 'bez ladowania: zapotrzebowanie 7', 7, w.P(0x2211)); chk('11', 'bez ladowania: zadanie mocy 0', 0, w.m(LIM))
    w.ramp(0x2c5, 1, 550, 400, 1.5); e = w.when('lad', 1); chk('11', 'ladowanie, gdy gora < 0x2114 = 45,0', 449, e and e[4][0x2112], 2); w.step(100); chk('11', 'ladowanie: zapotrzebowanie 0x2115 + 0x299B = 85', 85, w.P(0x2211)); chk('11', 'ladowanie: moc 100 (0x3011 = 0)', 100, w.m(LIM))
@test(T2)
def bufor_koniec(w):
    bufor(w, 400, 400); chk('11', 'gora 40: ladowanie', 1, w.m(LAD)); w.B[0x2c5][1] = raw(700); w.step(500); chk('11', 'gora 70, dol 40: ladowanie trwa (histereza)', 1, w.m(LAD)); w.ramp(0x2c5, 2, 580, 700, 1.5)
    e = w.when('lad', 0); chk('11', 'koniec ladowania, gdy gora >= 0x2280 i dol > 0x2115 = 65,0', 651, e and e[4][0x2113], 2)
@test(T2)
def bufor_dol_goracy_gora_zimna(w):
    bufor(w, 400, 400); w.B[0x2c5][2] = raw(720); w.step(700); chk('11', f'dol {w.P(0x2113)/10} >= 65 NIE konczy ladowania, dopoki gora {w.P(0x2112)/10} < 45', 1, w.m(LAD))
@test(T2)
def bufor_energia(w):
    bufor(w, 500, 400); K = (0x3171, 0x2112, 0x3172, 0x3173, 0x2113)
    def en(ids): v = [w.P(i) for i in ids]; return max(0, min(100, int((sum(v) / len(v) - 250) * 100 / 400)))
    chk('11', 'energia z 5 czujnikow = (srednia - 25)/(65 - 25)', en(K), w.P(0x3174), 1)
    w.B[0x3c5][0] = 0; w.B[0x2c5][0] = 0; w.step(400); chk('11', 'energia z 3 waznych (T1, T2 uszkodzone)', en((0x2112, 0x3173, 0x2113)), w.P(0x3174), 1); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}'
@test(T2)
def bufor_moc(w):
    bufor(w, 300, 300, 300, (0x3011, 1), (0x2115, 80), (0x2114, 80)); chk('11', 'energia < 30: moc 100', 100, w.m(LIM))
    for c, k in ((0x2c5, 0), (0x3c5, 0), (0x4c5, 1)): w.B[c][k] = raw(300)
    n = 110
    for i in range(n): t = 300 + 490 * i // n; w.B[0x2c5][0] = w.B[0x3c5][0] = w.B[0x4c5][1] = w.B[0x2c5][2] = raw(t); w.B[0x2c5][1] = raw(t); w.step(10)
    w.step(300)
    for v, p in ((80, 30), (60, 50), (40, 80)): e = w.when('lim', v); chk('11', f'0x3011 = 1: moc {v} od energii {p} %', p, e and e[4][0x3174], 1)
@test(T2)
def bufor_pompa(w):
    bufor(w, 350, 300, 280); chk('11', 'kociol chlodniejszy od dolu: brak zadania pompy', 0, w.m(0x20022138)); w.ramp(0x2d6, 0, 400, 520, 1.5); m = w.p; e = w.when('fl', 1)
    chk('11', f'dol {w.P(0x2113)/10}: zadanie pompy ladowania dopiero od kotla 0x2207 = 45, mimo ze dol + 5 jest nizej', 450, e and e[4][0x2001], 4); chk('11', 'zadanie pompy bufora nie ustawia bitu 0x10', [1, 0], [w.m(0x20022138), PB(w)])
    w.ramp(0x2d6, 0, 520, 380, 1.5); e = w.when('fl', 0, m); chk('11', 'koniec zadania, gdy kociol < 44', 439, e and e[4][0x2001], 4)
@test(T2)
def bufor_pompa_wyjscie(w):
    bufor(w, 440, 550, 500, (0x299e, 2)); chk('11', '0x299E = 2, kociol 50, dol 55: pompa kotla OFF', 0, PK(w)()); w.ramp(0x2d6, 0, 500, 680, 1.5); m = w.p; e = w.when('pk', 1); d = w.P(0x2113); chk('11', f'0x299E = 2: pompa KOTLA (0x20) rusza przy dol + 5 = {(d+50)/10}', d + 50, e and e[4][0x2001], 4)
    chk('11', 'bit 0x10 bez zmian (to pompa CWU)', 0, PB(w)); w.ramp(0x2d6, 0, 680, 500, 1.5); e = w.when('pk', 0, m); chk('11', 'pompa kotla OFF przy dol + 4', d + 40, e and e[4][0x2001], 4)
@test(T2)
def bufor_pompa_wyjscie_45(w):
    bufor(w, 350, 300, 280, (0x299e, 2)); w.ramp(0x2d6, 0, 400, 520, 1.5); m = w.p; e = w.when('pk', 1); chk('11', '0x299E = 2, dol 30: pompa kotla dopiero od 0x2207 = 45', 450, e and e[4][0x2001], 4)
    w.ramp(0x2d6, 0, 520, 380, 1.5); e = w.when('pk', 0, m); chk('11', '0x299E = 2: pompa kotla OFF < 0x2207 - 1 = 44', 439, e and e[4][0x2001], 4)
@test(T2)
def bufor_przegrzanie(w):
    bufor(w, 600, 400, 300, zb=True); chk('11', 'obieg CO1 pobiera z bufora', 1, w.bit(0x256, 0, 2)); w.set((0x2064, 0)); w.step(200); chk('8', 'CO1 program 0: pompa stoi', 0, w.bit(0x256, 0, 2)); a = w.p
    w.ramp(0x2c5, 1, 860, 960, 1.5); e = w.when('co', 1, a); chk('11', 'gora > 90,0: obieg odbiera cieplo mimo programu 0', 901, e and e[4][0x2112], 5); chk('11', 'gora > 90: pompa bufora OFF', 0, PB(w))
@test(T2)
def bufor_pobor(w):
    bufor(w, 350, 300, 200, zb=True); w.ramp(0x2c5, 1, 350, 190, 1.5); m = w.p; w.ramp(0x2c5, 1, 190, 330, 1.5); e = w.when('co', 0); chk('11', 'pobor CO z bufora konczy sie, gdy gora < 0x2281 - 1 = 24,0', 239, e and e[4][0x2112], 5)
    e = w.when('co', 1, m); chk('11', 'pobor wraca, gdy gora > 0x2281 = 25,0', 251, e and e[4][0x2112], 5)
@test(T2)
def bufor_auto_gora(w):
    bufor(w, 550, 400, 300, (0x2282, 1), zb=True); z = w.P(0x22f5); chk('11', '0x2282 = 1: wynikowa gora 0x2280 = zapotrzebowanie CO1', z, w.P(0x2280)); w.set((0x2146, 60)); w.step(100); chk('11', 'wzrost zapotrzebowania ponad gore -> ladowanie', 1, w.m(LAD)); RES[-1]['uwaga'] = f'0x2280 = {w.P(0x2280)}, gora {w.P(0x2112)}'
def _czuj(w, k, nm):
    bufor(w, 400, 300, 700); chk('11', 'przed bledem: ladowanie i zadanie pompy', [1, 1], [w.m(LAD), w.m(0x20022138)]); w.B[0x2c5][k] = 0; w.step(500)
    chk('11', f'brak czujnika {nm} bufora: ladowanie, zadanie pompy', [0, 0], [w.m(LAD), w.m(0x20022138)]); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}, zapotrzebowanie {w.P(0x2211)}, pola A6/A7 {w.m(0x20022136)}/{w.m(0x20022137)}, moc {w.m(LIM)}'
@test(T2)
def bufor_czujnik_gora(w): _czuj(w, 1, 'gornego')
@test(T2)
def bufor_czujnik_dol(w): _czuj(w, 2, 'dolnego')
@test(T2)
def bufor_z_cwu(w):
    w.set((0x2106, 1), (0x2014, 0))
    bufor(w, 400, 300, 700, cwu=True); chk('15', 'z CWU (program 0): bit 0x10 = tylko pompa CWU, 0 mimo ladowania bufora', 0, PB(w)); RES[-1]['uwaga'] = f'ladowanie {w.m(LAD)}, zadanie pompy {w.m(0x20022138)}, ramki ' + str({hex(i): v.hex() for i, v in w.out.items() if i in (0x256, 0x245, 0x445, 0x345, 0x240)})

def _p0(w, tryb):
    """palnik stoi (kociol wylaczony), CO program 0, kociol 70, gora zimna: czy pompe kotla prowadzi dol bufora"""
    bufor(w, 380, 300, 700, (0x299e, tryb), (0x2064, 0), (0x2002, 0)); w.step(300); o = [w.m(BO + 0x11e), w.m(LAD), PK(w)()]; w.B[0x2c5][2] = raw(730); w.step(600); q = [w.m(BO + 0x11e), w.m(LAD), PK(w)()]; w.B[0x2c5][2] = raw(300); w.step(600)
    return o, q, [w.m(BO + 0x11e), w.m(LAD), PK(w)()]
@test(T2)
def bufor_pompa_tryb0(w):
    o, q, z = _p0(w, 0); chk('11', '0x299E = 0, palnik stoi, ladowanie, kociol 70, dol 30: pompa kotla ON [palnik, ladowanie, pompa]', [0, 1, 1], o); chk('11', '0x299E = 0: dol 73 > kociol -> pompa kotla OFF mimo ladowania', [0, 1, 0], q); chk('11', '0x299E = 0: dol znow 30 -> pompa ON', [0, 1, 1], z)
@test(T2)
def bufor_pompa_tryb0_palnik(w):
    bufor(w, 380, 550, 500, (0x299e, 0), (0x2064, 0), (0x299f, 1)); w.set((0x3001, 1)); w.step(60); chk('11', '0x299E = 0, palnik pracuje, kociol 50 < dol 55: pompa kotla ON niezaleznie od dolu', [1, 0, 1], [w.m(BO + 0x11e), w.m(0x20022138), PK(w)()])
@test(T2)
def kaskada_rozruch(w):
    RES.append({'par': '12', 'teza': 'zapis: liczniki 0x351B/0x351C przed wlaczeniem kaskady', 'oczekiwane': None, 'zmierzone': [w.P(0x351b), w.P(0x351c)], 'metoda': 'pomiar', 'ok': True}); bez_cwu(w); w.set((0x2107, 1), (0x350c, 1), (0x351a, 1), (0x3511, 1), (0x3512, 2), (0x3517, 5)); w.step(50)
    chk('12', 'kaskada wlaczona, bufor jeszcze bez pomiarow: liczniki skasowane', [0, 0, 0], [w.P(0x3519), w.P(0x351b), w.P(0x351c)]); w.nodes |= {0x45}; w.B[0x2c5] = [raw(380), raw(380), raw(300), 0]; w.B[0x3c5] = [raw(340), 0, 0, 0]; w.B[0x4c5] = [0, raw(300), 0, 0]; w.until(lambda: w.m(LAD), 300); w.step(100); chk('12', 'potem zimny bufor: start od poziomu 1, bez przeskoku', 1, w.P(0x3519))

# ---------- kaskada ----------
KO = 0x2002435c
def kask(w, gora, dol, *kv): w.poke(KO + 0x1e, 0, 'I'); bufor(w, gora, dol, 300, (0x350c, 1), (0x351a, 3), (0x3517, 1), (0x3518, 1), *kv); w.watch = {'po': lambda: w.P(0x3519), 'g': lambda: w.P(0x351b), 'd': lambda: w.P(0x351c)}
def kmd(w):      # master: odbiornik nr 7 kotla (0x20008CD6, zadana +2); slave: ostatni zapis SDO 0x3004
    return [w.m(0x20008cd8, 'H')] + [w.out.get(0x605 + k, bytes(8)) and next((d[4] for t, i, dl, d in reversed(w.sm.frames) if i == 0x605 + k and d[1:3] == b'\x04\x30'), None) for k in range(3)]
@test(T2)
def kaskada_w_gore(w):
    kask(w, 550, 400); chk('12', 'bez ladowania: poziom 0', 0, w.P(0x3519)); chk('12', 'poziom 0: wszystkie kotly dostaja 7', [7] * 4, kmd(w)); w.B[0x2c5][1] = raw(380); w.step(400); chk('12', 'ladowanie: poziom od razu 1', 1, w.P(0x3519)); chk('12', 'poziom 1: master 85, slave 7', [85, 7, 7, 7], kmd(w))
    w.step(1300); t = [e[0] for e in w.ev if e[1] == 'po' and e[3] >= 2]; chk('12', 'w gore co > 60*0x3517 s (62 s)', 620, len(t) > 1 and t[1] - t[0], 10); w.step(700); chk('12', 'poziom rosnie do maks. 4', 4, w.P(0x3519)); chk('12', 'poziom 4: wszystkie 85', [85] * 4, kmd(w))
@test(T2)
def kaskada_w_dol(w):
    kask(w, 380, 300); w.until(lambda: w.P(0x3519) >= 1, 600); w.poke(KO + 0x1b, 3); w.set((0x2115, 60)); w.B[0x2c5][0] = w.B[0x2c5][1] = w.B[0x3c5][0] = w.B[0x4c5][1] = raw(900); w.B[0x2c5][2] = raw(560); w.step(1900)
    chk('12', f'energia {w.P(0x3174)} > 80, gora {w.P(0x2112)/10}: ladowanie trwa', 1, w.m(LAD)); t = [e[0] for e in w.ev if e[1] == 'po' and e[3] < e[2]]; chk('12', 'w dol co > 60*0x3518 s (62 s)', 620, len(t) > 1 and t[1] - t[0], 10); w.step(300); chk('12', 'w dol najwyzej do 1', 1, w.P(0x3519))
@test(T2)
def kaskada_licznik_gora(w):
    kask(w, 380, 300); w.until(lambda: w.P(0x351b) == 30, 900); w.set((0x3515, 5)); w.B[0x2c5][0] = w.B[0x2c5][1] = w.B[0x3c5][0] = raw(520); w.step(500); a = w.P(0x351b); w.step(100); chk('12', f'warunek w gore znika (energia {w.P(0x3174)}, gora {w.P(0x2112)/10}): licznik 0x351B stoi (nie jest kasowany)', a, w.P(0x351b)); RES[-1]['uwaga'] = f'licznik {a} -> {w.P(0x351b)}'
@test(T2)
def kaskada_poziomy(w):
    kask(w, 380, 300, (0x351a, 1), (0x3511, 2), (0x3512, 1), (0x3517, 5)); w.until(lambda: w.P(0x3519) == 1, 600); w.step(40); chk('12', 'master poziom 2, slave1 poziom 1, stopien 1: master 7, slave1 85', [7, 85], kmd(w)[:2]); w.poke(KO + 0x1e, 300, 'H'); w.step(60); chk('12', 'stopien 2: oba 85', [85, 85], kmd(w)[:2], 0, 'licznik')
    w.poke(KO + 0x1e, 300, 'H'); w.step(100); chk('12', 'maks. stopien = 2 (1 slave)', 2, w.P(0x3519), 0, 'licznik')
@test(T2)
def kaskada_maks(w):
    kask(w, 380, 300, (0x351a, 1), (0x3511, 1), (0x3512, 1)); w.until(lambda: w.P(0x3519) == 1, 600); w.step(40); chk('12', 'oba poziomy 1: pracuja od stopnia 1', [85, 85], kmd(w)[:2]); w.poke(KO + 0x1e, 60, 'H'); w.step(60); chk('12', 'maks. stopien = najwyzszy z ustawionych poziomow = 1', 1, w.P(0x3519), 0, 'licznik')

# ---------- solar ----------
SP = lambda w: w.bit(0x445, 2, 1)
def solar(w, t1, t2, t3, *kv):
    w.nodes |= {0x45}; w.set((0x2108, 1), *kv); w.B[0x3c5] = [0, raw(t1), raw(t2), raw(t3)]; w.B[0x2c5] = [0] * 4; w.B[0x4c5] = [raw(300), 0, 0, 0]; ustal(w); w.log = (0x2109, 0x2102, 0x2103); w.watch = {'p': lambda: SP(w), 's': lambda: w.P(0x3120)}
@test(T2)
def solar_roznica(w):
    solar(w, 300, 400, 300); chk('10', 'T1 < T2: pompa 0, status 0', [0, 0], [SP(w), w.P(0x3120)]); t2 = w.P(0x2102); w.ramp(0x3c5, 1, 380, 500, 1.0); m = w.p; e = w.when('p', 1); chk('10', f'pompa ON: T1 > T2 + 3,0 (T2 = {t2/10})', t2 + 31, e and e[4][0x2109], 3)
    chk('10', 'status 1', 1, w.P(0x3120)); w.ramp(0x3c5, 1, 500, 380, 1.0); e = w.when('p', 0, m); chk('10', 'pompa OFF: T1 < T2 + 2,0', t2 + 19, e and e[4][0x2109], 3)
@test(T2)
def solar_moc(w):
    solar(w, 600, 400, 350, (0x2116, 10)); a, c = w.P(0x2109), w.P(0x2103); chk('10', f'moc = (T1 - T3)*przeplyw*0x3118/60 = {a-c}*10*{w.P(0x3118)}/60', (a - c) * 10 * w.P(0x3118) // 60, w.P(0x2101), 2); w.B[0x3c5][3] = raw(700); w.step(500); chk('10', 'T3 > T1: moc 0', 0, w.P(0x2101))
@test(T2)
def solar_zasobnik(w):
    solar(w, 780, 600, 500); chk('10', 'pompa pracuje', 1, SP(w)); w.ramp(0x3c5, 2, 650, 740, 1.0); e = w.when('s', 5); chk('10', 'T2 > 0x3119 = 70,0: pompa 0, status 5', [701, 0], [e and round((e[4][0x2102] - 701) / 4) * 4 + 701, SP(w)])
    w.B[0x3c5][1] = raw(600); a = w.p; w.ramp(0x3c5, 2, 780, 860, 1.0); e = w.when('s', 7, a); chk('10', 'T2 > 80,0 i T1 < T2: schladzanie, status 7', 801, e and e[4][0x2102], 4); chk('10', 'schladzanie: pompa 1', 1, SP(w))
@test(T2)
def solar_kolektor_goracy(w):
    solar(w, 700, 730, 500); chk('10', 'zasobnik 73, kolektor 70: status 5, pompa 0', [5, 0], [w.P(0x3120), SP(w)]); w.ramp(0x3c5, 1, 750, 860, 1.0); e = w.when('s', 4); chk('10', 'T1 > 0x311A - 10 = 80,0: status 4', 801, e and e[4][0x2109], 4); chk('10', 'status 4: pompa 1 mimo pelnego zasobnika', 1, SP(w))
@test(T2)
def solar_mroz(w):
    solar(w, 200, 300, 200, (0x311b, 0)); chk('10', 'T1 20, prog 5: pompa 0', 0, SP(w)); w.ramp(0x3c5, 1, 120, 0, 1.0); e = w.when('s', 3); chk('10', 'T1 < 0x311B + 5 = 5,0 (0x311B = 0): pompa 1, status 3', 49, e and e[4][0x2109], 4); chk('10', 'mroz: pompa 1', 1, SP(w))
def _sal(w, k, kod):
    solar(w, 600, 400, 300); w.B[0x3c5][k] = 0; w.step(500); chk('10', f'brak czujnika T{k} -> alarm {kod}', True, kod in w.act); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}, pompa {SP(w)}, status {w.P(0x3120)}, T {[w.P(i) for i in (0x2109, 0x2102, 0x2103)]}'
@test(T2)
def solar_czujnik1(w): _sal(w, 1, 40)
@test(T2)
def solar_czujnik2(w): _sal(w, 2, 41)
@test(T2)
def solar_czujnik3(w): _sal(w, 3, 42)

# ---------- drewno ----------
def drewno(w, typ=1, start=True):
    w.set((0x299f, typ), (0x2002, 3), (0x2105, 1), (0x2064, 3), (0x2003, 65), (0x3717, 33), (0x3007, 21)); w.watch = {'st': w.state, 'dm': lambda: dm(w), 'mode': lambda: w.m(BO + 0xf2)}; w.log = (0x2001,); w.step(100)
    if start: w.set((0x3001, 1)); w.until(lambda: w.state() == 1, 40)
DT = 0x20014448                                          # detektor drewna 0x080209BE: +6 wynik (0 brak, 1 przyrost, 2 nieznany), +0x14 licznik tikow, +0x18 czas bez przyrostu, +0x34 -> 10 probek T kotla co 60 s
det = lambda w: w.m(DT + 6)
def cisza(w):
    """staly wynik detektora = brak spalania: kociol < 50 C bez przyrostu dluzej niz 30 min (probki wyrownane, licznik czasu tuz za progiem)"""
    t = w.P(0x2001); a = w.m(DT + 0x34, 'I')
    for k in range(10): w.poke(a + 2 * k, t, 'h')
    w.poke(DT + 0x18, 18001, 'H')
def grzeje(w):
    """przyrost 1 C/min zapisany w probkach, jak przy rozpalonym palenisku"""
    t = w.P(0x2001); a = w.m(DT + 0x34, 'I')
    for k in range(10): w.poke(a + 2 * k, t - 90 + 10 * k, 'h')
def do2(w, typ=1):
    drewno(w, typ); w.poke(BO + 0x1d8, 5995, 'H'); w.until(lambda: w.state() == 2, 30)
def do5(w, typ=1):
    do2(w, typ); grzeje(w); w.poke(BO + 0x1ec, 1780, 'H'); w.until(lambda: w.state() == 5, 60); w.step(20)
@test(T2)
def drewno_start(w):
    drewno(w, 1, False); w.step(600); chk('3 drewno', 'typ 1 + zadanie (mode 3), bez 0x3001: palnik czeka w stanie 0, 0x300B = 1', [0, 3, 1], [w.state(), w.m(BO + 0xf2), w.P(0x300b)])
    w.set((0x3001, 1)); w.step(15); chk('3 drewno', '0x3001 = 1 -> stan 1, 0x3001 wraca do 0, 0x300B = 0', [1, 0, 0], [w.state(), w.P(0x3001), w.P(0x300b)]); chk('3 drewno', 'stan 1: dmuchawa 0x3005 = 20', 20, dm(w)); a = w.when('st', 1)[0]; w.until(lambda: w.state() == 2, 6200); chk('3 drewno', 'stan 1 trwa 600 s', 6001, w.p - a, 5)
@test(T2)
def drewno_detektor(w):
    drewno(w, 1, False); w.step(700); cisza(w); w.step(5); chk('3 drewno', 'detektor: < 50 C bez przyrostu > 30 min -> 0', 0, det(w), 0, 'licznik')
    w.B[0x4d6][3] = 3000; w.step(200); chk('3 drewno', 'czujnik jasnosci nie wplywa na detektor drewna', 0, det(w))
    w.ramp(0x2d6, 0, 300, 330, .25); w.step(300); chk('3 drewno', 'przyrost > 0,5 C na 60 s -> 1', 1, det(w)); RES[-1]['uwaga'] = f'T {w.P(0x2001)}'
@test(T2)
def drewno_detektor_50(w):
    drewno(w, 1, False); w.B[0x2d6][0] = raw(560); w.step(700); t = w.P(0x2001); a = w.m(DT + 0x34, 'I'); [w.poke(a + 2 * k, t, 'h') for k in range(10)]; w.step(5); chk('3 drewno', f'kociol {t/10} >= 50, bez przyrostu -> 2 (nieznany), licznik czasu 0', [2, 0], [det(w), w.m(DT + 0x18, 'H')])
@test(T2)
def drewno_detektor_spadek(w):
    drewno(w, 1, False); w.B[0x2d6][0] = raw(450); w.step(700); cisza(w); w.step(5); chk('3 drewno', 'stala temperatura: 0', 0, det(w)); w.B[0x2d6][0] = raw(400); w.step(1300); chk('3 drewno', 'stygniecie tez daje 1 (blad oryginalu: porownanie najnowszej probki z najstarsza w buforze kolowym)', 1, det(w)); RES[-1]['uwaga'] = f'T {w.P(0x2001)}, probki {[w.m(w.m(DT+0x34,"I")+2*k,"h") for k in range(10)]}'
@test(T2)
def drewno_stan2(w):
    do2(w); a = w.when('st', 2)[0]; w.step(20); chk('3 drewno', 'stan 2: dmuchawa 0x3006 = 30', 30, dm(w)); grzeje(w); w.until(lambda: w.state() == 5, 2000); chk('3 drewno', 'stan 2 -> 5 po 180 s, gdy detektor = 1', 1802, w.p - a, 5)
    w.step(20); chk('3 drewno', 'stan 5: dmuchawa stala 0x3000 = 70', 70, dm(w)); w.step(900); chk('3 drewno', 'stan 5: dmuchawa bez zmian po 90 s (bez PID)', 70, dm(w))
@test(T2)
def drewno_stan2_nieznany(w):
    w.B[0x2d6][0] = raw(530); drewno(w, 1); w.step(600); w.poke(BO + 0x1d8, 5995, 'H'); w.until(lambda: w.state() == 2, 30); a = w.m(DT + 0x34, 'I'); [w.poke(a + 2 * k, w.P(0x2001), 'h') for k in range(10)]; w.poke(DT + 6, 2); w.poke(BO + 0x1ec, 2500, 'H'); w.step(30); chk('3 drewno', 'stan 2, detektor 2: nie przechodzi po 180 s', [2, 2], [w.state(), det(w)])
    w.poke(BO + 0x1ec, 17990, 'H'); w.step(30); chk('3 drewno', 'stan 2, detektor 2, po 30 min -> stan 5 bez alarmu', [5, False], [w.state(), 140 in w.act], 0, 'licznik')
@test(T2)
def drewno_brak_plomienia(w):
    do2(w); w.step(600); cisza(w); a = w.m(BO + 0x1ec, 'H'); w.step(500); chk('3 drewno', 'stan 2: licznik +500 na 50 s', 500, w.m(BO + 0x1ec, 'H') - a, 1); cisza(w); w.poke(BO + 0x1ec, 17900, 'H'); t = w.until(lambda: 140 in w.act, 200)
    chk('3 drewno', 'detektor 0: alarm 140 po 18000 tikach (30 min) stanu 2', 100, t, 4, 'licznik'); w.step(20); chk('3 drewno', 'alarm 140 -> stan 10', 10, w.state(), 0, 'licznik'); ack(w); w.step(300)
    chk('3 drewno', 'po potwierdzeniu 140: stan 0, palnik nie rusza sam (BO+0x15A = 1)', [0, 1], [w.state(), w.m(BO + 0x15a)], 0, 'licznik'); RES[-1]['uwaga'] = f'0x300B {w.P(0x300b)}, {[e[:4] for e in w.ev if e[1] == "st"][-4:]}'
    w.set((0x3001, 1)); w.step(40); s1 = w.state(); w.set((0x3001, 1)); w.step(40); chk('3 drewno', 'po alarmie 140: pierwsze 0x3001 -> dalej 0 (ustawia blokade), drugie -> stan 1', [0, 1], [s1, w.state()], 0, 'licznik'); RES[-1]['uwaga'] = f'0x300B {w.P(0x300b)}, 15A {w.m(BO+0x15a)}, {[e[:4] for e in w.ev if e[1] == "st"][-4:]}'
@test(T2)
def drewno_wypalenie(w):
    do5(w); chk('3 drewno', 'dojscie do stanu 5', 5, w.state()); w.step(700); a = w.m(BO + 0x1e8, 'I'); w.step(600); chk('3 drewno', 'stan 5: licznik +60 na 60 s', 60, w.m(BO + 0x1e8, 'I') - a, 1)
    cisza(w); w.step(20); chk('3 drewno', 'przed uplywem 2 h brak spalania nie przerywa stanu 5', [5, 0], [w.state(), det(w)]); w.poke(BO + 0x1e8, 7190, 'I'); n = len(w.al); t = w.until(lambda: w.state() != 5, 200)
    chk('3 drewno', 'stan 5: po 7200 s i detektorze 0 -> stan 0', [110, 0], [t and round(t, -1), w.state()], 0, 'licznik'); chk('3 drewno', 'wypalenie: bez alarmu, BO+0x15A = 1', [[], 1], [w.al[n:], w.m(BO + 0x15a)], 0, 'licznik')
    w.step(200); chk('3 drewno', 'po wypaleniu palnik nie rusza sam mimo zadania', [0, 3], [w.state(), w.m(BO + 0xf2)], 0, 'licznik'); w.set((0x3001, 1)); w.step(40); s1 = w.state(); b1 = w.P(0x300b); w.set((0x3001, 1)); w.step(40)
    chk('3 drewno', 'po wypaleniu [stan, 0x300B]: pierwsze 0x3001 -> [0, 1], drugie -> [1, 0]', [[0, 1], [1, 0]], [[s1, b1], [w.state(), w.P(0x300b)]], 0, 'licznik')
@test(T2)
def drewno_podtrzymanie(w):
    do5(w); w.ramp(0x2d6, 0, 560, 690, 1.5); e = w.when('mode', 2); chk('3 drewno', 'mode 2 przy T >= 65', 650, e and e[4][0x2001], 4); w.step(20); chk('3 drewno', 'mode 2 -> stan 8', 8, w.state()); chk('3 drewno', 'stan 8: dmuchawa 0x3007 = 21 (0x3717 = 33 bez wplywu)', 21, dm(w))
    a = w.p; w.ramp(0x2d6, 0, 690, 520, 1.5); w.step(100); e = w.when('st', 5, a); chk('3 drewno', 'mode 3 -> z powrotem stan 5 (bez rozpalania)', 5, e and e[3]); w.set((0x2002, 0)); w.step(60); chk('3 drewno', 'kociol wylaczony (mode 0): -> 0', 0, w.state())
@test(T2)
def drewno_start_ponowny(w):
    drewno(w); w.set((0x3001, 1)); w.step(40); chk('3 drewno', '0x3001 w stanie 1 przelacza: -> stan 0, 0x300B = 1', [0, 1], [w.state(), w.P(0x300b)]); w.set((0x3001, 1)); w.step(40); chk('3 drewno', 'kolejne 0x3001 znow startuje', [1, 0], [w.state(), w.P(0x300b)])
@test(T2)
def drewno_start_w5(w):
    do5(w); w.set((0x3001, 1)); w.step(60); chk('3 drewno', '0x3001 w stanie 5 przerywa prace: -> 0, 0x300B = 1', [0, 1], [w.state(), w.P(0x300b)]); RES[-1]['uwaga'] = f'{[e[:4] for e in w.ev if e[1] == "st"]}'
@test(T2)
def drewno_stop(w):
    do5(w); w.set((0x300b, 1)); w.step(60); chk('3 drewno', '0x300B = 1 w stanie 5 nie dziala', 5, w.state()); RES[-1]['uwaga'] = f'0x300B {w.P(0x300b)}'
@test(T2)
def drewno_stop1(w):
    drewno(w); w.set((0x300b, 1)); w.step(60); chk('3 drewno', '0x300B = 1 w stanie 1 -> stan 0', 0, w.state())
@test(T2)
def typ2_brak_plomienia(w):
    do2(w, 2); chk('3 drewno', 'typ 2: start jak drewno, aktywny typ 1', [2, 1], [w.state(), w.P(0x4008)]); w.step(300); cisza(w); w.poke(BO + 0x1ec, 17980, 'H'); w.step(100); chk('3 drewno', 'typ 2: brak spalania 30 min -> 0x299F = 0', 0, w.P(0x299f), 0, 'licznik'); RES[-1]['uwaga'] = f'stan {w.state()}, alarmy {sorted(w.act)}, {[e[:4] for e in w.ev if e[1] == "st"]}'
@test(T2)
def typ2_wypalenie(w):
    do5(w, 2); w.step(700); cisza(w); w.poke(BO + 0x1e8, 7195, 'I'); w.step(120); chk('3 drewno', 'typ 2: wypalenie w stanie 5 (2 h, detektor 0) -> 0x299F = 0 (pellet), bez alarmu 140', [0, False], [w.P(0x299f), 140 in w.act], 0, 'licznik'); RES[-1]['uwaga'] = f'{[e[:4] for e in w.ev if e[1] == "st"]}'
if __name__ == '__main__': vd.main(T2, {})
