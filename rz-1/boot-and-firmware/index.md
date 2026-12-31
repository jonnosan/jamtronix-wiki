# Casio RZ-1: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | CPU internal ROM, 4 KB | inside the µPD7811; can't be read directly in 7811 mode. Read out in 2018 by a substitute program ROM that makes the CPU send it out of a port | one | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| V2 | Program mask ROM, 16 KB | beside the CPU, at `4000`; ends with the text "CASIO RZ-1; PLAY SONG=**; TEMPO=***" | one, no version shown | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| V3 | Sound ROMs, 2 × 32 KB | beside the sound chips | one | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/)) |
| V4 | Read here | V1 and V2 as in the MAME `rz1` set, both matching MAME byte for byte; V3 matched too, not read; sizes and hashes in [sources.md](https://wiki.jamtronix.com/rz-1/sources/index.md#firmware-builds-read) | the one program | code |
| A1 | Third-party firmware v1.96, v2.0u | an EPROM (27C128 or 27C256) in place of V2 | v2.0u adds 16 × 1 OLED support to v1.96 | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/)) |
| A2 | Third-party CPU ROM v2.0u | a 27256 holding V1 and a modified V2, for a µPD7810 fitted in place of the µPD7811 | checksum-16 `FA04` given by its author | reported ([R-Massive](https://zine.r-massive.com/casio-rz1-cpu-replacement/)) |

No image is linked here: Casio published none, and the third-party files are reached through their authors' pages.

## Interesting strings

From the program mask ROM ([R2](https://wiki.jamtronix.com/rz-1/sources/index.md#R2)); addresses are the CPU's (the ROM sits at `4000`). The screen texts are
one block from `7C14` ([J6](#J6)). Curated, not every string.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x7C1D | screens | PLAY PTN=**, PLAY SONG=**, RECORD PTN=**, DELETE PTN ** ?, COPY PTN **~**, CHAIN SONG **~** | the play, record and edit screens; `*` marks a field the program fills in |
| W2 | 0x7D3F | screens | SAMPLING, MT SAVE SAMPLE ?, MT LOAD RHYTHM ?, MT VERIFY ERROR | sampling and the cassette (MT) screens |
| W3 | 0x7E50 | banner | CASIO RZ-1 | the start-up screen |
| W4 | 0x7F3F | test | PUSH KEY 01, RAM 1** 2** 3** | the power-on test's key and RAM screens ([K1](#K1)) |
| W5 | 0x7F6D | voices | TOM1 TOM2 TOM3 BASSD RIM SNARE O.H.H. C.H.H. CLAPS RIDE COWBELL CRASH SAMPLE1–4 | the voice names, each followed by `?` in the image |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the line out is muted at power-on by a port bit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| B2 | the unit starts in pattern play with the internal clock | documented |
| B3 | battery-backed memory keeps patterns, songs, tempo, samples, MIDI settings and the play mode | documented |
| B4 | reset at `0000`, in the internal ROM, jumps to `00C0`, the start-up code | code |
| B5 | the interrupt vectors in the internal ROM (`0004` onwards) jump on to `4003`, `4006`, `4009`, `400C` in the program ROM, so the application is in V2 and the internal ROM holds the start-up and the vector table; how much else of the program sits there is not mapped | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **EDIT/RECORD + DELETE + INSERT/AUTO-COMPENSATE + CHAIN/BEAT** held at power-on | a RAM test; the program holds a key test screen `PUSH  KEY 01` and a RAM test screen `RAM 1** 2** 3**` (code); that the three numbers stand for the data RAM and the two sample RAMs is inferred | not stated | keys reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)); screens code; the key test at power-on not traced in code |

The owner's manual gives no power-on keys and no memory-clear procedure. A sample dump whose last bytes have any of
bits 0–4 set makes the RZ-1 reinitialise sample RAM at the next power-on (reported: [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Casio: none; both program parts are mask ROMs | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| U2 | Third-party firmware: desolder V2 and fit a socket, or lift its chip-select pin and piggy-back a socket; then an EPROM with the new program. Back up first: the swap loses the samples and rhythms | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/)) |
| U3 | CPU replacement: a µPD7810 on sockets with MODE0 pulled high, a 27256 for V2 with A14 wired, and a change to the read gate, so the external EPROM serves the 4 KB the 7811 held inside | reported ([R-Massive](https://zine.r-massive.com/casio-rz1-cpu-replacement/)) |

## Ghidra quick start

All rows: code (our reading of the internal ROM and program ROM of the MAME `rz1` set), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | one combined image: the 4 KB internal ROM at `0000`, the gap up to `3FFF` filled with `FF`, the 16 KB program ROM at `4000`–`7FFF`; hashes of the two ROMs in [sources.md](https://wiki.jamtronix.com/rz-1/sources/index.md#firmware-builds-read) |
| J2 | Language | `upd78:LE:16:default`, from the UPD78XX module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare); stock Ghidra has no µPD78xx language, so the module has to be installed as an extension first |
| J3 | Memory blocks | ROM `0000`–`0FFF` and `4000`–`7FFF`; data RAM `2000`–`3FFF`; the percussion generators and keys `8000`–`9FFF`, sample RAM `A000`–`DFFF`, LEDs `E000`–`E001` (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)); the CPU's on-chip RAM at the top of memory, where `FF64` lies (inferred) |
| J4 | Entry points | reset `0000` (a jump to `00C0`); the vector slots from `0004`, each a jump into the program ROM (`4003`, `4006`, `4009`, `400C`); seeding these gave about 200 functions, a quarter of the bytes as code |
| J5 | Where to start | the MIDI input routine at `6E03` (real-time messages and SysEx); the screen texts at `7C14`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rz-1/ghidra-labels.csv) |
| J6 | Traps | the screen texts are one block at `7C14` read by offset, so a single text such as `PUSH  KEY 01` has no reference of its own; the decompiler shows on-chip RAM and registers as a page set by the V register, so name them by page and offset; the ports, the percussion generators and the bytes a routine sends should be checked against the image's bytes and [MAME's map](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) before they are trusted (inferred); the internal ROM can't be read from a 7811 in its own mode ([V1](#V1)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Casio made more than one program |
| Q2 | Whether the RAM test erases memory, and how to leave it; which code checks the four keys at power-on |
| Q3 | How much of the program the 4 KB internal ROM holds beyond start-up and the vector table |
