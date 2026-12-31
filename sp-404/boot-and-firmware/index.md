# Roland SP-404 family: boot and firmware

We read Roland's MKII 5.52 images (strings, headers and APP1's vector table, without disassembly: [R1](https://wiki.jamtronix.com/sp-404/sources/index.md#R1) to [R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3)); no image is linked here except from Roland's own pages. The SX and SP-404 images were not read.

## Firmware images

| ID | Model | What Roland issues | Contents | Tag |
|---|---|---|---|---|
| V1 | MKII | `sp404mk2_sys_v552.zip` from [Roland's 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/) | two files for the card's root: `SP404MKII_APP0.bin` and `SP404MKII_APP1.bin` | documented |
| V2 | MKII | `SP404MKII_APP1.bin` | the main processor's program, written to NOR from `0x60080000` and run in place; at most `0x37F000` bytes fit; not signed or checked by the loader. In 5.52 (2,652,672 bytes) the file starts with Thumb code, and its vector table at file offset `0x6EC` gives the stack `0x202BE008` (OCRAM) and reset `0x60080001`, so file offset 0 is `0x60080000` | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); code (5.52's size and vector table) |
| V3 | MKII | `SP404MKII_APP0.bin` | the BMC's program; encrypted. In 5.52 (2,359,296 bytes): a plaintext header naming `App1_Main`, the date `2026/06/12 08:51` and `5.520001`; high-entropy bytes (8.0 bits per byte) up to a plaintext banner `Roland TD003_C0AVER.1.03-BLD.07426` at `0x4BC00`; then mostly erased (`FF`) space with further blocks. APP1 names a file `A:/TD003_ROM.bin`, and its update menu lists `PAD 1: BMC` and `PAD 2: IMX`, so TD003 is probably Roland's name for the BMC program | reported ([nickpetty/dm-404](https://github.com/nickpetty/dm-404), [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SAFETY.md)); code (5.52's header, entropy, banner, strings); inferred (TD003 is the BMC) |
| V4 | SX and A | `sp404_sys_v107.zip` from [Roland's 1.07 page](https://www.roland.com/us/support/by_product/sp-404sx/updates_drivers/39ba2f11-6740-46d0-9286-0229f3c71bf7/) | `sp404sx_up.bin` (468,176 bytes) for the card's root; the SP-404A takes the same file, which replaces a factory 1.08 for good (U15) | documented; the size and the A reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| V5 | SX and A | container of `sp404sx_up.bin` | a big-endian length and unpacked size, an LZSS stream (the classic 4 KB-window scheme), padding, a 16-bit byte sum, then a 48-byte tag naming `MI059APLI` and the version and build; a bootloader update would be `sp404sx_bup.bin`, tagged `MI059BOOT` | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| V6 | SP-404 | system update 1.04, a zip with a readme, from [Roland's 1.04 page](https://www.roland.com/global/support/by_product/sp-404/updates_drivers/21b13e64-a247-438e-85bb-2589ce9fc656/) | `DCOAPL.BIN` for the card's root, by the service notes | documented |
| V7 | MKII | the 5.52 images | APP1 holds `2026/06/12`, `8:42`, `5.52` and `bb58d79` side by side, and a `Smpl Engine Build` banner; sizes and SHA-256 of both files and the zip in [sources.md](https://wiki.jamtronix.com/sp-404/sources/index.md#firmware-builds-read) | code |

### MKII system program versions

Dates are month and year as Roland gives them; Roland's pages list no 1.12 and no 4.00–4.03.

| ID | Version | Date | Main changes | Tag |
|---|---|---|---|---|
| W1 | 1.11 | Oct 2021 | skip-back sampling, pattern chain, effect grab, 16 input effects | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W2 | 1.13 | Nov 2021 | fixed velocity per pad | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W3 | 1.14 | Jan 2022 | pad mute, chromatic notes over MIDI, live mode, display off | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W4 | 1.15 | Apr 2022 | fixes, among them a freeze on malformed MIDI input | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W5 | 1.16 | Apr 2022 | version number only, for production | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W6 | 2.00 | Jul 2022 | chromatic recording in patterns, TR-REC, longer patterns, DJ mode roll and crossfader, SP-303-style reverse | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W7 | 2.01 | Aug 2022 | fixes | documented ([Roland 3.02 page](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270)) |
| W8 | 3.00 | Mar 2023 | pattern bounce, pad mute mode, effect motion recording, DJ cue points, cards up to 1 TB, faster app transfers | documented ([Roland 4.04 page](https://tr.roland.com/support/by_product/sp-404mk2/updates_drivers/508400)) |
| W9 | 3.01, 3.02 | Apr, May 2023 | fixes; a MIDI channel change for bank F pad 1 in mode B | documented ([Roland 4.04 page](https://tr.roland.com/support/by_product/sp-404mk2/updates_drivers/508400)) |
| W10 | 4.04 | Apr 2024 | looper, groove, multipad export, sound generator, Microscope, import of SX and A projects, loading projects straight from the card, MIDI start and stop for sampling | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |
| W11 | 4.05, 4.06, 4.07 | May, Oct, Nov 2024 | fixes | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |
| W12 | 5.00 | Apr 2025 | control of Serato DJ and Serato Studio, CC numbers for CTRL 1–3, new start-up screen | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |
| W13 | 5.01 | Jul 2025 | App Auto Connection and Start-up Screen settings | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |
| W14 | 5.50, 5.51 | Apr 2026 | side-chain compression, exFAT SDXC cards; fixes | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |
| W15 | 5.52 | Jun 2026 | version number only | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |

The first version shipped is not stated by Roland. [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab) recognises stock 3.02 to 5.52 by hash (reported).

### SX and SP-404 versions

| ID | Model | Version | Change | Tag |
|---|---|---|---|---|
| W16 | SX | 1.05 | the display shows `---` until the unit is ready; a fix for cards erased by Mac OS X | documented |
| W17 | SX | 1.06 | some SD card models not recognised | documented |
| W18 | SX | 1.07 | a sample lost when exchanging a WAV pad with an AIFF pad; the file's tag gives build 03712 | documented; the build reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| W19 | SP-404 | 1.04 | exported WAV files had the wrong length | documented |
| W20 | A | 1.08 | a factory build on at least one SP-404A, never published by Roland; no copy is public | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/adr/0003-accept-downgrading-the-sp-404a-from-1.08.md)) |

## Interesting strings

From the MKII 5.52 `SP404MKII_APP1.bin` ([R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3)); curated, not every string. Addresses are
`0x60080000` + file offset, the page's convention ([J3](#J3)); the code reaches many strings at other run-time
addresses ([J6](#J6)). APP0 is encrypted apart from its header and banner ([V3](#V3)). The page's other tables
already use W, so rows here are X.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0x602DEC28 | date, version | 2026/06/12, 8:42, 5.52, bb58d79 | the build date and time, the version and very likely a source-control revision (inferred) ([V7](#V7)) |
| X2 | 0x600A0141 | version | micro T-Kernel Version 2.00.44 | the real-time kernel's banner ([hardware H1](https://wiki.jamtronix.com/sp-404/hardware/index.md#H1)) |
| X3 | 0x602E2791 | credit | We design the future!, This is a sample program., Copyright(C)2007 Roland, Fantom-X Audio Track Expansion | sample texts beside a set of drawing routines' names; very likely left from older Roland display code (inferred) |
| X4 | 0x602DF995 | status | Audio BPM :, Smpl Engine Build :, Detect Mode :, Routing :, PON Level : | very likely labels of an information screen (inferred), among them the sample engine's build ([V7](#V7)) |
| X5 | 0x601CCCEC | updater | Update Menu, PAD 1: BMC, PAD 2: IMX | the update screen's choice of the two processors' programs ([V3](#V3), [B3](#B3)) |
| X6 | 0x601C63DC | loader | FCTRY DATA : COPY, Put FACTORY*.SVD in SDCARD; FCTRY DATA : ERROR, EXEC, FOUND, NONE | the factory-data loader ([B17](#B17)) |
| X7 | 0x60116088 | test mode | TEST MENU  [Ent] | the factory test menu's title ([B17](#B17)); entry not found |
| X8 | 0x601AEFBC | test mode | Press [>]: NEXT, Contrast Check Low, Press [ENTER], LCD Check … CONTROLED VIA MIDI, Press [REMAIN] … %d. TEST SET MODE | test pages: the display check and the MIDI-controlled test ([B17](#B17)) |
| X9 | 0x601D9AEC | test mode | [DEL] MUTE ON/OFF, [REC] ATT  ON/OFF, NOW TEST MODE, RemoveJack: NEXT, MstVol=%3d,SP=%s | an audio test page's keys and prompts ([B17](#B17)) |
| X10 | 0x601E4590 | debug | i.MX ReBoot Menu, ENC:SelectMode, ENT:iMX Reboot, MODE:eFuse, MODE:Debug, MODE:StandAlone | the "Debug iMXReboot" page of the developer debug pages ([X11](#X11)): the encoder picks a boot mode of NXP's own i.MX RT loader, ENTER restarts the main processor in it (Debug is NXP's USB serial downloader, used for recovery), and a report goes to a serial port; how the debug pages are opened is not known ([B17](#B17), [hardware H1](https://wiki.jamtronix.com/sp-404/hardware/index.md#H1)) |
| X11 | 0x602E28A1 | debug | Debug FuruWork1, Debug Edit1 … Debug LCD, Debug LED, Debug 7SEG … Debug TestMode … Debug iMXReboot, Debug WavImport, Debug File List | the names of some 30 developer debug pages (inferred); entry not found |
| X12 | 0x60161DED | debug | SYSEX_SERATO_STUDIO_GOODBYE, SYSEX_SERATO_STUDIO_HELLO_FROM_HIDDEN, SYSEX_SERATO_HELLO | log names of the Serato SysEx handshake ([midi-undocumented U7](https://wiki.jamtronix.com/sp-404/midi-undocumented/index.md#U7)) |

## Boot sequence

| ID | Model | Step or key | What happens | Tag |
|---|---|---|---|---|
| B1 | MKII | reset | the processor's ROM boots the loader from the first 512 KB of NOR (an NXP image header, no secure-boot signature); the loader runs on micro T-Kernel | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| B2 | MKII | one processor pin read before anything else | set: the loader shows its update screen; clear: it jumps to APP1 without checking it. What drives the pin (the SHIFT key, or the BMC) is not settled | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| B3 | MKII | SHIFT held at power-on | the update screen, which asks for confirmation before writing anything | documented |
| B4 | MKII | System setting Start-up Screen = Skip (since 5.01) | some start-up screens are left out; Load Project picks the project loaded | documented |
| B5 | MKII | `startup_1.bmp`, `startup_2.bmp` in a project | a custom opening image | documented |
| B6 | SX and A | MARK held at power-on | shows the version | documented |
| B7 | SX and A | FUNC held at power-on | battery type: alkaline or Ni-MH | documented |
| B8 | SX and A | CANCEL held at power-on | protection off for every sample and pattern (`P.oF`) | documented |
| B9 | SX and A | CANCEL, REMAIN and DEL held at power-on | factory reset (`ini`, then REC): with the factory data folder `FCTRY` on the card the card is refilled; with a formatted card without it, the banks are emptied; with no card, only the settings are reset | documented |
| B10 | SX and A | a key combination, or a file named `FuncTest`, `LineTest` or `ServTest` on the card | factory test pages. The keys are given in the notes only as matrix numbers | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| B11 | SX and A | card at power-on | the application waits up to about 3 s for a card and looks for `sp404sx_up.bin`; it updates only from a card the SP-404 formatted, which it knows by a mark in the card's MBR | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md), [jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/sd.md)) |
| B12 | SP-404 | MARK held while switching on | shows the version (1.01 as `101`) | documented (service notes) |
| B13 | SP-404 | CANCEL held at power-on | data protection off | documented (service notes) |
| B14 | SP-404 | DEL, CANCEL and REMAIN held at power-on, with an initialisation card | `ini`; REC restores the factory data from the card's `FCTRY` folder | documented (service notes) |
| B15 | SP-404 | PITCH, VINYL SIM and HOLD held at power-on, with a test card | test mode, `tSt`: a device check of 11 items (version, CPU ROM and RAM, NOR, NAND, SDRAM, DSP, card, MIDI, audio, demo data), then jack, mic, switch and LED, knob, demo and noise checks, chosen by TAP TEMPO + pads 1–7. **User data is erased** | documented (service notes) |
| B16 | MKII with [DOOM OS](https://github.com/klangfeld-labs/doom-os) | REMAIN + SUB PAD | opens its added screens | reported ([klangfeld-labs/doom-os](https://github.com/klangfeld-labs/doom-os)) |
| B17 | MKII | factory test | APP1 5.52 holds a test menu (`TEST MENU  [Ent]`, `%d. TEST SET MODE`, `AUDIO TEST`, `LED TEST Menu`, `LCD Check`, `NOW TEST MODE`, `CONTROLED VIA MIDI` beside `Press [REMAIN]`), service entries (`ENT:iMX Reboot`, `Debug iMXReboot`, `Debug TestMode`) and a factory-data loader (`FCTRY DATA : COPY`, `EXEC`, `VERIFY`, `FOUND`, `NONE`, `ERROR`; `B:/FCTRY/FACTORY.svd`, `A:/FACTORY*.SVD`, `Put FACTORY*.SVD in SDCARD`). The key combination or file that opens the menu is not traced, and nobody has published one | code (strings) |

## Firmware update

### MKII (Roland's procedure)

| ID | Step | Tag |
|---|---|---|
| U1 | format an SD card on the unit; copy `SP404MKII_APP0.bin` and `SP404MKII_APP1.bin` to its root | documented |
| U2 | hold SHIFT and switch on; confirm with the VALUE knob; wait for the completion message; never switch off during the update | documented |
| U3 | check the version: SHIFT + pad 13, SYSTEM, CTRL 3 fully clockwise | documented |
| U4 | Roland then asks for a SYSTEM DATA factory reset (settings and effects only; samples and patterns kept) | documented |
| U5 | the loader erases only the APP1 area (`0x80000`–`0x3FEFFF`) and writes the file there; it does not read back what it wrote; its own area is never touched, so a bad APP1 can be redone from the card | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| U6 | **files that can brick a unit if on the card**: `SP404MKII_APP1W.bin` (offered as a whole-flash update when no `SP404MKII_APP1.bin` is there; erases the loader too), `SP404MKII_APP0W.bin` (an alternative BMC image), and `SP404MKII_APP1U.bin` and `MIRXRT1060-EVK.bin`, used by factory console commands in APP1 that erase the loader first | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SAFETY.md)) |
| U7 | a program on a computer can write files to the card's root over the USB serial link, so it could place one of U6's files there; no tool is known to do so | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SAFETY.md)); inferred |
| U16 | Roland: a power failure during the update leaves the unit unable to start normally, and it then needs Roland service; Roland gives no owner recovery for that case | documented ([Roland 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)) |
| U8 | the third-party firmwares are made in a browser or by a script from the owner's copy of Roland's 5.52 `SP404MKII_APP1.bin` and installed by U1–U2 ([DOOM OS](https://github.com/klangfeld-labs/doom-os) asks for a FAT32 card: the updater does not read exFAT); Roland's own file restores stock | reported ([klangfeld-labs/doom-os](https://github.com/klangfeld-labs/doom-os), [tracelistener/SP-ETC](https://github.com/tracelistener/SP-ETC), [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab)) |

### SX and A

| ID | Step | Tag |
|---|---|---|
| U9 | copy `sp404sx_up.bin` to the root of a card the SX formatted (2 MB free) | documented |
| U10 | switch on from the adaptor with the card in: the update runs by itself, `UPd` with a blinking dot, about ten seconds, then `Fin` | documented |
| U11 | check with MARK at power-on; delete the file from the card | documented |
| U12 | the card updater runs inside the application, not the bootloader, so an application that fails before it reaches the card check cannot be recovered from the card; the checksum is checked by reading flash back after programming | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| U15 | **caution, SP-404A**: a unit on factory 1.08 loses it for good once 1.07, or any third-party firmware built from 1.07, is installed; nobody has reported running 1.07 on an SP-404A. Check the version with MARK at power-on first | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/adr/0003-accept-downgrading-the-sp-404a-from-1.08.md)); the check documented (U11) |

### SP-404

| ID | Step | Tag |
|---|---|---|
| U13 | copy `DCOAPL.BIN` to the root of a card the SP-404 formatted; switch on: the pads light in turn while the display counts down from 100 to `000` | documented (service notes) |
| U14 | if it fails twice, remake the card; if it still fails, the service notes call for a new main board | documented (service notes) |

## Ghidra quick start

For your own session on your own copy of Roland's 5.52 `SP404MKII_APP1.bin` ([R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sp-404/ghidra-labels.csv) (the reset handler, the vector table and 18 strings, as `0x60080000` + file
offset; all code), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). APP0 is the
BMC's encrypted program and is not a Ghidra target. The loader (NOR `0x60000000`–`0x6007FFFF`) is in no update file.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `SP404MKII_APP1.bin` from Roland's `sp404mk2_sys_v552.zip`, 2,652,672 bytes, SHA-256 in [R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3); no unpacking | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (Thumb-2), compiler spec default, raw binary loader | code (little-endian Thumb code from offset 0) |
| J3 | Memory blocks | the file at `0x60080000` (file offset = address − `0x60080000`); ITCM `0x00000000` (128 KB), DTCM `0x20000000` (128 KB), OCRAM `0x20200000`–`0x202BFFFF`, SDRAM `0x80000000` (64 MB); peripherals from `0x40000000` | code (`0x60080000`); reported (RAM ranges, [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| J4 | Entry points | the vector table at `0x600806EC`: stack `0x202BE008`, reset `0x60080001` (the code at file offset 0, which sets up the system control block: its literals name `0xE000ED0C` and `0xE000ED08`, the AIRCR and VTOR registers); later vectors point into ITCM (`0x47C5`, `0x47D1`) and SDRAM (`0x8003C921` and others) | code |
| J5 | Where to start | the strings in the labels file: the micro T-Kernel banner (task set-up nearby, `inittsk`), the Serato SysEx names, the BMC enable message, the test menu and the update menu; a string's users are found by its address, as J6 says | code |
| J6 | Traps | APP1 is scatter-loaded: code and data are copied at start to ITCM, DTCM, OCRAM and SDRAM (reported, [nickpetty/dm-404](https://github.com/nickpetty/dm-404)), so references in the code use run-time addresses, not `0x6008xxxx`. For the strings from about file offset `0x250000` to the end, about 2,750 of some 3,400 are referenced at run address = file offset + `0x7FFDE540` (in SDRAM): add that range again as an SDRAM block there. Other regions' run addresses were not found; many mid-image strings are reached PC-relative | code (the fit); reported (the scatter table) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which version did the first MKII units ship with, and what changed in versions Roland does not list (1.12, 4.00–4.03)? |
| Q2 | Which SX keys enter its factory test pages? |
| Q3 | How the MKII's BMC is updated from APP0, and whether a damaged APP0 can be redone |
| Q4 | How the MKII's test menu ([B17](#B17)) is entered: a key combination at power-on, a file on the card, or a MIDI message |
| Q5 | Where the console that runs the MKII's factory commands listens |
