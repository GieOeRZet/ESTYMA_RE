"""Mapa pinow: hooki kodu na GPIO_Init (0x08067D70) i GPIO_PinAFConfig (0x08067DF4) podczas bootu+kilku ticków; wynik docs/PINY.md"""
import sys,struct,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from emu import *
from unicorn.arm_const import *
import sched as S
PORT={0x40020000:'A',0x40020400:'B',0x40020800:'C',0x40020C00:'D',0x40021000:'E',0x40021400:'F',0x40021800:'G',0x40021C00:'H',0x40022000:'I',0x40022400:'J',0x40022800:'K'}
init=[];af=[]
def hk_init(uc,a,s,u):
    p=uc.reg_read(UC_ARM_REG_R0);st=uc.reg_read(UC_ARM_REG_R1);b=bytes(uc.mem_read(st,8))
    pins,mode,speed,ot,pu=struct.unpack('<IBBBB',b);init.append((PORT.get(p,hex(p)),pins,mode,speed,ot,pu))
def hk_af(uc,a,s,u):
    af.append((PORT.get(uc.reg_read(UC_ARM_REG_R0),hex(uc.reg_read(UC_ARM_REG_R0))),uc.reg_read(UC_ARM_REG_R1),uc.reg_read(UC_ARM_REG_R2)))
orig=S.boot
def boot_hooked(*a,**k):
    return orig(*a,**k)
# boot() tworzy Emu wewnatrz -> podmieniamy Emu tak, by dolozyc hooki zaraz po utworzeniu
import boot as B
OE=B.Emu
class E2(OE):
    def __init__(s):
        OE.__init__(s);s.uc.hook_add(UC_HOOK_CODE,hk_init,begin=0x08067D70,end=0x08067D71);s.uc.hook_add(UC_HOOK_CODE,hk_af,begin=0x08067DF4,end=0x08067DF5)
B.Emu=E2
S.boot=B.boot
sm=S.Sim();sm.run_estyma(3000)
MODE={0:'IN',1:'OUT',2:'AF',3:'AN'};PU={0:'-',1:'PU',2:'PD'};OT={0:'PP',1:'OD'}
pins={}
for p,mask,mode,speed,ot,pu in init:
    for n in range(16):
        if mask>>n&1: pins[(p,n)]=dict(mode=MODE.get(mode,mode),speed=speed,ot=OT.get(ot,ot),pu=PU.get(pu,pu),af=None)
for p,n,a in af:
    pins.setdefault((p,n),dict(mode='?',speed=0,ot='?',pu='?',af=None))['af']=a
o=['# Mapa pinów MCU (z konfiguracji GPIO_Init / GPIO_PinAFConfig wykonanej w emulacji)','','Źródło: `tools/pinmap.py` – hooki kodu na `0x08067D70` (GPIO_Init: struktura {pins u32, mode, speed, otype, pupd}) i `0x08067DF4` (GPIO_PinAFConfig: port, nr pinu, AF) podczas bootu i 3000 ticków. Pewność: wysoka co do konfiguracji; **funkcja pinu (nazwa sygnału) wynika z numeru AF** wg tabeli STM32F4 (AF14=LTDC, AF9=CAN2/LTDC, AF12=FMC, AF4=I2C1-3, AF5/AF6=SPI) – przypisanie nazw sygnałów = średnia pewność. Piny bez AF to zwykłe GPIO (we/wy).','','| Pin | Tryb | AF | Typ wyjścia | Pull | Uwagi |','|---|---|---|---|---|---|']
AFN={4:'I2C1-3',5:'SPI1/2',6:'SPI3',9:'CAN1/2/LTDC/TIM12-14',10:'USB/…',11:'ETH',12:'FMC/SDIO',14:'LTDC',7:'USART1-3',8:'USART4-8',3:'TIM8-11',2:'TIM3-5',1:'TIM1/2'}
for (p,n),v in sorted(pins.items()):
    o.append('| P%s%d | %s | %s | %s | %s | %s |'%(p,n,v['mode'],'' if v['af'] is None else 'AF%d'%v['af'],v['ot'],v['pu'],AFN.get(v['af'],'') if v['af'] is not None else ''))
o.append('');o.append('Liczba skonfigurowanych pinów: %d (wywołań GPIO_Init: %d, PinAFConfig: %d)'%(len(pins),len(init),len(af)))
open('/home/user/estyma_re/docs/PINY.md','w').write('\n'.join(o)+'\n')
print(len(pins),len(init),len(af))
