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

## Open questions

| ID | Question |
|---|---|
| Q2 | What the flag set by K7 (SHIFT held alone) does |
| Q3 | The base system (kernel, device tree, whether an SSH server runs): not in the OS update, only in the USB Boot Utility's image |
| Q4 | The Pi ↔ panel protocol, and which controller is on which UART or SPI bus |
| Q5 | The body types of `.op6lib` and `.op6favs`, and the arpeggiator's unknown field |
