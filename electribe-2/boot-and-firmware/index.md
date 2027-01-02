# Korg electribe 2: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Official releases: **2.02** for both the electribe (synth) and the electribe sampler, 21 Jul 2016, installed from the SD card; a synth on 1.18 or older goes through 1.19 first, a sampler on 1.15 or older through its own intermediate version | documented ([synth](https://www.korg.com/us/support/download/software/0/367/2578/), [synth 1.19](https://www.korg.com/us/support/download/software/0/367/3218/), [sampler](https://www.korg.com/us/support/download/software/0/368/2579/)) |
| B2 | `SYSTEM.VSB` = a 0x100-byte header + a 0x200000-byte application: 2.02's file is 2,097,408 bytes | code (checked on the 2.02 bytes); reported too ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| B3 | Hacktribe is a bsdiff patch over the raw sampler 2.02 file, checked by SHA-256 | reported ([Hacktribe how-to](https://github.com/bangcorrupt/hacktribe/wiki/how-to)) |
| B4 | The header selects the model: the running firmware takes only a file whose header names its own model and refuses others as invalid, so the sampler's file with the synth's product tag and model byte written in installs on a synth; one image then serves both models | reported ([bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts), [Hacktribe FAQ](https://github.com/bangcorrupt/hacktribe/wiki/FAQ)) |
| B5 | 2.02's header, field by field: see [the table below](#the-update-file-header) | code |
| B6 | The application (from 0x100) opens with the ARM exception vector table, `18 f0 9f e5` (`ldr pc, [pc, #0x18]`) repeated: **plain little-endian ARM code, not encrypted or compressed** | code (checked on the 2.02 bytes) |
| B7 | `BOOT.VSB` is a backup of the flash's AIS boot script with an update-file header; the AIS holds the secondary boot loader (SBL). The CPU's ROM boot loader loads the SBL into on-chip RAM at `0x80000000`, and the SBL loads the application into DDR at `0xC0000000` | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| B8 | **No signature**: nothing in the header or the trailer has room for one, and patched images install through Korg's own update. The only integrity check found in the file is the trailer's 16-bit word sum | code (the file's layout); reported (patched images install: [Hacktribe how-to](https://github.com/bangcorrupt/hacktribe/wiki/how-to), [KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe)) |

### The update file header

From Korg's 2.02 `SYSTEM.VSB` for the electribe (synth).

All rows: code (checked on the 2.02 bytes), unless a row says otherwise.

| ID | Offset | Bytes in 2.02 | Meaning |
|---|---|---|---|
| FH1 | 0x00 | `KORG SYSTEM FILE` | magic, 16 ASCII bytes |
| FH2 | 0x10 | `E2`, then zeros | product tag; the sampler's file reads `E2S` (reported: [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts)) |
| FH3 | 0x20 | `SYSTEM` | which part of the unit the file updates |
| FH4 | 0x2A | `02 02` | version 2.02 |
| FH5 | 0x2C | `00 01 23` | Korg's 3-byte model ID, the same bytes as the SysEx header after `F0 42 3g` ([midi-documented.md](https://wiki.jamtronix.com/electribe-2/midi-documented/index.md#C3)); the sampler's file has `24` in place of `23` (reported: [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts)) |
| FH6 | 0x34, 0x3C | `00 00 20 00` each | 0x200000 as a little-endian 32-bit word: the application's length (inferred) |
| FH7 | 0x42 to 0xFF | `FF` | blank |
| FH8 | the application's last 16 bytes | `KORG`, `02 02`, zeros, then `7e 24` | trailer: the version again, and a final word that makes the 16-bit little-endian word sum of the whole 0x200000-byte application zero (the sum is code; that the updater checks it is not known) |

## Interesting strings

From the synth's OS 2.02 `SYSTEM.VSB` ([R1](https://wiki.jamtronix.com/electribe-2/sources/index.md#R1)); curated, not every string. Addresses are offsets in
the `SYSTEM.VSB` file, as everywhere in this folder (the application starts at 0x100).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x00000000 | updater | KORG SYSTEM FILE, E2 | the update file's magic and product tag ([FH1](#FH1), [FH2](#FH2)) |
| W2 | 0x0008F799 | loader | /BOOT.VSB | the boot-script backup's file name ([B7](#B7)) |
| W3 | 0x00090E95 | updater | Updating..., Panel Update, PCM Update, … OK. Please Reboot., Update Error., Now Version :, Next Version :, UserData Update | the updater's words; the panel and the PCM data have updates of their own (inferred) ([U1](#U1)) |
| W4 | 0x00090A88 | menu | EXPORT CHAIN AUDIO, CARD FORMAT, FACTORY RESET, SOFTWARE UPDATE, EXPORT CHAIN, … DATA UTILITY | data utility pages ([menu-map S12](https://wiki.jamtronix.com/electribe-2/menu-map/index.md#S12)) |
| W5 | 0x00090D5E | menu | TRIGGER MODE, CLOCK MODE, GLOBAL MIDI CH., MIDI RECEIVE FILTER, … TEMPO LOCK, PTN. CHANGE LOCK, XY CALIBRATION | the global parameters ([menu-map S11](https://wiki.jamtronix.com/electribe-2/menu-map/index.md#S11)) |
| W6 | 0x0008F90D | status | `<Ableton MajorVersion="4" MinorVersion="8.1_226" … Creator="KORG electribe2">` | the template of the Ableton Live set written with an audio export ([file-formats F5](https://wiki.jamtronix.com/electribe-2/file-formats/index.md#F5)) |
| W7 | 0x00091141 | test mode | Test Mode!, Trg Test Mode | the factory test mode's banners ([K4](#K4)) |
| W8 | 0x00091318 | test mode | Switch & LED Check, Lcd Check, Knob Check, Encoder & LED Check, XYPad Check, TriggerPad Check, Battery Check, Power Measurement | the panel checks ([K5](#K5), [menu-map S14](https://wiki.jamtronix.com/electribe-2/menu-map/index.md#S14)) |
| W9 | 0x0009158A | test mode | DSP SDRAM&I/F Check, DDR2SDRAM Check, FlashROM Check, MIDI Loop back Check, … Card Access Check | the board checks ([K5](#K5)) |
| W10 | 0x000914FD | test mode | Diagnostics, Panel:%2d.%03d | the versions page ([K5](#K5)) |
| W11 | 0x0008F052 | debug | AudioInThru (0\|1:off/on), DebugCount, FxIfDump, CvOutTest, MemoryDump Start,End[,L…\|W…\|B…], DspMemDump, DspThru, WatchDog, FxDebug (0:off\|1:on), Help, UART | a debug command shell: 15 commands (table `0xC008F2F8`, parser `0xC0024CC4`), typed as lines ended by a line feed on a serial port (UART0 `0x01C42000` or UART1 `0x01D0C000`), with memory and DSP dumps; no key combination and no password; which port, and whether it is always on, is not known ([Q3](#Q3)) |
| W12 | 0x0008E11C | debug | ././src/sdcard/SDCardDriver.cpp, ././src/task/CentralServiceTask/CsTask.cpp, … UiTask.cpp | the firmware's source file names, left in for error reports (inferred) |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | No power-on key combination is documented by Korg; don't touch the panel while it starts | documented |
| K2 | With BLECH installed, **EXIT held at power-on** boots without the patches | reported ([KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe)) |
| K3 | Others have dual-boot `SYSTEM.VSB` and a USB-boot protocol, mostly tried in simulation | reported ([sk0ll0-dot/Digitribe](https://github.com/sk0ll0-dot/Digitribe)) |
| K4 | **Factory test mode**: keys held while POWER is pressed open Korg's test pages, on stock and patched units alike: PATTERN SET + 1 to 4 (ALL, SHIP, MAIN, PNL), MFX SEND + 1 or 2 (EXT, SERV), MFX HOLD (XY calibration), PATTERN SET + STEP JUMP (XY test), PATTERN SET + MFX SEND (pad pressure). The tests are in the application, not the boot loader | reported ([Hacktribe wiki: Test Mode](https://github.com/bangcorrupt/hacktribe/wiki/Test-Mode), from [a Hacktribe discussion](https://github.com/bangcorrupt/hacktribe/discussions/109)) |
| K5 | The 2.02 application holds the test mode's text: the group names `[ALL]`, `[SHIP]`, `[MAIN]`, `[PNL]`, `[EXT]`, `[SERV]`, `[XY]`, and checks named Switch & LED, Lcd, Knob, Encoder & LED, XYPad, TriggerPad, Battery, Power Measurement, DSP SDRAM&I/F, DDR2SDRAM, FlashROM, MIDI Loop back, Card Access, Sync Loop, Line and Phone Loop Back, and a Diagnostics page with the Main, Boot, PCM, User and Panel versions. Many of these strings carry VT100 cursor codes (`ESC [ row ; col H`), so the test output probably also goes to a serial terminal | code (strings only, no code read); inferred (the terminal) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | DATA UTILITY > SOFTWARE UPDATE runs the update file copied from Korg's site into the card's KORG folder | documented |
| U2 | A failed write can leave the unit unbootable; recovery is by JTAG (OpenOCD), loading code into DDR | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |

### Alternative firmware and tools

From [altstrument's catalogue](https://altstrument.org/devices/korg-electribe-2) (its [data](https://github.com/philmillman/altstrument)), 20 Dec 2026:

| ID | Entry | Type, status | What | Tag |
|---|---|---|---|---|
| AF1 | [BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/blech-gelumpe)) | firmware, active | patch set for sampler 2.02 (a smaller set for the synth): a plugin VM, a Doom port; GELUMPE = patcher, an emulator that boots the real 2.02 ARM code, editors | reported |
| AF2 | [Hacktribe](https://github.com/bangcorrupt/hacktribe) ([wiki](https://github.com/bangcorrupt/hacktribe/wiki), [altstrument](https://altstrument.org/firmware/korg-electribe-2/hacktribe)) | firmware, archived | bsdiff patch to sampler 2.02: sampling, oscillators, FX, extended MIDI and NRPN | reported |
| AF3 | [Freetribe](https://github.com/bangcorrupt/freetribe) ([docs](https://bangcorrupt.github.io/freetribe-docs/), [altstrument](https://altstrument.org/firmware/korg-electribe-2/freetribe)) | firmware, archived | open replacement firmware and API (developer stage) | reported |
| AF4 | [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-remote)) | tool, active | browser remote panel for BLECH units | reported |
| AF5 | [Electribe 2 Pattern Change](https://github.com/gallegherplus/e2-pattern-change) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-pattern-change)) | tool, active | pattern select by bank select + program change | reported |
| AF6 | [e2s-tools](https://github.com/g-battaglia/e2s-tools) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2s-tools)) | tool, active | library + CLI for sampler libraries, patterns, SysEx dumps | reported |
| AF7 | [Electribe Tools](https://github.com/konsumer/electribe_tools) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/electribe-tools)) | tool, dormant | split and rebuild an all-patterns file | reported |
| AF8 | [Elfer](https://github.com/maks/elfer) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/elfer)) | tool, archived | tracker-style pattern editor over USB MIDI | reported |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/electribe-2/ghidra-labels.csv) (20 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the electribe's OS 2.02, `SYSTEM.VSB` ([R1](https://wiki.jamtronix.com/electribe-2/sources/index.md#R1)), without its 0x100-byte header: 0x200000 bytes | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:v5t`, raw binary (the CPU is an ARM926EJ-S) | code |
| J3 | Memory blocks | the application at `0xC0000000` (address = file offset − 0x100 + `0xC0000000`); uninitialised: UART0 `0x01C42000`, UART1 `0x01D0C000` | code |
| J4 | Entry points | the exception vectors `0xC0000000` | code |
| J5 | Where to start | the debug shell: its command table `0xC008F2F8` (a name pointer and a handler pointer each), parser `0xC0024CC4`, line editor `0xC0025098` | code |
| J6 | Traps | addresses elsewhere in this folder are offsets in the file, header included: take off 0x100 and add the base. The load address is reported, not in the file ([B7](#B7)); the command table's pointers agree with it (code) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Can the factory test mode be reached by SysEx, and does any check write to the unit beyond the XY calibration? |
| Q2 | What the header's `00 01` at 0x28 and `02 00` at 0x40 mean, and whether the updater checks the trailer's word sum |
| Q3 | Where the test output goes: a serial port on the board, and which one |
