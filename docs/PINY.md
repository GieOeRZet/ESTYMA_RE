# Mapa pinów MCU (z konfiguracji GPIO_Init / GPIO_PinAFConfig wykonanej w emulacji)

Źródło: `tools/pinmap.py` – hooki kodu na `0x08067D70` (GPIO_Init: struktura {pins u32, mode, speed, otype, pupd}) i `0x08067DF4` (GPIO_PinAFConfig: port, nr pinu, AF) podczas bootu i 3000 ticków. Pewność: wysoka co do konfiguracji; **funkcja pinu (nazwa sygnału) wynika z numeru AF** wg tabeli STM32F4 (AF14=LTDC, AF9=CAN2/LTDC, AF12=FMC, AF4=I2C1-3, AF5/AF6=SPI) – przypisanie nazw sygnałów = średnia pewność. Piny bez AF to zwykłe GPIO (we/wy).

| Pin | Tryb | AF | Typ wyjścia | Pull | Uwagi |
|---|---|---|---|---|---|
| PA0 | AF | AF1 | PP | PU | TIM1/2 |
| PA3 | AF | AF14 | PP | - | LTDC |
| PA4 | AF | AF14 | PP | - | LTDC |
| PA6 | AF | AF14 | PP | - | LTDC |
| PA7 | AF | AF2 | PP | - | TIM3-5 |
| PA8 | AF | AF14 | PP | - | LTDC |
| PA9 | AF | AF1 | PP | - | TIM1/2 |
| PA11 | AF | AF14 | PP | - | LTDC |
| PA12 | AF | AF14 | PP | - | LTDC |
| PB0 | AF | AF9 | PP | - | CAN1/2/LTDC/TIM12-14 |
| PB5 | OUT |  | PP | - |  |
| PB6 | AF | AF4 | OD | - | I2C1-3 |
| PB7 | AF | AF4 | OD | - | I2C1-3 |
| PB8 | AF | AF14 | PP | - | LTDC |
| PB9 | AF | AF14 | PP | - | LTDC |
| PB10 | AF | AF14 | PP | - | LTDC |
| PB11 | AF | AF14 | PP | - | LTDC |
| PB12 | AF | AF9 | PP | PU | CAN1/2/LTDC/TIM12-14 |
| PB13 | AF | AF9 | PP | PU | CAN1/2/LTDC/TIM12-14 |
| PB14 | OUT |  | PP | PU |  |
| PB15 | AF | AF9 | PP | PU | CAN1/2/LTDC/TIM12-14 |
| PC0 | AF | AF12 | PP | - | FMC/SDIO |
| PC2 | AF | AF12 | PP | - | FMC/SDIO |
| PC3 | AF | AF12 | PP | - | FMC/SDIO |
| PC4 | OUT |  | PP | - |  |
| PC5 | IN |  | PP | - |  |
| PC6 | AF | AF14 | PP | - | LTDC |
| PC7 | AF | AF14 | PP | - | LTDC |
| PC9 | AF | AF2 | PP | - | TIM3-5 |
| PC10 | AF | AF14 | PP | - | LTDC |
| PD0 | AF | AF12 | PP | - | FMC/SDIO |
| PD1 | AF | AF12 | PP | - | FMC/SDIO |
| PD3 | AF | AF14 | PP | - | LTDC |
| PD6 | AF | AF14 | PP | - | LTDC |
| PD8 | AF | AF12 | PP | - | FMC/SDIO |
| PD9 | AF | AF12 | PP | - | FMC/SDIO |
| PD10 | AF | AF12 | PP | - | FMC/SDIO |
| PD11 | OUT |  | PP | PU |  |
| PD14 | AF | AF12 | PP | - | FMC/SDIO |
| PD15 | AF | AF12 | PP | - | FMC/SDIO |
| PE0 | AF | AF12 | PP | - | FMC/SDIO |
| PE1 | AF | AF12 | PP | - | FMC/SDIO |
| PE7 | AF | AF12 | PP | - | FMC/SDIO |
| PE8 | AF | AF12 | PP | - | FMC/SDIO |
| PE9 | AF | AF12 | PP | - | FMC/SDIO |
| PE10 | AF | AF12 | PP | - | FMC/SDIO |
| PE11 | AF | AF12 | PP | - | FMC/SDIO |
| PE12 | AF | AF12 | PP | - | FMC/SDIO |
| PE13 | AF | AF12 | PP | - | FMC/SDIO |
| PE14 | AF | AF12 | PP | - | FMC/SDIO |
| PE15 | AF | AF12 | PP | - | FMC/SDIO |
| PF0 | AF | AF12 | PP | - | FMC/SDIO |
| PF1 | AF | AF12 | PP | - | FMC/SDIO |
| PF2 | AF | AF12 | PP | - | FMC/SDIO |
| PF3 | AF | AF12 | PP | - | FMC/SDIO |
| PF4 | AF | AF12 | PP | - | FMC/SDIO |
| PF5 | AF | AF12 | PP | - | FMC/SDIO |
| PF6 | OUT |  | PP | PU |  |
| PF7 | AF | AF5 | PP | PU | SPI1/2 |
| PF8 | AF | AF5 | PP | PU | SPI1/2 |
| PF9 | AF | AF5 | PP | PU | SPI1/2 |
| PF10 | AF | AF14 | PP | - | LTDC |
| PF11 | AF | AF12 | PP | - | FMC/SDIO |
| PF12 | AF | AF12 | PP | - | FMC/SDIO |
| PF13 | AF | AF12 | PP | - | FMC/SDIO |
| PF14 | AF | AF12 | PP | - | FMC/SDIO |
| PF15 | AF | AF12 | PP | - | FMC/SDIO |
| PG0 | AF | AF12 | PP | - | FMC/SDIO |
| PG1 | AF | AF12 | PP | - | FMC/SDIO |
| PG2 | OUT |  | PP | PU |  |
| PG3 | OUT |  | PP | PU |  |
| PG4 | AF | AF12 | PP | - | FMC/SDIO |
| PG5 | AF | AF12 | PP | - | FMC/SDIO |
| PG6 | AF | AF14 | PP | - | LTDC |
| PG7 | AF | AF14 | PP | - | LTDC |
| PG8 | AF | AF12 | PP | - | FMC/SDIO |
| PG10 | AF | AF9 | PP | - | CAN1/2/LTDC/TIM12-14 |
| PG11 | AF | AF14 | PP | - | LTDC |
| PG12 | AF | AF9 | PP | - | CAN1/2/LTDC/TIM12-14 |
| PG15 | AF | AF12 | PP | - | FMC/SDIO |

Liczba skonfigurowanych pinów: 80 (wywołań GPIO_Init: 29, PinAFConfig: 72)
