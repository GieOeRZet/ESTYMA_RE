#!/usr/bin/env python3
"""Czwarta czesc sprawdzania TRESCI opisow (runda 99): warianty modulow ustawione przy starcie, wezel 0x57, Wi-Fi, prawdziwa bramka nadawania,
korekta pokojowa, oszczednosc energii 0x22F9, alarmy 1 / 36 / 201 / 250, cisza rusztu, przeplywomierz 0x362B.
Zasady jak w verify_dyn.py. Testy z wlasna konfiguracja startowa buduja swiat przez variant_map.start(). Uzycie: python3 tools/verify_dyn4.py [nazwa ...]"""
import sys; sys.path.insert(0, '/home/user/estyma_re/tools')
import variant_map as V, verify_dyn as vd
from verify_dyn3 import *
from verify_dyn2 import do2, do5, dm, drewno, cisza
from unicorn import UC_HOOK_CODE
T4 = {}; B4 = {}
def swiat(cfg):
    w = V.start(cfg); w.sm.run_estyma(4000); w.nf = len(w.sm.frames); return w
def rozpal(w, z=65, *kv):
    w.set((0x2002, 3), (0x2105, 1), (0x2064, 3), (0x2003, z), *kv); w.step(50); w.poke(BO + 0x1cb, 0); w.poke(BO + 0x11c, 0)

# ---------- wezly ----------
@test(T4)
def wezel_57(w):
    w.set((0x350d, 1), (0x3606, 1)); w.nodes |= {0x57}; w.B[0x1d7] = [2000, 2000, 100, 2000]; w.B[0x2d7] = [1234, 0, 0, 0]; w.step(80); a = [w.P(0x3607), w.P(0x299c)]; p1 = w.P(0x3333)
    w.B[0x1d7] = [2000, 2000, 4000, 2600]; w.step(80); chk('CAN', '0x1D7 w2 = czujnik rezerwy 0x3607: raw 100 -> 1, 4000 -> 0', [1, 0], [a[0], w.P(0x3607)]); chk('CAN', '0x2D7 w0 = obroty dmuchawy 0x299C', 1234, a[1]); chk('CAN', '0x1D7 w3 = cisnienie 0x3333 (inna wartosc raw -> inny odczyt)', True, p1 != w.P(0x3333))
@test(T4)
def paliwo_in17(w):
    w.nodes |= {0x57}; U = lambda v: (w.B.update({0x1d7: [2000, 2000, v, 2000]}), w.step(200))
    for c, e in ((1, 200), (0, 150), (2, 150)):
        w.set((0x3606, c), (0x3600, 200)); U(4000); w.set((0x3601, 150)); U(100); chk('13', f'0x3606 = {c}, czujnik rezerwy 0 -> 1: zapas 150 kg -> {e}', e, w.P(0x3601), 1)
    w.set((0x3606, 1)); U(4000); U(100); w.set((0x3601, 150)); U(4000); chk('13', '0x3606 = 1, czujnik 1 -> 0: zapas obciety do 0x3603 = 40', 40, w.P(0x3601), 1)
@test(T4)
def wifi_5b(w):
    w.sm.inject(0x1db, bytes([0xd5, 0b11100100, 0, 0, 0, 0, 0, 0])); w.sm.inject(0x2db, bytes([0xa7, 1, 2, 3, 4, 5, 6, 7])); w.step(5)
    q = (0x373c, 0x373d, 0x3746, 0x3744, 0x3745, 0x3742, 0x3743, 0x373f, 0x3740); f = lambda: [w.P(i) for i in q]
    chk('CAN', '0x1DB/0x2DB -> 0x373C (7 b), 0x373D/3746/3744/3745 (po 2 b), 0x3742/3743 (po 4 b), 0x373F (32 b), 0x3740 (24 b)', [0x55, 0, 1, 2, 3, 7, 10, 0x04030201, 0x070605], f()); w.step(330)
    chk('CAN', '30 s ciszy modulu Wi-Fi: pola zerowane poza 0x3742/0x3743', [0, 0, 0, 0, 0, 7, 10, 0, 0], f())
@test(T4)
def bramka_kod(w):
    """prawdziwe wykonanie CanSend 0x0807E59C: hak emulatora omijany trampolina, przechwyt dopiero na wrzucie do kolejki"""
    u = w.u; Q = []; S0 = 0x0807e59c; t = 0x2002f000
    def q(uc, a, sz, ud): Q.append((w.p, struct.unpack('<I', bytes(uc.mem_read(uc.reg_read(UC_ARM_REG_R1), 4)))[0])); uc.reg_write(UC_ARM_REG_PC, 0x0807e608 | 1)
    u.hook_add(UC_HOOK_CODE, q, begin=0x0807e604, end=0x0807e604); vt = struct.unpack('<I', bytes(u.mem_read(0x20008d60, 4)))[0]
    u.mem_write(t, bytes.fromhex('00b500bfdff800f0') + struct.pack('<I', (S0 + 2) | 1)); u.mem_write(t + 0x40, struct.pack('<I', t | 1) + bytes(u.mem_read(vt + 4, 12))); u.mem_write(0x20008d60, struct.pack('<I', t + 0x40))
    w.step(100); n = len(Q); p = w.p; w.sm.inject(0x240, bytes(4), 4); w.step(130); po = [x for x in Q if x[0] > p]
    chk('CAN', 'obca ramka 0x240 (drugi panel) -> przez 9 s zadnej ramki w kolejce nadawczej', [True, 0], [n > 0, sum(x[0] - p < 90 for x in po)]); chk('CAN', 'nadawanie wraca po 10 s', 100, po[0][0] - p if po else None, 3)
def _mod4(m, r, p, co, e):
    w = swiat({0x3500: m, 0x3502: r, 0x350b: p, 0x2105: co}); w.step(700); chk('14', f'od startu 0x3500={m} 0x3502={r} 0x350B={p} CO1-{co}, bez modulow -> alarmy komunikacji', e, sorted(w.act & set(range(100, 125)))); RES[-1]['uwaga'] = f'alarmy {sorted(w.act)}'
@test(T4)
def moduly_mini(w): _mod4(0, 1, 2, 4, [119, 120])
@test(T4)
def moduly_mini_profil1(w): _mod4(0, 1, 1, 4, [118, 119, 120])
@test(T4)
def moduly_io6(w): _mod4(1, 0, 2, 1, [106])
@test(T4)
def moduly_fabryczne(w): _mod4(0, 0, 2, 4, [100])

# ---------- obiegi CO ----------
@test(T4)
def korekta_pokojowa(w):
    w = swiat({0x3505: 2, 0x22a1: 5, 0x2105: 1}); vd._co(w, 3, ((0x2142, 1), (0x3505, 1), (0x2315, 0), (0x3720, 0), (0x22a1, 5), (0x22a5, 1))); w.nodes |= {0x49}; w.B[0x2d6][3] = raw(0); r = {}
    for t in (200, 210, 250): w.B[0x1c9] = PDO(0, t & 255, t >> 8, 0xb8, 0x0b); w.step(500); r[t] = w.P(0x22ad)
    chk('8', 'czujnik radiowy 0x49 wybrany od startu: temperatura w 0x2016', 250, w.P(0x2016)); chk('8', 'krzywa 45 (0 C na zewn.), zadana pokojowa 21,0: pokoj 20 -> +6 (0x22D9 na 1 C); 21 -> -5 (0x22E5); 25 -> -5 - 4*6', [51, 40, 16], [r[200], r[210], r[250]]); RES[-1]['uwaga'] = f'zadana pokojowa {w.P(0x2166)}'
@test(T4)
def oszczednosc_22f9(w):
    w.set((0x350a, 1), (0x216c, 50), (0x2142, 0), (0x2146, 45), (0x22f9, 1), (0x3003, 100)); w.nodes |= {0x57}; w.B[0x2d6][0] = raw(600); w.B[0x3d6][1] = raw(300); rozpal(w, 75); w.until(lambda: w.state() == 1, 300); w.B[0x4d6][3] = 4500; w.step(300)
    w.B[0x4d6][3] = 3000; w.until(lambda: w.m(BO + 0x11e), 1300); w.step(620); r = [w.P(0x22ad)]
    for _ in range(2): w.step(600); r.append(w.P(0x22ad))
    chk('8', '0x22F9 = 1, palnik pracuje, powrot 30 < 0x216C - 10 C: zadana CO -1 C co 60 s', [-1, -1], [r[1] - r[0], r[2] - r[1]]); w.B[0x3d6][1] = raw(550); w.step(620); r = [w.P(0x22ad)]; w.step(600); r.append(w.P(0x22ad)); chk('8', 'powrot 55: obnizenie cofane +1 C co 60 s', 1, r[1] - r[0])

@test(T4)
def magazyn_150_potwierdzenie(w):
    mag(w, 40, (0x352b, 5)); t = w.until(lambda: 150 in w.act, 3000); chk('13.1', '0x352B = 5 cykli bez sygnalu pelnego -> alarm 150, silniki stop', [2600, 0, 0], [round(t or 0, -1), M1(w), M2(w)]); w.step(700); k = 150 in w.act; s = M1(w); ack(w); w.step(40)
    chk('13.1', 'alarm 150 trzyma i blokuje az do potwierdzenia, potem silnik rusza od razu', [True, 0, False, 1], [k, s, 150 in w.act, M1(w)])

# ---------- alarmy ----------
@test(T4)
def alarm_1_w_pracy(w):
    w.B[0x2d6][0] = raw(400); rozpal(w); w.B[0x2d6][0] = raw(400); w.until(lambda: w.state() == 7, 100); w.step(100); m = w.m(BO + 0xf2); w.B[0x2d6][0] = 4095; t = w.until(lambda: 1 in w.act, 900)
    chk('14', 'przerwa czujnika kotla w trakcie cyklu: alarm 1 zgloszony', True, bool(t)); RES[-1]['uwaga'] = f'po {t} tikach'; w.step(50); chk('14', 'alarm 1: mode 3 -> 0, palnik stan 0, pompy CO1 + CWU + kotla ON (0x256 B0 = 0x32)', [3, 0, 0, 0x32], [m, w.m(BO + 0xf2), w.state(), w.out[0x256][0]])
    w.B[0x2d6][0] = raw(400); w.step(600); chk('14', 'czujnik wrocil: alarm 1 znika sam, bez potwierdzenia, palnik rusza od nowa (mode 3, stan 7)', [False, 3, 7], [1 in w.act, w.m(BO + 0xf2), w.state()])
@test(T4)
def alarm_250(w):
    w = swiat({0x3505: 2, 0x2105: 1}); w.nodes |= {0x48}; w.B[0x1c8] = PDO(0, 215, 0, *struct.pack('<H', 2499)); w.step(300); f = lambda: bytes(w.u.mem_read(0x20000000, 0x30000)); a = f(); w.step(300); b = f()
    c = [0x20000000 + k for k in range(0, 0x30000, 2) if 10600 < struct.unpack_from('<H', b, k)[0] < struct.unpack_from('<H', a, k)[0] <= 10800]; chk('14', 'bateria 2499 mV: licznik 10800 maleje o 1 co 10 tikow', 1, len(c)); w.poke(c[0], 2, 'H'); w.step(40); chk('14', 'licznik do zera -> alarm 250', True, 250 in w.act, 0, 'licznik')
    w.B[0x1c8] = PDO(0, 215, 0, *struct.pack('<H', 2500)); w.step(40); chk('14', 'bateria 2500 mV -> alarm 250 kasuje sie sam', False, 250 in w.act)
def _201(w, hall, typ):
    w.nodes |= {0x57}; w.B[0x1d7] = [2000] * 4; w.B[0x2d7] = [2000, 0, 0, 0]; w.set((0x299d, hall)); do5(w, typ); w.B[0x2d7] = [0] * 4; w.step(710)
@test(T4)
def alarm_201_drewno(w):
    w.nodes |= {0x57}; w.B[0x1d7] = [2000] * 4; w.B[0x2d7] = [2000, 0, 0, 0]; w.set((0x299d, 1)); drewno(w, 1); w.step(50); w.B[0x2d7] = [0] * 4; w.until(lambda: 201 in w.act, 900); w.step(20); w.ev.clear(); w.step(200)
    chk('14 drewno', '0x299D = 1, drewno, brak obrotow -> alarm 201 trzyma, ale BEZ blokady: co 10 tikow cykl stanow 1 -> 10 -> 0 -> 1 (20 cykli w 200 tikach)', [True, 20], [201 in w.act, sum(e[1] == 'st' and e[3] == 10 for e in w.ev)]); RES[-1]['uwaga'] = 'dmuchawa pulsuje 20 % / 0'
    w.B[0x2d7] = [2000, 0, 0, 0]; w.step(100); chk('14 drewno', 'obroty wrocily: alarm 201 trzyma do potwierdzenia', True, 201 in w.act); ack(w); w.step(30); w.ev.clear(); w.step(100); chk('14 drewno', 'po potwierdzeniu alarm znika, stan 1 bez przerw', [False, 1, 0], [201 in w.act, w.state(), sum(e[1] == 'st' for e in w.ev)])
def _petla(w, al, *kv):
    w.nodes |= {0x57}; w.B[0x1d7] = [2000] * 4; w.B[0x2d7] = [2000, 0, 0, 0]; w.set(*kv); drewno(w, 1); w.step(50)
    if al == 4: w.B[0x3d6][2] = 4095
    if al == 6: w.B[0x3d6][2] = raw(1000)
    if al == 51: w.set((0x3604, 100), (0x3601, 90))
    w.until(lambda: al in w.act, 900); w.step(20); w.ev.clear(); w.step(200); chk('14 drewno', f'drewno, alarm {al}: brak blokady, co 10 tikow cykl 10 -> 0 -> 1 (20 w 200 tikach)', [True, 20], [al in w.act, sum(e[1] == 'st' and e[3] == 10 for e in w.ev)])
@test(T4)
def alarm_4_drewno(w): _petla(w, 4, (0x374d, 0))
@test(T4)
def alarm_6_drewno(w): _petla(w, 6, (0x374d, 0))
@test(T4)
def alarm_51_drewno(w): _petla(w, 51)
@test(T4)
def alarm_140_drewno_trzyma(w):
    do2(w, 1); w.step(5); w.poke(BO + 0x1ec, 17950, 'H'); cisza(w); w.until(lambda: 140 in w.act, 400); w.step(20); w.ev.clear(); w.step(200); chk('14 drewno', 'drewno, alarm 140: stan 10 trzyma bez cykli', [10, 0], [w.state(), sum(e[1] == 'st' for e in w.ev)], 0, 'licznik')
@test(T4)
def histereza_pokojowa(w):
    w = swiat({0x3505: 2, 0x22a1: 5, 0x2105: 1}); vd._co(w, 3, ((0x2142, 1), (0x3505, 1), (0x2315, 0), (0x3720, 0), (0x22a1, 5), (0x22a5, 1), (0x22e5, 8), (0x22bd, 3))); w.nodes |= {0x49}; w.B[0x2d6][3] = raw(0); r = []
    for t in (200, 209, 210, 209, 208, 207): w.B[0x1c9] = PDO(0, t & 255, t >> 8, 0xb8, 0x0b); w.step(300); r.append(w.P(0x22ad))
    chk('8', 'zadana pokojowa 21,0, 0x22E5 = 8, 0x22BD = 3: pokoj 20,0 / 20,9 / 21,0 (obnizenie wlacza sie) / 20,9 / 20,8 / 20,7 (wylacza)', [51, 45, 37, 37, 38, 46], r)
@test(T4)
def alarm_201_wyl(w): _201(w, 0, 1); chk('14 drewno', '0x299D = 0: brak obrotow bez alarmu, stan 5 trwa', [False, 5], [201 in w.act, w.state()])
def _36(w, v):
    vd._co(w, 3, ((0x2142, 1), (0x3505, 1), (0x3720, 0))); w.B[0x2d6][3] = raw(0); w.step(600); a = w.P(0x22ad); w.B[0x2d6][3] = v; w.until(lambda: 36 in w.act, 700); w.step(300); q = [36 in w.act, w.P(0x22ad), w.P(0x3729)]; t = w.P(0x3721); w.B[0x2d6][3] = raw(0); w.step(500); return a, q, t, [36 in w.act, w.P(0x22ad)]
@test(T4)
def alarm_36_przerwa(w):
    a, q, t, k = _36(w, 4095); chk('14', 'przerwa czujnika zewn. (raw 4095), obieg pogodowy: alarm 36, ale krzywa liczy dalej z odczytu -34 C: zadana 45 -> 62, zima', [45, True, 62, 0], [a, *q]); RES[-1]['uwaga'] = f'0x3721 = {t}'; chk('14', 'czujnik wrocil: alarm 36 znika sam, zadana 45', [False, 45], k)
@test(T4)
def alarm_36_zwarcie(w):
    a, q, t, k = _36(w, 0); chk('14', 'zwarcie czujnika zewn. (raw 0): alarm 36, odczyt 150 C -> tryb lato, zadana CO 7 (ogrzewanie wylaczone)', [45, True, 7, 1], [a, *q]); RES[-1]['uwaga'] = f'0x3721 = {t}'; chk('14', 'czujnik wrocil: alarm 36 znika sam, zadana 45', [False, 45], k)

# ---------- palnik ----------
def _cisza(w, h, sil, n):
    rtc(w, 2, h); w.set((0x2151, sil), (0x3508, 22), (0x3509, 6), (0x3003, 0), (0x2258, 3), (0x228b, 10)); w.watch = {'g': lambda: w.P(0x2276)}; rozpal(w); w.until(lambda: w.state() == 7, 60); w.ev.clear(); w.until(lambda: w.state() == 1, 2500)
    chk('3', f'0x2258 = 3, 0x2151 = {sil}, godz. {h} (cisza 22-6): ruchow rusztu w stanie 7 = {n}', n, sum(e[2] == 1 and e[3] == 0 for e in w.ev if e[1] == 'g'))
@test(T4)
def cisza_rusztu_noc(w): _cisza(w, 23, 1, 1)
@test(T4)
def cisza_rusztu_dzien(w): _cisza(w, 12, 1, 4)
@test(T4)
def cisza_rusztu_wyl(w): _cisza(w, 23, 0, 4)
@test(B4)
def przeplywomierz_362b(w):
    r = []
    for v in (0, 1):
        w.set((0x362b, v), (0x2273, 0)); w.step(40); a = w.P(0x4007); w.set((0x2273, 10)); w.step(40); r.append(w.P(0x4007) - a)
    chk('6', 'korekta 0x2273 = +10 dziala przy 0x362B = 0 i 1', [10, 10], r); w.set((0x362b, 2)); w.step(5); chk('6', '0x362B = 2 poza zakresem 0..1: wartosc nieprzyjeta (warunek >= 2 w 0x08063F3A nieosiagalny)', True, w.P(0x362b) < 2)
@test(B4)
def alarm_1_modulacja(w):
    w.watch = {'st': w.state}; w.step(300); a = [w.state(), w.m(BO + 0xf2)]; w.B[0x2d6][0] = 4095; t = w.until(lambda: 1 in w.act, 900); w.step(30); chk('14', 'stan 5, przerwa czujnika kotla: alarm 1 po ok. 25 s', 250, t, 15)
    chk('14', 'alarm 1 ze stanu 5: od razu stan 0 bez wygaszania, mode 0, dmuchawa i oba podajniki 0, pompy 0x32', [5, 3, 0, 0, 0, 0, 0, 0x32], [*a, w.state(), w.m(BO + 0xf2), w.P(0x4007), w.bit(0x356, 2, 1), w.bit(0x456, 0, 1), w.out[0x256][0]]); w.step(1500); chk('14', 'bez czujnika stan 0 trzyma (150 s)', [0, True], [w.state(), 1 in w.act])
    w.B[0x2d6][0] = raw(550); w.step(600); chk('14', 'czujnik wrocil: alarm znika sam, mode 3, palnik w stanie 6 (wygaszanie przed nowym startem)', [False, 3, 6], [1 in w.act, w.m(BO + 0xf2), w.state()])
@test(B4)
def pulap_mocy(w):
    """jedyny odbiornik = wirtualny (0x3004 temperatura, 0x300F moc); kociol daleko od zadanej, wiec PID = 100 %"""
    w.B[0x2d6][0] = raw(500); w.set((0x2002, 3), (0x2003, 80)); r = {}
    def idz(n, p, m):
        for _ in range(n // 10): w.set((0x2002, p), (0x2064, 0), (0x2005, 1), (0x3004, 80), (0x300f, m)); w.step(10)
        return [w.P(0x4006), w.m(BO + 0x276, 'H')]
    for _ in range(12):
        if idz(600, 3, 100)[0] >= 100: break
    a = [idz(40, 2, 100), idz(40, 2, 70), idz(40, 2, 30), idz(40, 3, 30)]
    chk('4', 'program 2: moc zadana palnika = min(PID, max(suma mocy odbiornikow, 0x2270)); odbiornik 100 / 70 / 30 % -> 100 / 70 / 50', [100, 70, 50], [x[1] for x in a[:3]]); RES[-1]['uwaga'] = f'PID {[x[0] for x in a]}'
    chk('4', 'program 3 (reczny): pulap = 0x2271, moc odbiornika 30 % nie ogranicza', 100, a[3][1])
if __name__ == '__main__': vd.main(T4, B4)
