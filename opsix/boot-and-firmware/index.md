# Korg opsix: boot and firmware

From Korg's OS 3.1.2 update file and the code in it. **Nothing here has been tried on a unit**, including the key
combinations.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Distribution | Korg's System Updater fetches a product list, `https://systemupdater.korg.app/ProductVersionInfo.xml`, naming each product's current OS, its CPU module (`cm3` / `cm4`) and the zip's URL. The files are plain public downloads | code (the updater); the list fetched |
| F2 | Update file | a zip of `install.info` (version, a time estimate, an **md5 per file**), `.versioninfo.xml` (product, version, architecture) and `rootfs.tgz` | code |
| F3 | `rootfs.tgz` | an **overlay** unpacked over the installed system, not a whole root file system: the synth program, its data and waveforms, the three panel MCU images with their own md5 list, the USB gadget scripts, kernel modules, `e2fsck` | code |
| F4 | Panel MCU images | Cortex-M images at `0x08000000` (key scanner 18,776 bytes, panel 0 62,280, panel 1 19,568). Panel 0 checks for the ASCII marker `KORG` at its first and last words and halts if either is missing | code |

The synth's **sound-file formats** (`.op6All`, `.op6lib`, `.op6favs`) and the factory sound bundle are in [file-formats.md](https://wiki.jamtronix.com/opsix/file-formats/index.md).

## Interesting strings

From the synth program `Operator6` in OS 3.1.2 ([B2](https://wiki.jamtronix.com/opsix/sources/index.md#B2)); curated, not every string. Addresses are as
Ghidra shows them with its default image base, the file offset + `0x100000`, as in the rest of this folder ([J6](#J6)).
The three panel MCU images ([F4](#F4)) hold no readable text.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x00e2b020 | version, build | 826db8f63b730d18f0e1f7a9bfb7b803fe408d67, 3.1.2, …, 826db8f | the build's source revision hash and version (the build host and user follow), as `--version` prints them (W3) |
| W2 | 0x00eb3870 | credit | KORG Inc. | the maker's name |
| W3 | 0x00e29e30 | loader | Usage : [options] %s [MIDI port(default:omni)] [API port number], --version [hash\|short-hash\|short\|builder-user\|builder-host, --flash-firmware, --no-flash-firmware, --no-reset-mcus | the program's command-line help; `--flash-firmware` forces the MCU reflash ([B3](#B3)) |
| W4 | 0x00e2a010 | loader | CPU ID = %s, Cannot read the CPU ID. Aborting., Kernel verification passed!, Kernel verification failed! | start-up checks of the CPU's ID and the kernel (what is compared was not traced) |
| W5 | 0x00e2a158 | loader | App version %s, Startup Mode %d, MCU %s: status %d, version %s - %s, App started in USB Boot Mode. Restarting Panel MCU 0 and resuming as a normal startup., MCU firmware version check or startup mode request failed. attempting to update. | the MCU query and start-up mode at boot ([B3](#B3), [B4](#B4), [K1](#K1)) |
| W6 | 0x00e31be8 | test mode | Sweep through full range, Return to minimum, Return to center, PITCH WHEEL, MOD WHEEL, AFTERTOUCH, Factory Test, Validation | the calibration page and the titles of Factory Test and Service Validation ([K2](#K2), [K4](#K4), [menu-map S57](https://wiki.jamtronix.com/opsix/menu-map/index.md#S57)) |
| W7 | 0x00e44170 | test mode | Model And Version, ERROR: MCU problem, ERROR: Invalid CPU ID, MIDI Loopback:, … to power off | KIS Test pages ([K3](#K3), [menu-map S58](https://wiki.jamtronix.com/opsix/menu-map/index.md#S58)) |
| W8 | 0x00e36348 | debug | Build Info, Debug Settings\|Test Signal Generator, Test Signal, Diagnostics, Show Controller Values, Turn On All Leds, Version, Average Total CPU Usage, CPU Temperature, Voice Stealing | the four UTILITY pages ([menu-map S51–S54](https://wiki.jamtronix.com/opsix/menu-map/index.md#S51)) |
| W9 | 0x00e30f38, 0x00e35ad0 | menu | A:Mutate B:Rate C:Auto; Speed:, Points: | the cell-grid page and the snake game ([menu-map S55, S56](https://wiki.jamtronix.com/opsix/menu-map/index.md#S55)) |
| W10 | 0x00e2e500 | menu | Factory Reset Completed, Factory Reset | the power-on reset ([K6](#K6)) |
| W11 | 0x00f16fc8, 0x00f1ad60 | version | 3.31.1, 2020-01-27 19:55:54 3bfa9cc97da1… | the version and source ID of the SQLite library built in (inferred from the form of the text) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Linux starts; a start-up script checks and mounts `mmcblk0p3` at `/Korg` and binds `/Korg/Updater` to `/Updater` | code |
| B2 | The USB gadget is built: MIDI and NCM functions, port names from the hostname | code |
| B3 | `Operator6` queries the MCUs: each reports status and version, and **panel 0 reports a start-up mode**. If a version check fails, or `/usr/Korg/firmware/UpdateMCUs` exists, or `--flash-firmware` is given, the MCUs are reflashed from the images in the OS | code (`0x004e8b40`) |
| B4 | The mode decides the start: 0 normal; 1 Factory Test; 2 KIS Test; 3 Service Validation; 4 Factory Reset; 5 OLED Test (the synth program adds no test pages); 6 USB Boot Mode (if the program is running in mode 6, it restarts panel 0 and starts normally) | code |

### Power-on key combinations

Panel 0 scans its key matrix once at power-on and compares the keys held with fixed sets, in this order. A key is
named by its matrix position, `(row << 4) | column` (rows 0–7, five return lines, active low). The
synth program's own table (`0x00e2a9d0`) maps each position to a button: `00` PAGE <, `03` OP SELECT +, `23` WRITE, `24` SHIFT,
`31` SEQUENCER/FAVORITES, `33` REC, `40` DUP., `41`–`43` STEP 1–3. Read from the code, not tried; SHIFT + WRITE agrees with the
manual.

| ID | Keys held (matrix positions) | Mode | Result | Tag |
|---|---|---|---|---|
| K1 | `33` + `40` + `31` (REC + DUP. + SEQUENCER/FAVORITES) | 6 | **USB Boot Mode**: panel 0 first drives a GPIO line high (port F pin 5, by the clock-enable bit it sets), very likely the CM3's USB-boot select | code; the pin's purpose inferred |
| K2 | `33` + `40` + `41` (REC + DUP. + STEP 1) | 1 | **Factory Test**; its calibration page stores new wheel and aftertouch calibration ([menu map](https://wiki.jamtronix.com/opsix/menu-map/index.md), H7) | code; inferred (that it is stored) |
| K3 | `33` + `40` + `42` (REC + DUP. + STEP 2) | 2 | **KIS Test**, a separate four-page test; the only mode that accepts the `03 11` / `07` test SysEx | code |
| K4 | `33` + `40` + `43` (REC + DUP. + STEP 3) | 3 | **Service Validation** | code |
| K5 | `00` + `03` (PAGE < + OP SELECT +) | 5 | **OLED Test**: panel 0 writes the text on the display; the synth program adds no test pages | code |
| K6 | `24` + `23` (SHIFT + WRITE) | 4 | **Factory Reset**, as in the owner's manual: Preset, Global or All, with a question before it acts | documented; code |
| K7 | `24` alone (SHIFT) | 0 | normal start, with a flag set in panel 0 (meaning not read) | code |

Factory Test steps through: entry, all LEDs, switches and LEDs, knobs, rotary encoder, calibration, OLED, pedal, keyboard,
end. Service Validation: entry, MIDI loop-back, all LEDs, switches and LEDs, knobs, rotary encoder, wheels, OLED, pedal,
keyboard, aftertouch, audio. Pages for parts a model lacks are left out [code]. Separately, four **UTILITY** pages
(Diagnostics, Test Signal, Stats, Build Info) open from the home page by holding both PAGE buttons and pressing ALGO
[code]; [menu-map.md](https://wiki.jamtronix.com/opsix/menu-map/index.md) has them all.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Normal path | Korg System Updater over the USB network (TCP 50000/50001, Bonjour); the API has `FileSystemService.StartSystemUpdate(updater_path)`, and the update is staged in `/Updater` (transfer by `WriteFile` inferred) | documented; code |
| U2 | Checks | md5 per file in `install.info`; **no signature** | code |
| U3 | Recovery | **USB Boot Mode** (K1): the CM3's own USB boot, through Korg's USB Boot Utility; the unit appears as a USB storage device holding part of its eMMC | documented; code |
| U4 | MCUs | reflashed by the synth program from the images in the OS (B3) | code |

## Ghidra quick start

For your own session on your own copy of OS 3.1.2 ([B1, B2](https://wiki.jamtronix.com/opsix/sources/index.md#firmware-builds-read)); the labels are for the
synth program `Operator6`. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/opsix/ghidra-labels.csv) (8 routines: the DX7 bank receiver
and its check, the import dialog, and the hidden and test pages), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The panel MCU images ([F4](#F4)) are
separate programs with no labels file yet.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `Operator6` from OS 3.1.2, 19,236,240 bytes ([B2](https://wiki.jamtronix.com/opsix/sources/index.md#firmware-builds-read)): unzip the update file, then unpack `rootfs.tgz`; the program is `Korg/Operator6/Operator6`, an AArch64 ELF (position-independent, stripped), loaded as it is. The panel MCU images ([B3–B5](https://wiki.jamtronix.com/opsix/sources/index.md#firmware-builds-read)) are in `usr/Korg/firmware/` of the same archive | code |
| J2 | Language | `Operator6`: Ghidra's built-in `AARCH64:LE:64:v8A`, compiler spec `default`, ELF loader (chosen by the loader). The panel MCU images: `ARM:LE:32:Cortex`, raw binary loader | code |
| J3 | Memory blocks | `Operator6`: the ELF loader makes the blocks; keep Ghidra's default image base `0x100000` for a position-independent program, which is what this folder's addresses assume. Each panel MCU image: flash at `0x08000000` ([A6](https://wiki.jamtronix.com/opsix/hardware/index.md#A6) for panel 0) | code |
| J4 | Entry points | `Operator6`: the ELF entry, then `main` `0x004e8b40` ([A1](https://wiki.jamtronix.com/opsix/hardware/index.md#A1)). Panel MCU images: the Cortex-M vector table at `0x08000000` | code |
| J5 | Where to start | `main` `0x004e8b40`; the page set-up by start-up mode `0x004f79e0` ([A5](https://wiki.jamtronix.com/opsix/hardware/index.md#A5)); the DX7 bank receiver `0x004f1300`; the two other SysEx handlers `0x00807f20` (main output) and `0x005ead90` (factory test page); the API server set-up `0x00758060`; the switch-to-button table `0x00e2a9d0` ([key combinations](#power-on-key-combinations)) | code |
| J6 | Traps | the addresses are Ghidra's, with its image base `0x100000` added: an ELF tool shows each `0x100000` lower; the program is C++ with no symbols, so class names come from the RTTI type names next to the vtables; the start-up mode and the test pages' entry keys are decided in panel MCU 0, not in `Operator6` | code |

## Open questions

| ID | Question |
|---|---|
| Q2 | What the flag set by K7 (SHIFT held alone) does |
| Q3 | The base system (kernel, device tree, whether an SSH server runs): not in the OS update, only in the USB Boot Utility's image |
| Q4 | The bytes of the Pi ↔ panel SPI transfers and of the key scanner's UART messages |
| Q5 | What the arpeggiator's tag 5 and the sequencer's tag 8 hold ([file formats](https://wiki.jamtronix.com/opsix/file-formats/index.md), C5) |
