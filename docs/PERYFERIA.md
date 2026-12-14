# Peryferia używane przez firmware (statycznie, z puli literałów funkcji)

Źródło: `tools/catalog.py` → `docs/KATALOG_FUNKCJI.tsv`. Pewność: wysoka co do odwołania do bloku rejestrów (stała w puli literałów); kierunek/funkcja pinów wymaga analizy konfiguracji GPIO (patrz `PINY.md`, jeśli istnieje). Odfiltrowano stałe, które nie są adresami peryferiów.

| Peryferium | Funkcje (adresy) |
|---|---|
| ADC | `0x806fd78`, `0x8070cb0` |
| BKPSRAM | `0x80101ac`, `0x8010e38`, `0x8011ce8` |
| CAN1 | `0x8071550` |
| CAN2 | `0x8070b6c`, `0x80754a8`, `0x807f9f8` |
| CRC | `0x8072d82`, `0x80731aa` |
| DMA1 | `0x80711cc` |
| DMA2 | `0x8070790`, `0x807089e`, `0x8070960`, `0x80711cc` |
| DMA2D | `0x8070ddc`, `0x807499a` |
| FLASH | `0x801db08`, `0x8024824`, `0x8024888`, `0x80248f2`, `0x8024a02`, `0x80743e8` |
| GPIOA | `0x8066b0c`, `0x806fbd0` |
| GPIOB | `0x806fbd0`, `0x806fd78`, `0x8070a14`, `0x8070b6c`, `0x8072166` |
| GPIOC | `0x806fbd0`, `0x8070332`, `0x8072166` |
| GPIOD | `0x806fbd0`, `0x8070332` |
| GPIOE | `0x8070332` |
| GPIOF | `0x806fbd0`, `0x8070332`, `0x807089e`, `0x8070960` |
| GPIOG | `0x806fbd0`, `0x8070332` |
| I2C1 | `0x8072114`, `0x8072280`, `0x80723d2`, `0x8072464` |
| I2C2 | `0x8072464` |
| I2C3 | `0x8072464` |
| IWDG | `0x804bae0` |
| LTDC | `0x806fd78`, `0x8070518`, `0x8074624`, `0x807499a` |
| PWR | `0x801dc10`, `0x80743e8` |
| RCC | `0x801dc10`, `0x8028840`, `0x80743e8` |
| RTC | `0x8028d94`, `0x8028e94`, `0x8028f78` |
| SPI1 | `0x80711cc` |
| SPI2 | `0x80711cc` |
| SPI3 | `0x80711cc` |
| TIM1 | `0x8027fdc`, `0x8028042`, `0x8028840` |
| TIM2 | `0x8027e28`, `0x8038aa2` |
| TIM3 | `0x8027f10`, `0x8027f94`, `0x8028840`, `0x8038aa2` |
| TIM4 | `0x8028840` |
| TIM5 | `0x8028840` |
| TIM6 | `0x8028840` |
| TIM7 | `0x8028840` |

Nie użyte (brak odwołań): USART1–3, DAC, SYSCFG/EXTI (poza RCC/TIM1 w init), WWDG. FMC (SDRAM @0xA0000140) i QSPI nie wykryte tą metodą (adresy 0xA0…).
