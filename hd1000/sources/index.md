# Ibanez HD1000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ibanez HD1000 owner's manual | May 1983 | a scan; no maker's link found | controls, modes, circuit description, specifications |
| D2 | [NEC 1987 Microcomputer Products, Vol. 1](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf) | 1987 | bitsavers | the µPD7502, from p. 3-59: its memory map, ports and reset; the µPD7500 series tool selection guide |
| D3 | [NEC 1988 Product Selection Guide](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1988_NEC_Product_Selection_Guide.pdf) | 1988 | bitsavers | the µPD65010, p. 6-3 |

A service manual exists but we found no free copy; sellers list one ([Manuals Warehouse](https://www.manualswarehouse.com/mani001.htm),
[Transanalog](https://www.transanalog.com/manuals/Ibanez/)). We have not seen it.

## Firmware builds read

None.

## Tools

None: the chip markings were read from photos.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| R1 | [E&MM review, November 1983](https://www.muzines.co.uk/articles/ibanez-hd1000-harmonics-delay/1740) | a look inside: one large single-sided board with about 29 chips; no part numbers |
| R2 | [Home & Studio Recording review, January 1985](https://www.muzines.co.uk/articles/ibanez-hd1000-harmonics-delay/6292) | how the pitch shifter crossfades between two delay lines |
| R3 | [GroupDIY thread](https://groupdiy.com/threads/looking-for-ibanez-hd1000-harmonics-delay-schematic.62155/) | owners' repair notes: a worn PITCH pot (50 kΩ) and an unsolved display fault |
| R4 | [MAME's Roland JX-8P driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) | a synth with µPD7537/7538A display CPUs of the same family: their core and ROMs are not in MAME |
