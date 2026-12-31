# Squarp Pyramid: boot and firmware

## Firmware images

Squarp publishes every PyraOS as one file, `PyraOs.bin`, on its
[firmware page](https://squarp.net/legacy/pyramid/firmware/). [documented]

| ID | Point | Tag |
|---|---|---|
| F1 | The 4.03 file is the bare program for flash address `0x08010000`: neither packed nor encrypted, with the processor's vector table first | code |
| F2 | It has no header, and no checksum or signature was found in it | code |
| F3 | It doesn't hold the boot loader; that is a separate 64 KB at `0x08000000`, **Boot7 V1.32** (a debug build), which holds the SD updater below (its strings `PyraOs.bin`, `UPLOAD.BIN`, `PYRAOS FOUND`, `ERASE ERROR`, `FLASH ERROR`, `SET VERSION`, `VERSION ERROR`, `ERROR NO SDCARD`, `JUMP ERROR`; what `UPLOAD.BIN` is for was not traced). It is not in any update file; it was read from the running unit over the monitor in our [PyraOS patch](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) | inferred (that it's separate); measured 17 Dec 2026 (the dump) |
| F4 | It is a debug build: checks that fail name their source file, so the program's structure is easy to follow | code |

## Interesting strings

From PyraOS 4.03 ([B1](https://wiki.jamtronix.com/pyramid/sources/index.md#B1)); curated, not every string. Addresses are the CPU's: file offset plus the
load base `0x08010000` ([J2](#J2)). The boot loader's own words are in [F3](#F3).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x08088054 | USB | Pyramid MIDI USB, Squarp Instruments | the USB device's product and maker names ([hardware H6](https://wiki.jamtronix.com/pyramid/hardware/index.md#H6)) |
| W2 | 0x08089010 | version | Hardware: %d, pyraos version: %d@%02d, used memory: | the INFO page's first lines ([menu-map S141](https://wiki.jamtronix.com/pyramid/menu-map/index.md#S141)) |
| W3 | 0x080843B8 | debug | …/Code/pyramid/FreeRTOS8.2.0/portable/MemMang/heap_4.c, …/User_Program/Effects/Arpeggiator.c, …/SdCard/SD_save.c, …/HMI/screen_functions.c | the build's source paths, named by failed checks ([F4](#F4)); the program runs on FreeRTOS 8.2.0 |
| W4 | 0x08084664 | errors | FATAL ERROR, HardFault, MemManage, BusFault, mallocfailed | the crash screen's words for the processor's faults and a failed allocation (inferred) |
| W5 | 0x080851D0 | debug | Led_Loop, Core_Loop, IHM_Loop, Screen_Loop | the names of the four FreeRTOS tasks (inferred) |
| W6 | 0x08083FF8 | test mode | PRESS AND LIGHT 8 MENU PADS, PRESS THE 6 ENCODERS, SLIDE AXIS XY, INCLINE PYRAMID BACK, <MIDI IN >MIDI A, <CV IN >ENV OUT, PLUG PEDAL, PYRAMID FULLY OPERATIONAL | the self-test's prompts, in step order ([B4](#B4), [V1](#V1)–[V8](#V8)) |
| W7 | 0x080850E4 | test mode | TOUCH TO VERIFY..., ERROR PROX THRESHOLD, ERROR TOUCH VALUE, REINIT TOUCHPAD... | touchpad set-up checks and their errors |
| W8 | 0x08084300 | test mode | CALIBRATION, rotate the menu encoder, to calibrate a precise, 1:000V C1 note … 5:000V C5 note, SAVED, please restart pyramid | the CV calibration ([B3](#B3)) |
| W9 | 0x080846E0 | status | 0://PYRA_, 0:/autoload.pyr, /core.pyr, /track%02d.mid, /CC_track%02d.mid, /FX_track%02d.pyr | the card's file names ([file-formats](https://wiki.jamtronix.com/pyramid/file-formats/index.md)) |
| W10 | 0x08084BBC | parameters | Seq_Mode, Track_Bank, … Pyramid_Channel_In, Ignore_CC, … Din_Sync_Type, … CV_in_tuning, CV_out_tuning, … Analog_Sync | the keys of the settings copy in `core.pyr` ([file-formats C1](https://wiki.jamtronix.com/pyramid/file-formats/index.md#C1)) |
| W11 | 0x080856A0 | algorithms | quantizer, arpeggiator, harmonizer, randomizer, equalizer, … swing, delay, scale, note2cc, chance | the track effects (FX) |
| W12 | 0x080882AC | menu | pyramidi, assign note to, transpose note, omni mode, … led brightness, accelerometer, analog in, analog out, ram memory, pyraos version, hardwr version | the SETTINGS pages' lines ([menu-map S71](https://wiki.jamtronix.com/pyramid/menu-map/index.md#S71)–[S147](https://wiki.jamtronix.com/pyramid/menu-map/index.md#S147)) |

## Boot sequence

The boot loader runs first (the update below is its work), then PyraOS. PyraOS checks the panel early on, and a held
control starts one of these instead of the sequencer (`0x0802B5B4`):

| ID | Hold at power-on | What it starts | Tag |
|---|---|---|---|
| B1 | menu encoder | the firmware update, see below | documented |
| B2 | FX | default settings, then a normal start. **Erases the saved settings and the CV calibration at once, without asking**; the track defaults are kept | documented (the defaults); code (`0x080693A4`) |
| B3 | encoder 5 | CV calibration, 1 to 5 V in five steps | documented; code (`0x08060378`) |
| B4 | encoder 1 | **self-test**, from the beginning | code (`0x0805F388`) |
| B5 | encoder 2 | self-test, from the touchpad on | as B4 |
| B6 | encoder 3 | self-test, from the MIDI ports on | as B4 |
| B7 | encoder 4 | self-test, CV, gate and pedal only | as B4 |

SETTINGS > SAVE > RESET SETTINGS runs the same routine as FX at power-on, on one CLICK and with no question, so it erases the
CV calibration as well. [code; emulated]

B4 to B7 are untried.

### The self-test

**Unplug everything else first**: the test puts 5 V on the CV, ENV and gate outputs, and sends Start and Stop. [code]

Each step waits for its action, with no way to skip it or leave except switching off. Nothing in it writes to the SD card or to
the settings. [code]

All rows: code (PyraOS 4.03), unless a row says otherwise.

| ID | Step | What it wants | Starts here with |
|---|---|---|---|
| V1 | pads | press each of the 8 menu pads, then the 27 large ones | encoder 1 |
| V2 | encoders | press all 6, then turn each 16 steps right and 17 left; a step back starts the count again | |
| V3 | touchpad | touch the pad when asked, slide to all four edges, then over the whole surface | encoder 2 |
| V4 | tilt sensor | lean the unit back, then forward; skipped on later hardware | |
| V5 | MIDI | cable MIDI A to MIDI IN, then MIDI B to MIDI IN. It sends Start on A and Stop on B until each comes back | encoder 3 |
| V6 | CV | cable CV OUT, then ENV OUT, to CV IN; it checks 5.0, 2.5 and 0.0 V | encoder 4 |
| V7 | gate | cable GATE OUT to GATE IN | |
| V8 | pedal | plug in a double pedal and press each switch | |

All from code. The test ends on "PYRAMID FULLY OPERATIONAL" and stays there until the unit is switched off.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| P1 | Put `PyraOs.bin`, with that name, on a FAT32 SD card | documented |
| P2 | Switch on while holding the menu encoder and wait a few seconds; the version shows on the start-up screen | documented |
| P3 | PyraOS never opens `PyraOs.bin` itself; the boot loader does, before the app runs (F3). So a unit whose PyraOS doesn't start still takes an update — recovery is a boot-loader job | inferred (from the app); measured 17 Dec 2026 (the updater is in the dumped boot loader) |
| P4 | The boot loader does **not** integrity- or signature-check the app before writing it: a modified app (spliced branches and an appended block, [PyraOS 4.03-M3](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md)) flashed and booted. It does check a version field (`VERSION ERROR`), which our image passed | measured 24 Dec 2026 |
| P5 | **Every update from the card erases the saved settings, the CV calibration among them**: the boot loader always erases flash sectors 4 to 11 (`0x080013D8`), and the settings are in sector 11. That includes putting Squarp's own file back | code |
| P6 | The boot loader works out card addresses in 32 bits, so `PyraOs.bin` must lie wholly below 4 GB on the card ([card faults](https://wiki.jamtronix.com/pyramid/hardware/index.md#card-faults-in-stock-403)) | code |

## Ghidra quick start

For your own session on your own copy of PyraOS 4.03 ([B1](https://wiki.jamtronix.com/pyramid/sources/index.md)); we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/pyramid/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `PyraOs.bin` 4.03 as Squarp publishes it: 567,504 bytes, SHA-256 `d81eb2e7be582c41dd7ede38075c4cb47e3dcc6e9ad085bba9c0273255266472`, neither packed nor encrypted ([F1](#firmware-images)) | code |
| J2 | Language | `ARM:LE:32:Cortex` (STM32F4, Cortex-M4), Ghidra's own Arm support, raw binary, base `0x08010000` | code |
| J3 | Memory blocks | the image at `0x08010000`; the 64 KB boot loader at `0x08000000` is not in the file; the settings sector at `0x080E0000`–`0x080FFFFF`; CCM RAM `0x10000000`, SRAM `0x20000000`, USB at `0x50000000` ([memory map](https://wiki.jamtronix.com/pyramid/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the vector table is the file's first bytes; its reset entry is `0x080222BD` (Thumb). The DIN MIDI parser is vector 55, the USART3 interrupt, at `0x08070348` | code |
| J5 | Where to start | DIN MIDI in `0x08070348`; USB MIDI out of the host `0x0806EF58`; the MIDI send queue `0x08022FF0`; the touchpad sent as CCs `0x08068184`; the settings reader `0x0806940C`, defaults at `0x080693A4` | code |
| J6 | Traps | `0x08020000` looks like a base but is not: the vector table is at `0x08010000`. An update erases sectors 4 to 11, the settings sector included | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Do encoders 1 to 4 start the self-test as the code says? |
