"""Dynamiczne dopasowanie ID alarmu -> ID tekstu (ekran Historia alarmow).
Wywoluje alarm_raise(obiekt,id) bezposrednio w emulatorze (jak Sim.inject), potem
otwiera/odswieza ekran Historia alarmow i zbiera nowe wyswietlone teksty."""
import sys,json
sys.path.insert(0,'/home/user/estyma_re/tools')
from guisim import *

ALARM_OBJ=0x20024794
ALARM_RAISE=0x08025198
ALARM_CLEAR_ACTIVE=0x08025104  # alarm_deactivate

def raise_alarm(g,aid):
    u=g.u;ctx=u.context_save()
    try: g.sm.e.call(ALARM_RAISE,(ALARM_OBJ,aid),maxins=500000)
    except UcError: pass
    u.context_restore(ctx)

def goto_history(g):
    g.start();g.settle2()
    g.tap(35,250,4,4)   # hamburger -> MENU
    g.settle2()
    g.tap(200,225,4,4)  # 4th item -- sprawdzimy czy to Historia alarmow
    g.settle2()

if __name__=='__main__':
    g=Gui();g.start();g.settle2()
    g.tap(35,250,4,4);g.settle2()
    g.png('/tmp/cr/menu_top.png',0xc0000000)
    sn_menu=g.snap()
    ids=json.loads(sys.argv[1]) if len(sys.argv)>1 else []
    out={}
    for aid in ids:
        g.restore(sn_menu)
        g.drawn=[]
        g.tap(200,225,4,4);g.settle2()
        before=set(g.drawn)
        raise_alarm(g,aid)
        g.drawn=[]
        g.settle2()
        after=g.drawn[:]
        out[aid]=sorted(set(after)-before)
        print(aid,hex(aid),out[aid])
    json.dump(out,open('/tmp/cr/alarmnames_raw.json','w'))
