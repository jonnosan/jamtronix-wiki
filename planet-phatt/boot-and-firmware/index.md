# E-mu Planet Phatt and Carnaval: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Planet Phatt OS | two 27C2001 EPROMs, high and low bytes | 1.01 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); code (read, [R1](https://wiki.jamtronix.com/planet-phatt/sources/index.md#R1)) |
| V2 | Carnaval OS | two ST M27C2001 EPROMs | 1.00 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); code (read, [R2](https://wiki.jamtronix.com/planet-phatt/sources/index.md#R2)) |
| V3 | Sounds | an 8 MB sample ROM card | Planet Phatt sets `0D` and `0E`; Carnaval's not known | documented (Planet Phatt IDs); reported (size) |

E-mu published no images. No other versions were found. The version shows in the reply to `F0 18 0A dd 0A F7`
(documented).

## Interesting strings

From Planet Phatt 1.01 ([R1](https://wiki.jamtronix.com/planet-phatt/sources/index.md#R1)) and, where a row says so, Carnaval 1.00 ([R2](https://wiki.jamtronix.com/planet-phatt/sources/index.md#R2)); curated, not
every string. Addresses are each image's own (it runs at 0). As on the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#interesting-strings),
screen text is laid out for the 2 × 16 LCD: the credit screens are 36-byte entries, the top line, a `~` that splits
the lines, then the bottom line, here written as "role: name".

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x148 | version | 1997 E-mu v1.01 (Carnaval: 1997 E-mu v1.00) | the version string after the checksum block ([B3](#B3)) |
| W2 | 0x91F0 | credit | PLANET PHATT: Development Team; DIRECTED BY: Sean Wilhelmsen; PRODUCED BY: Janis Chaffin; SCREENPLAY: Tony Dean; CONTINUITY: Scott Ruda; KEY GRIP: Kevin Moore; DOLLY GRIP: Whitney Preston; BEST BOY: Ed Rudnick; ILLUSTRATION: Riley Smith; FINANCE CONSULT: Jeff Sumida; BOOM OPERATOR: Steve Spirn; GAFFER: Michael LaBauve; SET DESIGN: Steve Thompson; ENTOMOLOGIST 1: Conrad Praetzel; ENTOMOLOGIST 2: Frank Preuss; AUDIO PRO: Ron E. Beck; SOUNDS: Sam Ward, Doug Grigsby, Fred Z., G.LOW.O.r?m., Andy Schlesinger, Mark Blasquez, Eric Cunningham, Clark Salisbury, Jason Miles, Jay Dittamo, Chris Lang, David Ritch, Robert Semrow, Michael Struble, Rob Lodes; ALUMNUS: Josh Jeffe; EXEC PRODUCER: Tim Swartz | the credit screens, written as film credits; how they are shown was not traced (entry not found) |
| W3 | 0x9694 | credit, date | E-mu Systems Inc    MCMXCVII | the closing credit screen: the maker and 1997 in Roman numerals (Carnaval: at `0x96E0`) |
| W4 | 0x9260 (Carnaval) | credit | CARNAVAL: The Cast; DIRECTOR: Mike Barnes; PRODUCER: Kevin Moore; SCREENPLAY: Tony Dean; SALSA GODDESS: Rebeca Mauleon; MAMBO KING: Bosco el Gitano; DR. GROOVE: Ron E. Beck; TV REPAIR MAN: Scott Ruda; CAPTAIN KEYS: Kenny Campbell; KING CARACAS: Julio d'Escrivan; SPIN DOCTOR: Chuy Varela; SLICK STICKS: Peter Michael; SPEEDY SONICS: Andy Schlesinger; WIZARD WAVES: Ed Dickie; KILLER HERTZ: Mike Von Struble; MISTER MIC: Tim Prince; DR. DEMO: Dan Walker; SLY TROMBONE: Wayne Wallace; THE VOICE: Javier Muniz; BABY BASS: Phillip Retamoza; STUNT MAN: Frank Preuss; STUNT DOUBLE: Conrad Praetzel; STUNT DIRECTOR: Ed Rudnick; KEY GRIP: Rick Walker; BEST BOY: Michael Spiro; MAKEUP: Steve Thompson; MANUAL LABOR: Riley Smith; ORIGINAL STORY: Sean Wilhelmsen; STUDIO: Sonic Images; SPECIAL THANKS: The BIAS Team; EXEC PRODUCER: Tim Swartz; ON LOCATION IN: Santa Cruz, CA | the Carnaval's credit screens, in the same form |
| W5 | 0xE116 (Carnaval) | version | Carnaval, Jugando, con Fuego | the model's name and tagline, very likely its start-up screen (inferred) |
| W6 | 0x2CC2 | errors | * SYSTEM ERROR *     pc=, BUS, ADR, ILL, DVZ, CHN, ASN, PRV, TRa, TRf, GEN, ROT | the crash screen and short codes for the fault, very likely the 68000 exceptions: bus and address error, illegal instruction, divide by zero, privilege violation and others (inferred) |
| W7 | 0xC948, 0x5DD0 | test mode | DIAGNOSTICS; 1 Auto Cycle, 2 Auto Test, 3 Panel, 4 LCD, 5 NV RAM, 6 Program ROM, 7 G/H/Sound ROM, 8 NV Glitch, 9 MIDI, 10 Freq Response, 11 Channel Test, 12 Audio Return, 13 Initialize | the diagnostics menu ([B2](#B2), [K1](#K1)); in the Carnaval at `0xC998` and `0x5E40` |
| W8 | 0x6152, 0xCFE8 | test mode | RAM TEST, data bus short, msb (even byte) …; DESTROYS PRESETS Enter = OK | the RAM test's faults and the warning before a test that replaces the user presets ([K1](#K1)) |
| W9 | 0xD39A | test mode | G-Chip Test, H-Chip Test, SOUND ROM, Bank A | the sound-chip and sample-ROM tests ([B2](#B2)) |
| W10 | 0x8A58 | menu | DEMO SEQUENCE   Start | the Master page that starts the demo, as on the [Orbit](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md#S27) |
| W11 | 0x24DB8 | voices | sbs:Downeo, bas:EPlace, led:Bizz TTT, gtr:Ur Kiss, org:Filteree, syn:Phat Pad, pad:Angelica, hit:DanceOn … | the ROM preset names, 12 characters in 132-byte records; each begins with a category (`bts`, `bas`, `led`, `prc`, `syn`, `cmp`, `hit`, `gtr`, `scr`, `sfx`, `org`, `brs`, `sbs`, `pad`, `vox`, `rif`, `epo`, `dbs`) |

## Boot sequence

Read only as far as the diagnostics test. On the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md), the boot probes RAM, checks
the settings' checksum (a mismatch resets settings and Songs), and loads the LCD's characters; the same is likely here
(inferred).

| ID | Step | Tag |
|---|---|---|
| B1 | The reset code reads a row of the panel's buttons through the I/O chip (`0x600112`) and, when its low four bits read `C`, jumps to the diagnostics instead of booting: `0x5E70` on the Planet Phatt, `0x5EE0` on the Carnaval. The [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#B2) does the same, from the same address as the Planet Phatt | code |
| B2 | The diagnostics menu: auto cycle, auto test, panel, LCD, NV RAM, program ROM, the G-chip and H-chip tests, NV glitch, MIDI, frequency response, channel, audio return, Initialize | code (strings) |
| B3 | A checksum block as on the Orbit: a word at `0x140` and the ROM's length at `0x144` (`0x80000`, 512 KB), for the diagnostics' program-ROM test | code |
| B4 | At start-up a probe of the sound hardware sets the module type the version reply carries: `03` Planet Phatt, `04` Carnaval, `00` if the probe fails | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | very probably both cursor buttons, held at power-on | the hidden diagnostics menu ([B1](#B1), [B2](#B2)); some of its tests replace all user presets | some tests | code (the test and the menu); inferred (which buttons, from the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#B2)); not documented |

The Planet Phatt manual documents no power-on keys.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | An update is an EPROM swap: neither build has a loader, flash or update message | code |
| U2 | Back up first with Send MIDI Data (user presets, beats, master settings) | documented |

## Ghidra quick start

For your own session on your own copy of either build ([R1, R2](https://wiki.jamtronix.com/planet-phatt/sources/index.md#firmware-builds-read)). The labels files
are [ghidra-labels-phatt.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/planet-phatt/ghidra-labels-phatt.csv) and [ghidra-labels-carnaval.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/planet-phatt/ghidra-labels-carnaval.csv),
first-pass files that name the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the two 256 KB EPROMs of one build, interleaved into one 524,288-byte image: the high-byte chip's bytes at even addresses, the low-byte chip's at odd. Hashes in [sources.md](https://wiki.jamtronix.com/planet-phatt/sources/index.md#firmware-builds-read); the chips match MAME's `phatt` and `carnaval` sets | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader | code |
| J3 | Memory blocks | ROM `0x000000`–`0x07FFFF`, the image; uninitialised blocks for the LCD at `0x600080`, the I/O chip at `0x600100`–`0x60012F`, the sound chips from `0x800000`, and RAM to `0xFFFFFF` | code |
| J4 | Entry points | the 68000 vector table at 0: stack `0xFFFFFE`; reset `0x2980` (Planet Phatt), `0x29F0` (Carnaval) | code |
| J5 | Where to start | the SysEx gate and its 52-entry command table (`0x7A20` and `0x7A42` on the Planet Phatt), the panel handlers for `17` and `19`, the beat and Song handlers for `30`–`33`, the version reply at `0x7F8E`, the diagnostics at `0x5E70` / `0x5EE0`; RAM: the device ID `0xFFFFC84B`, the module type `0xFFFFD0FC`, the current beat `0xFFFFC9EE` | code |
| J6 | Traps | interleave the two chips first; the I/O chip is E-mu's own, not a stock 68901, so a 68901 register map misleads; a second, near-identical copy of the SysEx dispatch sits near `0x8000` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any Planet Phatt or Carnaval versions besides 1.01 and 1.00 exist |
| Q2 | Which buttons give the diagnostics pattern `C` |
| Q3 | How far the Planet Phatt and Carnaval code differs from the Orbit's V2.00 |
