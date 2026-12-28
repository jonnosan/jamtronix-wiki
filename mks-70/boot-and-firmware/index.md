# Roland MKS-70: boot and firmware

## Firmware images

No image was read here. Roland never published one; Vecoven publishes his own firmware as SysEx files on his
site's download page, not linked here because it links the image files.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | ROM A, assigner program, 32 KB | assigner board IC6, seen at 8000–FFFF | 1.03, 1.08 (the last Roland); JX-10 2.00, 2.10, 2.30 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [llamamusic](https://llamamusic.com/super-jx/ROMs.html)) |
| V2 | ROMs B and C, sound board programs, 16 KB each (JX-10 8 KB) | one on each sound board, IC1, seen at 0000–3FFF by the 8031 | 1.02 and older (stuck notes reported); 1.03 to 1.06 the same data, B and C differing from each other | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [llamamusic](https://llamamusic.com/super-jx/ROMs.html), [Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| V3 | JX-10 2.30 "tone edit" | ROM A | a third-party patch of 2.30 that lets tones be edited by SysEx, by Colin Fraser; carried by MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [Colin Fraser](http://www.colinfraser.com/jx10/jx.htm)) |
| V4 | µPD7538A display controller | assigner board, mask ROM | not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |

### Vecoven firmware

Frederic Vecoven rewrote the assigner program from scratch, using an emulator of his own to study Roland's code, and
modified the sound board program (reported: [Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)).

| ID | Build | Where it goes | What it is | Tag |
|---|---|---|---|---|
| W1 | 3.00–3.15 | an EPROM in place of ROM A | the rewritten assigner: per-tone SysEx IPR, tone CCs (3.02), both tones at once, odd/even note filtering for two MKS-70s (3.04), 16-bank cartridges (3.05), GU280 display (3.11), MKS-70 arpeggiator (3.14) | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html)) |
| W2 | 3.16–3.24 | the flash module (3.17, 3.20–3.22 also EPROM) | 16 or 32 banks in flash, MIDI updates; JX-8P tone import (3.18, bootloader 1.02) | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html)) |
| W3 | 4.00–4.18 | ROM A or flash, with the PWM kit: DS80C320 CPUs and new ROMs B and C on the sound boards | pulse-width modulation, new envelopes and LFO; from 4.07 runs without the PWM daughter boards but still needs the new CPUs and ROMs | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html), [Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| W4 | Bootloader 1.00, 1.02 | flash module | receives the application over SysEx; 4.12 needs 1.02 | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html)) |
| W5 | 3.24 display echo (r3–r8) | flash module, application only | [houtson/mks-70_control](https://github.com/houtson/mks-70_control)'s experimental patch of Vecoven 3.24: sends the display as SysEx; not a Vecoven release | reported |

Listed on [altstrument](https://altstrument.org/devices/roland-mks-70/) (Vecoven Super JX and three editors) and, for
the keyboard, [altstrument's JX-10 page](https://altstrument.org/devices/roland-jx-10/); the
[awesome list](https://github.com/Lapin/awesome-music-gear-firmware#roland) has no Super JX entry (both searched 28 Dec
2026).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At power-on a message is shown with the outputs muted, then after a few seconds the play display | documented |
| B2 | The sound board's 8031 runs without interrupts but for the serial port: one loop of about 10 ms updates every voice's CVs | reported ([Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)) |

### Power-on keys

Roland's manual documents none. With Vecoven's firmware (reported: [Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html),
[flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)):

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **B** held, flash module | bootloader: a self-test, then `BOOTLOADER READY`; it takes a firmware SysEx file. A runs the application if it is valid; B shows the bootloader and application versions; C the flash ID and CPLD version | the application, when one is sent | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |
| K2 | **ENTER** held | sets the GU280 display option to off (garbage on the display) | no | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| K3 | **WRITE** and LEFT held (named for the JX-10) | all settings to defaults; patches and tones kept | settings | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Roland: replace ROM A on the assigner and, if old, ROMs B and C; on the MKS-70 the sound boards are lifted to reach the assigner | reported ([llamamusic](https://llamamusic.com/super-jx/ROMs.html), [Vecoven's EPROM guide](https://www.vecoven.com/superjx/downloads/files/EPROM_A_REPLACEMENT_MKS70.pdf)) |
| U2 | Vecoven, EPROM: the same swap. Flash module: it plugs into the ROM A socket (pin 1 marked); then K1 and send the SysEx file with about 100 ms between messages | reported ([flash page](https://www.vecoven.com/superjx/flash/flash.html), [flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |
| U3 | The bootloader checks the application: a CRC-16 (CCITT-FALSE) over 8000–FFFF, computed in two 16 KB halves, must leave residue zero; update packets carry 32 data bytes in groups of seven with a high-bit byte | reported ([houtson/mks-70_control](https://github.com/houtson/mks-70_control)) |
| U4 | Dump patches and tones before 4.x: 4.x converts tones and 3.x can't read them back | reported ([Vecoven release notes, 4.00](https://www.vecoven.com/superjx/superjx/release.html)) |
| U5 | Development: Vecoven built a USB EPROM emulator and a PIC-based stand-in assigner to work on the sound boards | reported ([Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Roland's program shows its version on any key combination |
| Q2 | What changed between ROM A 1.03 and 1.08 |
| Q3 | Which MKS-70 button is the FAQ's LEFT |
