# ESI: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Operating system | two OTP EPROMs per version, PLCC32, 2 Mbit (256 KB, `0x40000`) each: one MSB, one LSB; no in-system flash and no separate boot ROM; the chips are socketed | 1.04 is named in the ESI-32 manual; 3.00 (©1997) on the version page of the later ESI manual for the ESI-4000 and ESI-2000; an official ESI-32 upgrade to 2.0 was sold boxed; 3.02 for all three models | code (the per-chip dumps; part numbers and date codes from the dump set's chip labels); inferred (socketed, from the per-chip dumps); documented ([ESI-32 manual](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html); [ESI manual](https://www.manualslib.com/manual/1105146/Esi-Esi2000.html?page=82)); reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/); [emu3fs](https://github.com/dagargo/emu3fs)) |

### The versions read

| ID | Version | EPROMs | Reset PC | MagicCode compare (`cmpi.l #0x54E`) | What is new | Tag |
|---|---|---|---|---|---|---|
| E1 | 1.04 | two 27C2001 | `0x47C1E` | `0x4344C` | the Program-Change remote feature is labelled "REMOTE COMMAND", with a different handler from the later "REMOTE LOAD" | code; strings |
| E2 | 2.10 | ESI-32: AMD AM27C020, E-mu IP808 (MSB) and IP807 (LSB), date code EMU95 | `0x4C154` | `0x3D7E6` | "REMOTE LOAD" replaces "REMOTE COMMAND", with a reworked handler; the ESI-32 and ESI-4000 images are byte-identical, and the image is model-agnostic: it holds no per-model banner and no "Unknown Hardware" fallback | code; strings |
| E3 | 3.0 | not recorded | `0x51CEE` | `0x407A6` | a 1997 rewrite: the per-model banners and the "Unknown Hardware" fallback, with the model chosen at run time, and the Effects Ram Test diagnostics item | code; strings |
| E4 | 3.02 | ESI-4000: ST M27C2001, E-mu IP1006 (MSB) and IP1005 (LSB), date code EMU97 | `0x5207E` | `0x40AC0` | AutoTest gains an effects-RAM step; the ESI-4000 image is byte-identical to the ESI-32 3.02 set | code; strings |

The MIDI and SysEx command surface is the same in all four ([midi-undocumented.md](https://wiki.jamtronix.com/esi/midi-undocumented/index.md#cross-version)).
The images read are listed with their hashes in [sources.md](https://wiki.jamtronix.com/esi/sources/index.md#firmware-builds-read).

### Image format

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Interleave | the MSB chip supplies the even bytes and the LSB chip the odd bytes of one `0x80000` (512 KB) big-endian program; joining the two `0x40000` dumps that way reproduces each version's combined image byte for byte | code |
| F2 | Vectors | a 68000 vector table at address 0: the initial stack pointer is `0x00FFFFFE`, the top of a 24-bit map with RAM up to `0xFFFFFF`, and the reset PC lies inside the program window 0 to `0x7FFFF` (each version's in E1–E4), at an ordinary 68000 C prologue | code |
| F3 | No boot ROM | the unit runs straight from the OS EPROM pair; the dump sets hold only the two OS EPROMs for each version | code (vectors; the per-chip dumps) |
| F4 | One binary, two models | at a given version the ESI-32 and ESI-4000 run the same image (2.10 and 3.02 compared). At 3.0 and 3.02 the model is chosen at run time: the 3.02 image holds an "ESi-32" banner at `0x1D37F`, an "ESi-4000" banner at `0x1D39E`, and a "SOFTWARE VERSION ~ Unknown Hardware" fallback at `0x1D3A9`. 2.10 holds neither the "ESi-4000" banner nor the "Unknown Hardware" string: it is one model-agnostic image, with no per-model banner, so it needs no run-time choice to serve both models | code (the per-chip dumps); strings |

## Interesting strings

From OS 3.02 ([R4](https://wiki.jamtronix.com/esi/sources/index.md#firmware-builds-read)); curated, not every string. Addresses are 3.02 CPU addresses,
which are offsets in the joined image (it runs at 0), as everywhere in this folder. The about and credits texts are
20-character display lines; the display's control bytes between them are left out here.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x1D36A | version, date | SOFTWARE VERSION ~ ESi-32; … ESi-4000; … Unknown Hardware; © 1997 E-mu Systems | the version page, one line per model, chosen at run time ([F4](#F4), [B2](#B2)) |
| W2 | 0x1D132 | credit | Bob Bliss, Colin Clark, Danny Gross, Ed Rudnick, John Mirassou, Kevin Monahan, Rob Boyer, Riley Smith, Terrilynn Williams, Steve Spirn, Steve Hoge, Steve Thompson, Tony Dean, Sean Wilhelmsen, Penny Kleinhans, Aime McNamara, Jeff Sumida, Michael LaBauve, Chuck Pagano, Whitney Preston, Paul Grove, Robert Eckert, Peter Elsea, Terry Grame, Kevin Moore, Conrad Praetzel, Everyone at E-mu | the design team listed after the version ([B2](#B2)) |
| W3 | 0x1D3E7 | credit | SOFTWARE, HARDWARE, MECHANICAL, MARKETING, MANAGEMENT, FINANCE, QUALITY | the team's group headings (inferred: shown with the names) |
| W4 | 0x65C00 | version | Version 3.02 | the version text |
| W5 | 0x2FDE6 | menu | REMOTE LOAD | the Program-Change bank load ([E2](#E2)) |
| W6 | 0x40A70 | test mode | Enter MagicCode: | the diagnostics code prompt; the answer is 1358 ([K1](#K1), [G1](#G1)) |
| W7 | 0x4FD2E | test mode | Disk Diagnostics, AutoTest, Sinewave Test, EEprom Tests, Effects Ram Test, Jack DetectionTest, Serial Test, Ram Test, Panel/Kybd Test, Diagnostics | the diagnostics menu's items, stored last first ([G3](#G3)–[G11](#G11)) |
| W8 | 0x42499 | test mode | RAM TEST, Memory LineTests OK, Memory LineTests BAD, CPU RAM TEST, SoundRam Fixed Test, SoundRam Random Test | the RAM test's pages ([G4](#G4)) |
| W9 | 0x43B15 | test mode | Autotest SCSI, Autotest CPU RAM, Autotest SoundRam, Autotest Effects RAM, Autotest Floppy, Autotest PASSED., EEprom test FAILED!!, Autotest aborted!!!! | the AutoTest steps and results ([G10](#G10)) |
| W10 | 0x64104 | debug | Valid monitor commands are: r REG [=value], m[bwla] addr[..addr], c [addr], s [addr], x n, y n, z addr1[..addr2] | the dormant debug monitor's help: registers, memory, continue, step, the H-chip and G-chip registers, sound memory ([midi-undocumented D1](https://wiki.jamtronix.com/esi/midi-undocumented/index.md#D1)) |
| W11 | 0x6959E | status | E-mu    ESi-32  Sampler, E-mu    ESi-4000 Sampler | the two models' name fields, very likely written to their disks (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B0 | at reset the CPU takes its stack and start address from the vector table at the bottom of the EPROM pair and runs the OS directly; there is no boot loader in front of it | code ([F2](#F2), [F3](#F3)) |
| B1 | the OS starts with no disk needed, and shows its version | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| B2 | Master/Global, Special 5 shows the OS version later; the right cursor key then lists the design team | documented |

No key held at power-on is documented or reported.

### Hidden modes

| ID | Mode | How | Tag |
|---|---|---|---|
| K1 | **Diagnostics** | Master/Global, Special (8), then 0, which the menu doesn't list, and the code 1358; a page there sends 1 kHz or 19 kHz test tones from every output | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); the code check and the menu read from OS 3.02, and the same check and menu found in 1.04, 2.10 and 3.0 (code, below) |
| K2 | RAM test | Master/Global, Special 8: fills CPU and sample memory with numbers and reads them back, to be run after fitting SIMMs; clears sample memory | documented |

### The diagnostics module, from OS 3.02

Addresses are for 3.02. The same code check and the same menu are in all four versions (the check's address in each is in [E1–E4](#E1)); the version differences are in G7 and G10.

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G1 | Entry | the Diagnostics item (menu record at `0x69948`, handler `0x40B32`) asks "Enter MagicCode:" (`0x40A82`) with a number entry of 0 to 9999; its callback, entered at `0x40ABC`, compares the answer with `0x54E` (1358) in the `cmpi.l` at `0x40AC0`; a match sets a flag at `0xF875CA` and opens the menu, anything else leaves | code |
| G2 | Asked once | the flag is written nowhere else, so after one right answer the menu opens directly until the unit is switched off | code (only writer); inferred (cleared at start-up) |
| G3 | Panel/Kybd Test | each key and control shown as it is used; ENTER twice leaves | code (menu item); strings (page) |
| G4 | Ram Test | CPU RAM, then fixed and random sound-RAM patterns; reports address-line, data-line and crossed-bit failures and the bad module; **clears sample memory** | code (menu item); strings |
| G5 | Serial Test | MIDI ports with MIDI Out joined to In: passed, failed or no data per port, sub-boards 2 and 3 included | code (menu item); strings |
| G6 | Jack Detection Test | plug a jack into a sub output and watch the change | code (menu item); strings |
| G7 | Effects Ram Test | the effects processor's RAM; a menu item from 3.0 on | code (menu item); strings |
| G8 | EEprom Tests | a submenu: Verify EEprom, Initialize EEprom (EEPROM and system initialisation, after a warning), Init Digital I/O (the S/PDIF board, inferred) | code (menu items); strings |
| G9 | Sinewave Test | 1 kHz (YES) or 19 kHz (NO) on the outputs; **destroys sample memory** | code (menu item); strings |
| G10 | AutoTest | runs SCSI, CPU RAM, sound RAM, effects RAM, floppy and EEPROM tests in turn and reports passed, failed or aborted; the effects-RAM step is in 3.02 only | code (menu item); strings |
| G11 | Disk Diagnostics | a submenu: floppy read-only and write/verify tests with a test floppy and an error log; hard disk select, read-only, read/reassign, write/read/reassign (**destroys the drive's data**), error correction, result, media defects; an HD autotest that may format the drive | code (menu items); strings |
| G12 | Disk Utilities | Create Checksum and Verify Checksum (of the program, inferred) | code (menu items) |

The item names and handler addresses come from a table of 24-byte menu records at `0x69900`–`0x69CC0`, which holds
the documented Special items 1 to 8 too, in their documented order (code). How the hidden item is reached from the
Special menu (the reported key 0) was not traced. "strings" marks a page whose texts sit in the item's code but whose
use was not followed line by line.

The Emulator III's hidden diagnostics use the same code from its Special submodule ([Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md)), so the
ESI's module very probably descends from it and may hold similar trims and disk tests (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | an OS update is a swap or reburn of the two socketed EPROMs: there is no in-system flash and no boot loader, so the pair is the whole program and putting the old pair back undoes a change | code (the per-chip dumps); inferred (socketed; undoing) |
| U2 | upgrade kits and OS chips were sold, among them a PLCC-32 chip offering 3.02 for all three models | reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)) |

## Ghidra quick start

For your own session on your own copy of OS 3.02 ([R4](https://wiki.jamtronix.com/esi/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/esi/ghidra-labels.csv) (7 routines, tables and RAM addresses of the diagnostics module and reset),
loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). 1.04, 2.10 and 3.0 load the
same way; their reset and MagicCode addresses are in [E1–E4](#E1), the rest of the labels are for 3.02 only.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 524,288-byte 3.02 image ([R4](https://wiki.jamtronix.com/esi/sources/index.md#firmware-builds-read)): interleave the two 262,144-byte chip dumps byte by byte, the MSB chip (IP1006) on the even bytes and the LSB chip (IP1005) on the odd ([F1](#F1)); the result must match R4's SHA-256. No container, no compression | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader, big-endian | code |
| J3 | Memory blocks | the image at `0x000000`–`0x07FFFF` (ROM); RAM up to `0xFFFFFF`, at least `0xF80000`–`0xFFFFFF`, which holds the labels' RAM addresses and the SysEx state (device id `0xF85264`, REMOTE LOAD `0xF85279`/`0xF8527C`) ([memory map](https://wiki.jamtronix.com/esi/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the 68000 vector table at 0: initial stack `0x00FFFFFE`, reset PC `0x5207E` (3.02) ([F2](#F2)); there is no boot loader in front of the OS ([F3](#F3)) | code |
| J5 | Where to start | the SysEx dispatch `0x671A0` and the E-mu command parser behind it ([M1–M6](https://wiki.jamtronix.com/esi/midi-undocumented/index.md#M1)); the MIDI dispatch table entry `0x34422` → REMOTE LOAD `0x2FE08`; the diagnostics module: its menu records `0x69900`, the handler `0x40B32`, the MagicCode check `0x40AC0` ([G1](#G1)); the dormant debug monitor, help text `0x64100`, REPL `0x65252`, arming routine `0x63566` ([monitor](https://wiki.jamtronix.com/esi/midi-undocumented/index.md#a-dormant-68000-debug-monitor)) | code |
| J6 | Traps | interleave MSB first (the other order byte-swaps every word); the debug monitor's mailbox at `0x7F000` lies inside the EPROM window, so a disassembler shows it as code space; the monitor's arming routine has no references at all, so auto-analysis leaves the monitor unreached; addresses differ between versions (E1–E4) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What E-mu's "ESI 3.02 Installation Guide" and "ESI Diagnostics Manual" say; both were listed on the [Emulator Archive's ESI page](https://web.archive.org/web/2002/http://www.emulatorarchive.com/Manuals/ManualsESI/manualsesi.html) and were not read |
| Q2 | How the Special menu reaches the hidden Diagnostics record (the key 0 reported); the base of the menu-record table is built at run time, not given as a constant |
| Q3 | The release dates of each OS version |
| Q4 | What the OS reads to pick the model (ESI-32, ESI-2000 or ESI-4000): a jumper, an EEPROM byte or a hardware-ID register; a lead is the code near the 3.02 banner builder (around `0x1d354`) |
