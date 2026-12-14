"""Katalog funkcji firmware (statyczny): granice funkcji (push ... lr), rozmiar, wywolywane funkcje (bl), liczba wywolujacych,
stringi (literaly wskazujace na napisy), rejestry peryferiow (stale 0x40000000-0x5FFFFFFF z literal pool), odwolania do RAM globalnego.
Wynik: docs/KATALOG_FUNKCJI.tsv"""
import sys,re,json,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from cg import INS
from fwlib import u32,D,BASE
ad=[i[0] for i in INS]
# granice funkcji: instrukcja 'push' zawierajaca lr (poczatek), lub poczatek po 'pop pc'/'bx lr' + wyrownanie
starts=[]
for n,(a,sz,mn,op) in enumerate(INS):
    if mn.startswith('push') and 'lr' in op: starts.append(a)
starts=sorted(set(starts));ss=set(starts)
def func_of(a):
    import bisect
    k=bisect.bisect_right(starts,a)-1
    return starts[k] if k>=0 else None
import bisect
# analiza kazdej funkcji do nastepnego startu
STR={}
def try_str(v):
    if not (0x08010000<=v<0x08200000): return None
    o=v-BASE;b=D[o:o+80];e=b.find(b'\0')
    if e<4: return None
    s=b[:e]
    if all(32<=c<127 for c in s) and sum(chr(c).isalpha() for c in s)>=3: return s.decode()
    return None
rows=[];callers=collections.Counter();calls={}
idx={a:n for n,(a,*_) in enumerate(INS)}
for fi,f in enumerate(starts):
    end=starts[fi+1] if fi+1<len(starts) else ad[-1]+2
    k=bisect.bisect_left(ad,f);k2=bisect.bisect_left(ad,end)
    cs=[];strs=[];per=set();ram=set()
    for a,sz,mn,op in INS[k:k2]:
        if mn in('bl','bl.w','blx') or (mn.startswith('b') and mn in('b.w',) ): 
            m=re.match(r'#(0x[0-9a-f]+)$',op)
            if m:
                t=int(m.group(1),16)
                if mn!='b.w' or t<f or t>=end: cs.append(t)
        if mn.startswith('ldr') and 'pc' in op and '#' in op:
            try:
                off=int(op.split('#')[-1].rstrip(']'),0);v=u32(((a+4)&~3)+off)
            except Exception: continue
            s=try_str(v)
            if s: strs.append(s)
            elif 0x40000000<=v<0x60000000: per.add(v)
            elif 0x20000000<=v<0x20040000: ram.add(v)
    calls[f]=cs
    for t in set(cs): callers[t]+=1
    rows.append((f,end-f,k2-k,cs,strs,per,ram))
def pname(v):
    P=[(0x40000000,'TIM2'),(0x40000400,'TIM3'),(0x40000800,'TIM4'),(0x40000C00,'TIM5'),(0x40001000,'TIM6'),(0x40001400,'TIM7'),(0x40002800,'RTC'),(0x40002C00,'WWDG'),(0x40003000,'IWDG'),(0x40003800,'SPI2'),(0x40003C00,'SPI3'),(0x40004400,'USART2'),(0x40004800,'USART3'),(0x40005400,'I2C1'),(0x40005800,'I2C2'),(0x40005C00,'I2C3'),(0x40006400,'CAN1'),(0x40006800,'CAN2'),(0x40007000,'PWR'),(0x40007400,'DAC'),(0x40010000,'TIM1'),(0x40011000,'USART1'),(0x40012000,'ADC'),(0x40013000,'SPI1'),(0x40013800,'SYSCFG'),(0x40013C00,'EXTI'),(0x40014000,'TIM9'),(0x40015800,'SPI5'),(0x40016800,'LTDC'),(0x40020000,'GPIOA'),(0x40020400,'GPIOB'),(0x40020800,'GPIOC'),(0x40020C00,'GPIOD'),(0x40021000,'GPIOE'),(0x40021400,'GPIOF'),(0x40021800,'GPIOG'),(0x40021C00,'GPIOH'),(0x40022000,'GPIOI'),(0x40023000,'CRC'),(0x40023800,'RCC'),(0x40023C00,'FLASH'),(0x40024000,'BKPSRAM'),(0x40026000,'DMA1'),(0x40026400,'DMA2'),(0x4002B000,'DMA2D'),(0x40000000,'?')]
    best=None
    for b,n in P:
        if v>=b and (best is None or b>best[0]): best=(b,n)
    return best[1] if best and v-best[0]<0x400 else '0x%08x'%v
out=['addr\tsize_B\tn_ins\tn_callers\tcallees\tstrings\tperipherals\tram_globals']
for f,sz,ni,cs,strs,per,ram in rows:
    out.append('\t'.join([hex(f),str(sz),str(ni),str(callers.get(f,0)),','.join(sorted({hex(c) for c in cs if c in ss}))[:200],'|'.join(dict.fromkeys(strs))[:160],','.join(sorted({pname(p) for p in per})),','.join(sorted(hex(r) for r in ram))[:120]]))
open('/home/user/estyma_re/docs/KATALOG_FUNKCJI.tsv','w').write('\n'.join(out)+'\n')
print(len(rows),'funkcji;',sum(1 for r in rows if r[5]),'z peryferiami;',sum(1 for r in rows if r[4]),'ze stringami')
