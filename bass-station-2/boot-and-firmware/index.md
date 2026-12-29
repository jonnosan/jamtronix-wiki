# Bass Station II: boot and firmware update

Read from the firmware images; nothing tried on a unit. The **application** is here; a separate **bootloader**
(not contained in the application image, so not read) receives updates and holds the service menu with the pitch and mod wheel
calibration. The analogue calibration is in the application (B5).

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Distribution | Firmware is **not published as a standalone file**. A pre-AFX build is bundled inside Novation's legacy "Librarian & Firmware Updater" desktop app; the AFX builds are served by Novation Components, which downloads the image and streams it to the synth over MIDI SysEx | reported |
| F2 | Builds read | pre-AFX (reports **v1.605**), **v4.14 (673)**, **v4.14.19 (675)**, **v4.15 (696)**. 4.14 and 4.14.19 are near-identical (first difference a few bytes into the vector area, same reset vector); 4.15 is a recompile. Sizes and SHA-256 in [sources.md](https://wiki.jamtronix.com/bass-station-2/sources/index.md) | code; reported |
| F3 | Container | the distribution file is a **stream of SysEx messages**, `F0 00 20 29 00 <type> … F7`, addressed to **bootloader** function ids (not the running OS's `0x33`): `0x71` start (carries a per-build version field), `0x72` data, `0x73` final data (the first 32 bytes of the application: initial SP and reset vector), `0x76` end (ASCII `"Firmware"` + a 32-bit checksum/signature, nibble-packed) | code (from the files) |
| F4 | Packing | each `0x72`/`0x73` message carries **32 image bytes** packed as a continuous **MSB-first 7-bit bitstream** (37 payload bytes = 259 bits; unpacked per message). The decode is validated by the ARM Cortex-M vector table it produces — a default handler address repeated across ~100 aligned slots | code |
| F5 | Image format | a flat ARM Cortex-M image for an application at `0x08003000`; the file's first byte belongs at `0x08003020`. Header at offset `0x110` (version word, ASCII `"Main"`), a second vector table at `0x118` ([hardware.md](https://wiki.jamtronix.com/bass-station-2/hardware/index.md)) | code |

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| B1 | Loader first | A bootloader (outside the application image) runs at reset, checks a battery-backed flag, and either stays in loader mode to receive an update stream or launches the application | inferred (from the flag + the reset handler); code |
| B2 | Launch app | the application's vector table is at `0x08003000` (SP `0x2000C000`, then the reset entry) | code |
| B3 | Power-on service menu | Holding **Save + Patch-Value-Left + Patch-Value-Right at power-on** shows `btl` (bootloader); pressing the right arrow three times reaches `cAL`, a pitch/mod-wheel calibration routine | reported (maker support article) |
| B4 | Service menu not in the app | The application contains no `btl`/`cAL` strings, so B3 is inferred to live in the bootloader. The application reads the wheel calibration from its globals block, and SysEx `04` overwrites it ([midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md)) | code; inferred |
| B5 | Analogue calibration | holding **both LFO waveform buttons at power-on** runs an automatic calibration in the application. **It replaces the stored calibration even if it fails**, and ends only at the power switch. Flash is written only at the end, so switching off before `End` or `Err` shows keeps the old one | code |

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Entry | The **only** path into update mode in the application is a single SysEx, **`F0 00 20 29 00 71 00 33 F7`** (message class `0x71`, gated on length ≥ 9, byte[6] = 0, byte[7] = `0x33`). It sets bit 0 of the battery-backed register BKP_DR1 (after unlocking it via PWR_CR), runs a short transmit-drain delay, then performs an ARM `SYSRESETREQ` (`0x05FA0004` → SCB AIRCR) and spins | code |
| U2 | Then | the reboot hands control to the bootloader, which reads the flag, stays in loader mode and consumes the `0x72`/`0x73`/`0x76` stream (F3). There is no power-on key combo for this in the application | code; inferred |
| U3 | Stream | the update is sent as the SysEx container in F3; the end message carries a 32-bit checksum/signature over the transfer (not identified) | code |
| U4 | Clearing the flag | the application sets the flag but no caller clears it, implying the bootloader clears it after a successful update (so a failed update does not trap the unit) | inferred |

## Custom firmware feasibility

The application image is understood to the point of judging feasibility, and no further (checksums are not solved).
The image format, load base and vector layout are known; the update **checksum/signature in the end message is not
identified** and was not pursued. The bootloader itself was not dumped, so the loader's acceptance checks are
unknown. Building and flashing a modified image is therefore **not established** — it would need the bootloader's
image and its verification logic.

## Ghidra quick start

For your own session on your own copy of v4.14.19, build 675 ([B3](https://wiki.jamtronix.com/bass-station-2/sources/index.md#firmware-builds-read)). The labels file
is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/bass-station-2/ghidra-labels.csv) (8 routines, RAM and flash areas), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The bootloader is not in the file, so
there is nothing to load below `0x08003000`.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the v4.14.19 (675) SysEx stream ([B3](https://wiki.jamtronix.com/bass-station-2/sources/index.md#firmware-builds-read)), decoded: unpack the 32 bytes of each `0x72`/`0x73` message from its MSB-first 7-bit bitstream ([F3](#F3), [F4](#F4)) and join them in order. The single `0x73` block, sent last, holds the first 32 bytes of the application (initial SP and reset vector) | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (Thumb-2, an STM32F1-class Cortex-M), raw binary loader | code |
| J3 | Memory blocks | the decoded data, last 32 bytes excepted, at `0x08003020`; those 32 bytes at `0x08003000`. The application ends at `0x08010A9F`. Add uninitialised blocks for SRAM `0x20000000`–`0x2000BFFF` and for the flash above the application, `0x0801A800`–`0x08024FFF` (calibration, patches, globals, sequences, tuning, greeting, overlays: [hardware.md](https://wiki.jamtronix.com/bass-station-2/hardware/index.md#A7)) | code |
| J4 | Entry points | the live vector table at `0x08003000`: SP `0x2000C000`, reset `0x08003475`; a second vector table at `0x08003138` (reset `0x080034C1`); the version word at `0x08003130`, `"Main"` at `0x08003134` | code |
| J5 | Where to start | the SysEx class dispatcher `0x080047EC` (class 74, the analogue calibration in RAM at `0x20001F6E`); class 75, the calibration write, `0x080068F0`; the globals message `04` at `0x08007BE0`; the power-on analogue calibration `0x0800BEB0` | code |
| J6 | Traps | loaded at `0x08003000` or at the flash base, every code address is `0x3020` or `0x20` off: the file's first byte belongs at `0x08003020`, and its last 32 bytes are the start of the vector table; the version word, the `"Main"` name and the second vector table are at image offsets `0x110`–`0x118`, which is `0x08003130` on | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The bootloader image: the `btl`/`cAL` menu and the end-message checksum — needs a chip or boot dump |
| Q2 | Whether sending the `71` SysEx actually reboots a unit into the loader (recovery is the loader itself) |
| Q3 | Whether `0x73` is sent last so that an interrupted update leaves no valid start (inferred), and what the loader does then |
