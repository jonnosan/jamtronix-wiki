# Behringer BCR32: boot and firmware

## Firmware images

The official application has not been read: no image of it was found as a file, and it reaches a unit only through
Behringer's **Control Tribe** app, which also edits many of the unit's functions (D1 p.23) (documented). It lives in
the GD32F405's internal flash from `0x08010000`, behind a 64 KB boot loader ([hardware.md](https://wiki.jamtronix.com/bcr32/hardware/index.md), M1–M2)
(documented). The version on a unit is shown in the global settings ([menu-map.md](https://wiki.jamtronix.com/bcr32/menu-map/index.md), `settings`, MIDI
CTRL β) (documented).

What was read instead is the maker's own open-source release, [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW): its firmware-update protocol document, its MCU
interface document and the C sources of its bare-metal demo application (version 0.0.1). The demo is a test program
for every peripheral, not the shipping controller and sequencer. Facts below tagged **code** are from those sources,
and name the file; facts from the two documents and the READMEs are **documented**.

### Image format

| ID | Offset in the image | Contents | Tag |
|---|---|---|---|
| F1 | `0x00` (address `0x08010000`) | a pointer to the software information block: the boot loader reads it first | code (demo `Board/startup_bcr32.s`, `Board/bcr32_demo.sct`) |
| F2 | `0x04`, 16 bytes | the software information block: entry address (4 bytes), a validity marker `0x0B0C3204` (4), a 16-bit program checksum, a 16-bit software revision, then four device-information bytes (main and sub version, default mode, device number) | code (demo `Board/startup_bcr32.s`) |
| F3 | after the block | the application's vector table (512-byte aligned) and code. The boot loader calls the entry address, not the reset vector, so the application sets its own vector table base and stack | code (demo `Board/startup_bcr32.s`) |
| F4 | whole file | the update file is the plain linked binary, named `BCR32_FW_V<version>_<date>_<time>.bin`; nothing is added to it at build time | code (demo `tools/update/generate_BCR.bat`); documented (README) |
| F5 | in transfer | the maker's update tool encrypts the image in memory while sending it to the boot loader, so what crosses USB is not the plain file. The method is not published | code (a comment in demo `tools/update/generate_BCR.bat`) |

The demo leaves the checksum and revision fields at zero; whether the boot loader checks the checksum is not stated.
That the official images, and the files Control Tribe sends, are encrypted in the same way is inferred from F5.

## Boot sequence

| ID | At power-on | Result | Tag |
|---|---|---|---|
| B1 | nothing held | the boot loader checks the application's information block and starts it; the unit comes up in the mode chosen by DEVICE MODE (ZQR or CTRL) | documented (D1 p.17; D3) |
| B2 | no valid application in flash (for example after an interrupted update) | the boot loader stays running by itself | documented (D3) |
| B3 | encoders 17, 18, 25 and 26 held | the unit stays in the boot loader, so the official firmware can be installed again. The maker gives this as the recovery for a failed custom firmware installed from official firmware 1.0.5 or later; with an older official firmware it warns that a faulty image may leave the unit unusable | documented (D3) |
| B4 | anything else | no other combination is documented or reported | inferred |

The panel prints a second number, 1–32, above each encoder (D1 p.16) (documented). Encoders 17, 18, 25 and 26 in that
count are the manual's controls 41, 42, 49 and 50: the first two encoders of the third and fourth rows (documented, the
printed numbers; inferred, that the repository counts the same way).

### Hand-over from the application

| ID | Step | Tag |
|---|---|---|
| H1 | The boot loader's own entry is found through the last word of its region, `0x0800FFFC`: it points to a block holding the entry address and the same validity marker `0x0B0C3204`. The application checks that the pointer lies inside the boot loader's 64 KB and that the marker is there before it jumps | code (demo `App/boot_jump.c`) |
| H2 | It stops USB (the host sees the unit disconnect), waits 200 ms, stops its DMA channels, masks and clears every interrupt, stops the SysTick, and calls that entry | code (demo `App/boot_jump.c`); documented (update protocol §4.2) |
| H3 | Flash is not changed by the hand-over: without an update, a reset starts the application again | documented (update protocol §4.2) |
| H4 | The demo hands over on SysEx `77` or when T1, T2, T3 and T4 are held together while it runs (the demo numbers them buttons 18–21). This is the demo's own way out, not a power-on hold | code (demo `App/main.c`, `App/input.h`); documented (demo README, update protocol §4.4) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Official updates are installed over USB by the Control Tribe app | documented (D1 p.23) |
| U2 | An update replaces the application only. The boot loader is never written by it | documented (D3) |
| U3 | The boot loader itself can be updated, but only from application 1.0.5 or later | documented (D2) |
| U4 | Going back to a firmware older than 1.0.5 resets the device settings, whose page has a new format; the CV calibration is kept | documented (D2) |
| U5 | In application mode the unit is USB `1397:12CF` with two MIDI ports; in the boot loader it is `1397:12CE` with one. Both call themselves Behringer BCR-32 | documented (D3) |
| U6 | The demo answers exactly three SysEx commands, each exactly 8 bytes, `F0 00 20 32 7F 64 cmd F7`, with device byte `7F` or the application's own address `00` and model byte `64` or `7F`, on either USB-MIDI port, and replies on the port the request came from: `74` mode query (reply `F0 00 20 32 dd 64 74 mm F7`, `mm` = `00` application or `01` boot loader, `dd` = `00` from the application and `7F` from the boot loader), `00` version query (reply `… 00 64 00 01 00 00` then the running version's three bytes), `77` start the boot loader (no reply; H1–H2). Any other length, maker, device or model byte is ignored; DIN MIDI is not used for them | documented (update protocol §3–4); code (demo `App/sysex.c`) |
| U7 | The maker's update tool needs no key press when the unit runs the demo, and installs custom firmware onto a unit running official firmware 1.0.5 or later. So the official application very probably answers the same mode query and boot loader command; this is not documented for it | inferred |
| U8 | The internal flash can also be reached over SWD with the case open (the debug connector carries SWDIO and SWCLK); whether the official image has read-out protection set is unknown | documented (the connector, D3); inferred |
| U9 | A factory restore from the global settings takes more than a minute; from 1.0.5 on it writes two demo pieces into patterns 1 and 2 | documented (D1 p.17; D2) |
| U10 | The maker's update tool exists for Windows (`update.exe`) and, in the same repository, as a macOS program; both are binaries without source. It finds the unit, sends the mode query, starts the boot loader with `77` when an application runs, transfers the image and restarts the unit. `-force` reinstalls over custom firmware already on the unit | documented (README, demo README; the macOS file's presence) |
| U11 | The host should allow at least 500 ms for a mode-query reply and up to 5 s for the boot loader to appear after `77` | documented (update protocol §5.1) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the official application answer `F0 00 20 32 7F 64 74 F7` and `… 77 F7` as the demo does (U7)? |
| Q2 | What protocol does the boot loader use to receive an image, and how is it encrypted (F5)? The maker documents only how to enter it; its update tools, without source, carry the rest |
| Q3 | Is the official image published as a file anywhere, and is it signed as well as encrypted? |
| Q4 | Does the boot loader check the information block's checksum (F2)? |
| Q5 | Is the flash read-out protection set on shipped units? |
