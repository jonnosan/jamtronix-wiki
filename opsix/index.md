# Korg opsix

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg (2020) |
| I2 | Model(s) covered | the original opsix (37 keys). The opsix SE, mk II and module run a separate OS file from the same code base, so much of this probably applies to them too [inferred] |
| I3 | Firmware studied | **OS 3.1.2**, Korg's own update file. Its synth program (`Operator6`, AArch64) was read in Ghidra, and the three panel microcontroller images it carries were decompiled. Addresses in this folder are for that build: `Operator6` addresses as Ghidra shows them, MCU addresses at runtime (flash at `0x08000000`) |
| I4 | Units examined | **none yet**. Everything here is from Korg's files and documents, read off line. **Nothing below has been tried on a unit** |
| I5 | Findings as of | 17 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's manual chart and Korg's two Property Exchange files | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the SysEx handlers read from the code (one undocumented factory-test message); **an undocumented network API over the USB port**, its whole schema rebuilt from the program | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | platform (Raspberry Pi Compute Module 3, Linux), eMMC partitions, the USB gadget, the three STM32F0 panel MCUs; no schematic | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | update file format, the start-up modes and the **power-on key combinations** (by button), USB Boot Mode, the sound-file container | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the sound-file containers | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the pages, dialogs and factory reset, with the hidden pages and the buttons for the service modes; from the manual and the code; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

1. **The opsix is a Linux computer**: a Raspberry Pi Compute Module 3 running Linux 4.14, with the whole synth in
   one program, `Operator6` [documented: the updater manuals; code].
2. **Its USB port is a network link as well as USB-MIDI** (CDC NCM by default, RNDIS selectable), and Korg's own
   updater and librarian control the synth over it, not over MIDI [documented; code].
3. **An undocumented API on TCP 50000**: Protocol Buffers RPC over ZeroMQ (the [rpcz](https://github.com/thesamet/rpcz) library), bound on every
   interface, with an event publisher on TCP 50001 and Bonjour type `_korg-synth._tcp` [code].
4. **The schema is compiled into the program and can be rebuilt exactly**: 216 `.proto` files, nine services.
   Among them: **get and set any parameter by object path** (not just the 22 with CCs), note on/off and raw MIDI,
   file read/write, sound-library browse/import/export, undo, randomise [code: the files rebuild with every
   import and field resolving].
5. **No authentication is visible**: no request carries a session or client token; `ClientService.Add` only
   counts clients [code].
6. **Documented SysEx** is MIDI-CI (Discovery, Property Exchange), the universal messages and reception of a **DX7
   32-voice bank dump**; the code has one more handler, a **factory-test SysEx** live only while a test page is up
   [documented; code].
7. **Power-on key combinations** are decided by panel microcontroller 0: REC + DUP. with SEQUENCER/FAVORITES gives USB Boot
   Mode, with STEP 1, 2 or 3 a service test; PAGE < with OP SELECT + gives an OLED test; SHIFT + WRITE is the documented
   factory reset [code; documented (factory reset)].
8. **Hidden pages**: four UTILITY pages (Diagnostics, Test Signal, Stats, Build Info), a Life page and a Snake game; see
   [menu-map.md](menu-map.md) for the buttons [code].
9. **Sound files decode with the same schema**: the factory file is a container holding 500 programs as full
   parameter trees [code: decoded].
10. **Updates carry md5s and no signature** [code].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Korg opsix: documented MIDI implementation

What Korg documents, restated in our own words. The last section says where the OS 3.1.2 code adds to it. No
unit has been tried.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | opsix / opsix SE / opsix module Owner's Manual, E6 (2023–24) | the MIDI chart, CCs, program change, sync settings |
| D2 | opsix Property Exchange MIDI Implementation, v1.0 (9 Sep 2025) | MIDI-CI messages, identity bytes |
| D3 | opsix Property Exchange Resource List, v1.0 (9 Sep 2025) | the Property Exchange resources |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Channels | one Global Channel (1–16) for notes, bend, pressure and CCs | documented |
| C2 | Ports | 5-pin DIN IN and OUT (no THRU); USB-B, class-compliant USB-MIDI | documented |
| C3 | MIDI-CI identity | manufacturer `42 00 00`, family `61 01` (LSB first), model `01 00` (opsix and opsix native), `1D 00` (mk II), `09 00` (SE), `14 00` (module) | documented |
| C4 | MIDI-CI version | message format `01` (v1.1); MUIDs are 28-bit random numbers, LSB first | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note on/off | notes 0–127; on-velocity 1–127; off-velocity sent 1–64, received 0–127 but clipped at 64 | D1 | documented |
| M2 | Channel pressure | sent and received; poly pressure received (only the SE sends it) | D1 | documented |
| M3 | Pitch bend | sent and received, switchable | D1 | documented |
| M4 | Program change | 0–99 with bank select (CC 0/32): 500 program slots | D1 | documented |

### Control changes

| ID | CC | Function | Tag |
|---|---|---|---|
| CC1 | 0 / 32 | bank select MSB / LSB | documented |
| CC2 | 1 | modulation | documented |
| CC3 | 5 / 65 | glide time / glide mode (0 off, 64 legato, 127 on) | documented |
| CC4 | 7 / 10 / 11 | volume / pan / expression (received only) | documented |
| CC5 | 64 / 66 / 67 | damper / sostenuto (rx) / soft (rx) | documented |
| CC6 | 70 | algorithm | documented |
| CC7 | 71 / 74 | filter resonance / cutoff | documented |
| CC8 | 73 / 79 | attack / decay-release macro | documented |
| CC9 | 81 / 82 / 83 | effect 1 / 2 / 3 depth | documented |
| CC10 | 102–107 | operator 1–6 level | documented |
| CC11 | 108–113 | operator 1–6 ratio | documented |
| CC12 | 120 / 121 | all sound off / reset all controllers (rx) | documented |
| CC13 | 1–119 | usable as Virtual Patch sources; sendable from the motion sequencer | documented |

### System messages

| ID | Message | Function | Tag |
|---|---|---|---|
| Y1 | Clock, Start, Stop | sent and received; Clock setting Off / Intern / Extern / Auto (Auto falls back to internal after 500 ms without clock) | documented |
| Y2 | Song Position Pointer | neither sent nor received | documented |
| Y3 | Universal: Device Inquiry, Master Volume, Master Fine and Coarse Tune | received | documented |
| Y4 | DX7 32-voice bank dump | received: `F0 43 0n 09 …`, exactly 4,104 bytes with a valid checksum. The display asks before 32 programs are overwritten; it can't be confirmed over MIDI. Single-voice dumps are refused | documented; code (header, length) |

### MIDI-CI and Property Exchange

| ID | Message | Sub-ID 2 | Direction | Tag |
|---|---|---|---|---|
| X1 | Discovery / reply | `70` / `71` | both | documented |
| X2 | PE Capabilities inquiry / reply | `30` / `31` | rx / tx | documented |
| X3 | Get Property Data / reply | `34` / `35` | rx / tx | documented |
| X4 | Subscription / reply | `38` / `39` | rx / tx | documented |
| X5 | Invalidate MUID | `7E` | both | documented |

| ID | Resource | Content | Tag |
|---|---|---|---|
| R1 | DeviceInfo | maker, family, model and version (as text and as bytes) | documented |
| R2 | ChannelList | the global channel and current program; subscription sent when channel, program or name changes | documented |
| R3 | ProgramList | the 500 program names with bank and number; subscription sent when a program is saved | documented |
| R4 | X-ParameterList | the 22 CC-mapped parameters (operator levels and ratios, attack, decay, cutoff, resonance, algorithm, three effect depths, glide mode and time) with their CC and default; read-only | documented |
| R5 | X-ProgramEdit | the same 22 parameters' current values, with display text and unit; read-only | documented |

## Where the unit differs from the documents

Nothing has been measured on a unit. From the OS 3.1.2 code:

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | Master Volume | accepted only as exactly 8 bytes, `F0 7F <device or 7F> 04 01 ll mm F7`; the 14-bit value is squared to give the gain ((v/16383)²) | code (`0x00807f20`) |
| W2 | Other SysEx | apart from MIDI-CI and the universals, two handlers take SysEx: a DX7 32-voice bank dump (Y4) and the factory-test message ([midi-undocumented.md](midi-undocumented.md)) | documented; code (`0x004f1300`) |
| W3 | Editing | Property Exchange is read-only (`canSet: none`) and covers 22 parameters; the program editor and librarian use a separate network API instead ([midi-undocumented.md](midi-undocumented.md)) | documented; code |


# Korg opsix: undocumented MIDI (and the network API)

Everything OS 3.1.2 accepts that no Korg document describes. The largest part is not MIDI at all: the USB port is
also a network link, and the synth serves a full remote-control API on it. **Nothing here has been tried on a
unit.**

## Summary

- **A network API on TCP 50000** carries everything Korg's System Updater and Sound Librarian do: Protocol Buffers
  RPC over ZeroMQ, with an event publisher on 50001 [code].
- **Its schema is in the program** as compiled-in descriptors, so it rebuilds exactly: 216 `.proto` files in package
  `KorgProtocolMessage` (plus [rpcz](https://github.com/thesamet/rpcz)'s own header) [code].
- **Any parameter by name**: `ObjectService.GetValue` / `SetValue` take an object path such as
  `|Current Performance|Object|Tracks|0|Object|Program|Patches|0|Object|Voice|Oscillator|OPE1|Output Level`.
  Over MIDI only 22 parameters are reachable [code; inferred].
- **Notes and raw MIDI** can be sent through the API (`EventService`) [code].
- **No authentication** is visible [code].
- **One undocumented SysEx family**, a factory-test message accepted only while the factory test page is up [code].

## Messages

### Network services

The server binds the rpcz request/reply socket on `tcp://*:50000` (every interface, so the USB network too) and a
ZeroMQ PUB socket on `tcp://*:50001`. The port is the program's second argument; 50000 is the default [code:
`main` at `0x004e8b40`, server at `0x00758060`]. Bonjour advertises the service as `_korg-synth._tcp` [code:
`0x0098a050`].

| ID | Service | Methods | Notable methods | Tag |
|---|---|---|---|---|
| N1 | `ClientService` | 7 | IdentifyServer (API name and version, product, model, version, unique system id, architecture), Add, Remove, SetDateTime, Ping, Quit, Checkpoint | code |
| N2 | `EventService` | 3 | NoteOn, NoteOff, RawMidiMessage | code |
| N3 | `ObjectService` | 36 | GetValue, SetValue, SetValueByRelativeSteps, GetChildObject, GetNumChildren, GetParameterDescriptor, Read/WriteToFile, Read/WriteToBuffer, WriteToDatabase, DebugString, GetModulatedValuesAndSources | code |
| N4 | `ParameterDescriptorService` | 12 | value ↔ text, valid values, clip, storage conversion | code |
| N5 | `FileSystemService` | 14 | GetFileList, ReadFile, WriteFile, DeleteFile, StartSystemUpdate, Get/SetCalibrationData, free space | code |
| N6 | `SoundLibraryService` | 45 | views, search and sort, import and export, tags, delete, duplicate | code |
| N7 | `UndoService` | 7 | undo, redo, transactions | code |
| N8 | `LicenseManagerService` | 15 | feature authorisation with its own challenge | code |
| N9 | `ProductService` (`KorgProtocolMessage.Operator6`) | 10 | SetFilterType, SetEffectType, virtual patch and motion destinations, Randomize | code |

| ID | Item | Value | Tag |
|---|---|---|---|
| N10 | Request framing | an `rpcz.rpc_request_header` {event_id, deadline, service, method} then the request message; the reply has a status (`OK`, `APPLICATION_ERROR`, `NO_SUCH_SERVICE`, `NO_SUCH_METHOD`, `INVALID_MESSAGE` …) | code |
| N11 | Object addressing | `ObjectPath` is either a numeric id (from `GetID`) or a path string; values are a tagged union (null, int, int64, float, string, uuid) | code |
| N12 | Paths | 102 paths are spelt out in the program (performance, tracks, program, patches, voice, oscillator `OPE1`–`OPE6`, filter, sequencer, effects, `Main Output\|Volume`, meters); the rest are reached by walking `GetChildObject` | code |
| N13 | Clients | `ClientService.Add` increments a client count and returns the next 16-bit id; a product hook could refuse and by default accepts; no other request carries a client id | code (`0x00920030`); whether the opsix keeps the default hook: inferred |

Calls that change stored state or the system (StartSystemUpdate, SetCalibrationData, WriteFile, DeleteFile,
RebuildDatabase, the LicenseManager writers, Quit) are best left alone until the read-only calls have been tried.

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 42 22 <21-bit value in 3 bytes> 06 … F7` | factory test: the 21-bit value must equal a product code the program asks for at run time; handled only while the factory test page is up | code (`0x005ead90`) |
| X2 | `F0 xx xx xx 03 11 <2 bytes> …` (bytes 1–3 not checked) | factory test, only in start-up mode 2 | code |
| X3 | `F0 xx xx xx 07 <4 bytes> …` (bytes 1–3 not checked) | factory test, only in start-up mode 2 | code |

What X1–X3 do inside the test page has not been read.

## How it was found

- Korg's System Updater manual says the updater talks to the opsix over a USB network on TCP 50000/50001 with
  Bonjour [documented]. The updater and the librarian (macOS builds, unpacked, not installed) both contain
  `KorgProtocolMessage` types and `_korg-synth._tcp` [code].
- Every protoc-generated C++ file keeps its `.proto` as a serialized `FileDescriptorProto`. Each begins with field 1,
  the file name ending in `.proto`; from there the wire format can be walked until a field that cannot belong to a
  `FileDescriptorProto`, and the slice parsed. All 216 files from `Operator6` load into one descriptor pool with
  every import and every field type resolving, which a wrong slice would not survive. Anyone with the OS file can
  repeat this with the [protobuf](https://github.com/protocolbuffers/protobuf) library; the rebuilt files are not
  published here because they are Korg's interface definitions.
- In Ghidra (AArch64): `main` gives the default port 50000; the server set-up gives the PUB socket (type 1) on
  port+1 with linger 0 and IPv6 on, then the service objects and the request socket. The program is stripped, but
  C++ type names survive in its RTTI, so methods were found through their typeinfo: a lambda's typeinfo leads to its
  `std::function` manager, which leads to the method that created it (this is how both `HandleSysExMessage` methods
  were found), and a class's vtable lists its virtual methods in declaration order (this is how
  `ClientServiceImpl` was read).

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the API answer from a Linux host (`cdc_ncm`), and how does `usb0` get its address (the opsix asks for DHCP)? |
| Q2 | Whether the opsix's product class keeps the default client-accept hook (N13) |
| Q3 | What X1–X3 do inside the factory test |
| Q4 | What the 50001 publisher sends, and when |


# Korg opsix: hardware

No schematic or service manual was available. Everything here comes from Korg's update files and manuals.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main processor | Raspberry Pi Compute Module 3 (Broadcom BCM2837, 64-bit ARM); Korg's updater lists the opsix as `cm3`, and the recovery tool installs a "BCM2710 Boot" driver | documented; code |
| H2 | Operating system | Linux 4.14 (kernel modules 4.14.112), built with Yocto/poky | code |
| H3 | Synth program | `/Korg/Operator6/Operator6`, C++, AArch64, stripped (19,236,240 bytes in OS 3.1.2). Korg's names: product **Operator6**, framework **Inspiration**, platform **Spark** | code |
| H4 | Storage | eMMC: `mmcblk0p1` boot (`config.txt`), `p2` root file system, `p3` mounted at `/Korg` (sounds, settings, the update staging folder `/Korg/Updater`, also mounted at `/Updater`) | code (start-up script) |
| H5 | Panel controllers | three STM32F0 microcontrollers: a key scanner and two panel boards | code; part family inferred (below) |
| H6 | USB | device port: composite gadget, vendor `0x0944` (KORG Inc.), product `0x0F0A` "opsix", serial number = the CPU's OTP serial; functions USB-MIDI (one in, one out) and a network (NCM by default, RNDIS selectable in GLOBAL → SYS → USB Network) | code (gadget scripts); documented (the setting) |
| H7 | Network | `usb0` asks for an address by DHCP; host-side MAC `00:<4 bytes of the CPU serial>:01`, so stable across boots; Bonjour via avahi | code |
| H8 | Panel switches and LEDs | the program creates 63 switch objects and 56 of a second kind (LEDs, inferred) | code (`0x004ecb80`) |

## Chips

| ID | Part | Role | Address / bus | Tag |
|---|---|---|---|---|
| C1 | BCM2837 (Compute Module 3) | everything: synth engine, UI, USB, storage | — | documented; code |
| C2 | STM32F0, 64 KB flash / 8 KB RAM class | **panel 0**: scans a key matrix, decides the start-up mode (see [boot-and-firmware.md](boot-and-firmware.md)); uses TIM1/3/15/16/17, DMA | flash `0x08000000`, RAM `0x20000000`–`0x20002000` | code; part family inferred from the peripheral map (GPIO at `0x48000000`, TIM14–17) |
| C3 | STM32F0 class | **panel 1** (same peripheral set as panel 0) | as C2 | code; inferred |
| C4 | STM32F0 class | **key scanner**: USART1, ADC, IWDG, TIM14 | as C2 | code; inferred |

The program reaches the hardware through two UARTs (`/dev/ttyAMA0`, `/dev/ttyS0`), SPI (`/dev/spidev0.*`), GPIO,
`/dev/mem` and ALSA, with a messaging layer named `korgPiBoard::messaging` for the panels [code]. Which controller
sits on which bus has not been mapped.

## Memory map

The Pi side is ordinary Linux user space; the useful map is of the program and the panel controllers.

| ID | Range or address | Contents | Tag |
|---|---|---|---|
| A1 | `0x004e8b40` | `Operator6` `main`: options `--version`, `--flash-firmware`, `--no-flash-firmware`, `--no-reset-mcus`; arguments MIDI port and API port (default 50000) | code |
| A2 | `0x00758060` | the API server set-up | code |
| A3 | `0x0098a050` | Bonjour registration | code |
| A4 | `0x00807f20` / `0x005ead90` | the two SysEx handlers (main output; factory test page) | code |
| A5 | `0x004f79e0` | page set-up by start-up mode | code |
| A6 | `0x08000000`–`0x0800f347` | panel 0 flash image (62,280 bytes), vector table first | code |
| A7 | `0x0800f314` → `0x20000000`–`0x20000030` | panel 0 initialised data, copied at reset | code |
| A8 | `0x0800acc4` | panel 0 power-on key sets | code |

Program addresses are as Ghidra shows them for the OS 3.1.2 `Operator6` (its default image base); MCU addresses
are runtime addresses.

## Sources

No schematic or service manual. The update file and the two Korg manuals in [sources.md](sources.md).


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

The synth's **sound-file formats** (`.op6All`, `.op6lib`, `.op6favs`) and the factory sound bundle are in [file-formats.md](file-formats.md).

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
| K2 | `33` + `40` + `41` (REC + DUP. + STEP 1) | 1 | **Factory Test** | code |
| K3 | `33` + `40` + `42` (REC + DUP. + STEP 2) | 2 | **KIS Test**, a separate four-page test; the only mode that accepts the `03 11` / `07` test SysEx | code |
| K4 | `33` + `40` + `43` (REC + DUP. + STEP 3) | 3 | **Service Validation** | code |
| K5 | `00` + `03` (PAGE < + OP SELECT +) | 5 | **OLED Test**: panel 0 writes the text on the display; the synth program adds no test pages | code |
| K6 | `24` + `23` (SHIFT + WRITE) | 4 | **Factory Reset**, as in the owner's manual: Preset, Global or All, with a question before it acts | documented; code |
| K7 | `24` alone (SHIFT) | 0 | normal start, with a flag set in panel 0 (meaning not read) | code |

Factory Test steps through: entry, all LEDs, switches and LEDs, knobs, rotary encoder, calibration, OLED, pedal, keyboard,
end. Service Validation: entry, MIDI loop-back, all LEDs, switches and LEDs, knobs, rotary encoder, wheels, OLED, pedal,
keyboard, aftertouch, audio. Pages for parts a model lacks are left out [code]. Separately, four **UTILITY** pages
(Diagnostics, Test Signal, Stats, Build Info) open from the home page by holding both PAGE buttons and pressing ALGO
[code]; [menu-map.md](menu-map.md) has them all.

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


# Korg opsix: file and filesystem formats

What the opsix stores for the user, read from Korg's OS 3.1.2 update file and the code in it; **nothing here has
been tried on a unit**. The OS image format and the update path are in
[boot-and-firmware.md](boot-and-firmware.md); the network API that moves files and sounds over USB is in
[midi-undocumented.md](midi-undocumented.md). Below is the stored data itself.

## Storage

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| M1 | eMMC partition `mmcblk0p3`, mounted at `/Korg` | the synth program and its data, the waveforms, user sounds, the Updater staging area | the OS; the network API's file and sound-library calls (midi-undocumented.md) |
| M2 | eMMC (other partitions) | the Linux base system (kernel, root) | not in the OS update; only the USB Boot Utility image (boot-and-firmware.md, U3) |

The opsix runs Linux, so sounds are ordinary files in the filesystem rather than records in a fixed memory map.
Their container format is below.

## Formats

| ID | File | Layout | Tag |
|---|---|---|---|
| C1 | `.op6All`, `.op6lib`, `.op6favs` | ASCII `Korg`, a little-endian u32 header length, a protobuf header naming the extension, a u32 body length equal to the rest of the file, then a protobuf body | code (the length checks in all three files read) |
| C2 | the factory sound set | a `SoundListBundle`: product code `x18101`, a sound list, and 500 items of `ObjectInfo` (name, category, author, dates, product version) plus a full `Performance` (every parameter). It decodes with the rebuilt schema, apart from one 2-byte field per program in the arpeggiator settings | code (decoded) |

The `.op6All` body is the whole sound set; the `.op6lib` and `.op6favs` body message types, and the one
undecoded 2-byte arpeggiator field per program, are open ([boot-and-firmware.md](boot-and-firmware.md), Q5).


# Korg opsix: menu map

How to get to every page of the opsix, opsix SE and opsix module. The pages, their order and what they set come from the
Owner's Manual (edition E6) and were checked against the code of **OS 3.1.2**, which also gave the hidden pages. No row
has been seen on a unit. The map is complete for the home page, the twelve page groups, the dialogs and the factory
reset. The buttons for the service modes were read from the code; their pages are listed only briefly. The opsix mk II and
opsix native are not covered.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route opsix STATE` prints a
route.

## Panel

Button names are written with both labels, the upper first. Nothing on the panel has a remote message of its own; the
Remote column gives the MIDI message with the same effect, where there is one.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROGRAM | knob: opens the program list and moves through it; changes the character or the program number on the Write pages, and **the selected setting on the GLOBAL pages** | none | documented; code (GLOBAL) |
| C2 | PAGE < / PAGE > | previous / next page of the group; they act when the page guide shows in the display. The pages go round, except in GLOBAL, where they stop at the ends | none | documented (that they change page); code (going round, the stops) |
| C3 | OP SELECT − / NO and OP SELECT + / YES | on the operator pages: choose operator 1–6, going round; both together: operator 1. In lists and questions: NO and YES (they blink while a question waits) | none | documented; code (going round) |
| C4 | ALGO | (the house symbol) the home page. **On the home page: All Sound Off** | `B0 78 00` on channel 1 has much the same effect; the page: none | documented; code |
| C5 | ANALYZER | spectrum, then oscilloscope, then the page you came from | none | documented; code |
| C6 | DATA ENTRY A–F | the six parameters on the display, in two rows of three: A B C over D E F; with SHIFT, fine steps | none | documented |
| C7 | MODE/ARP, PITCH/SEQ, LEVEL/EG/VOICE, MOD/V.PATCH, FILTER/MISC, EFFECT/GLOBAL | the page groups: the upper name alone, the lower name with SHIFT. Pressed again, the next page of the group | none | documented (the groups); code (pressed again) |
| C8 | DICE | (the dice symbol, INITIALIZE below it) randomise; with SHIFT, initialise | none | documented |
| C9 | WRITE/RECALL | save; with SHIFT, go back to the saved program. WRITE acts when you let go | none | documented; code (on release) |
| C10 | SHIFT | the second function of a control, and shows the values on the page for a while. **Double-click locks it**; one more press unlocks it | none | documented |
| C11 | RATIO OP 1–6 | operator ratio; with SHIFT, operator mode. The LED shows red for a carrier, blue for a modulator, purple for both | ratio: CC 108–113 | documented |
| C12 | LEVEL OP 1–6 | operator level; with SHIFT, waveform | level: CC 102–107 | documented |
| C13 | TAP TEMPO | tempo, by tapping | none | documented |
| C14 | ARPEGGIATOR | arpeggiator on or off; held, latch | none | documented |
| C15 | SEQUENCER/FAVORITES | what the STEP buttons do: sequencer steps or favourite programs. On the module a third choice, with both LEDs lit: play notes | none | documented |
| C16 | PLAY, REC, CLEAR, DUP. | the sequencer; see the second table under "States" | PLAY: `FA` starts, `FC` stops, if Rx Transport is on | documented |
| C17 | STEP 1–16 | steps, favourites or (module) notes; with SHIFT, step jump or, for 1–4, FAVORITE BANKS A–D | none | documented |
| C18 | Power | (rear panel; on the module, the front) on; hold until `Shutting down...` for off | none | documented |
| C19 | VOLUME, OCTAVE −/+, pitch and modulation wheels | sound and range; no effect on the page. Not on the module, but for VOLUME | none | documented |

## Overview

Every box marked "edit" opens from every other one by its button; only the way from the home page is drawn.

```mermaid
stateDiagram-v2
    off --> home: power-on
    off --> factory_reset: hold SHIFT and WRITE
    home --> analyzer: ANALYZER
    home --> program_list: PROGRAM knob
    program_list --> home: YES or NO
    home --> edit_mode: MODE
    home --> edit_pitch: PITCH
    home --> edit_level: LEVEL
    home --> edit_mod: MOD
    home --> edit_filter: FILTER
    home --> edit_effect: EFFECT
    home --> edit_arp: SHIFT+ARP
    home --> edit_seq: SHIFT+SEQ
    home --> edit_voice: SHIFT+VOICE
    home --> edit_v_patch: SHIFT+V.PATCH
    home --> edit_misc: SHIFT+MISC
    home --> edit_global: SHIFT+GLOBAL
    edit_misc --> user_alg: YES on USER ALG
    home --> randomize: DICE
    home --> initialize: SHIFT+DICE
    home --> recall: SHIFT+RECALL
    home --> write: WRITE
    home --> utility: both PAGE buttons and ALGO
    edit_global --> life: SHIFT+NO+YES
    home --> snake: STEP 1, 4, 6 and 9
```

## States

Pages are in the order PAGE > steps through them. A group opens at the page last used in it, so a path ends with "PAGE >
to page": step until the title shows.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `home` | the program number and name, the algorithm as a drawing, `ALGO ATK DECAY` and the names of the three effects | (home) | algorithm, attack, decay/release, the first parameter of FX 1, 2 and 3 | documented |
| S2 | `analyzer.spectrum` | a spectrum | ANALYZER | nothing | documented; code |
| S3 | `analyzer.oscilloscope` | a waveform | ANALYZER x2 | nothing | documented; code |
| S4 | `program-list` | `Change Program?`, a list, `NO` and `YES` | PROGRAM | the program; it sounds as soon as it is highlighted | documented; code |
| S5 | `edit.mode` | `MODE: OP1` (the operator number follows OP SELECT) | MODE/ARP | operator mode (FM, ring mod, filter, filter FM, wave folder, effect, bypass, mute), waveform; **the other fields depend on the mode**, and in Effect mode on the effect | documented; code |
| S6 | `edit.pitch.pitch` | `PITCH: OP1` | PITCH/SEQ, PAGE > to page | FREQ: RATIO or FIXED; transpose. With RATIO: COARSE, FINE, DETUNE; with FIXED: x100, x1, x0.01 | documented; code |
| S7 | `edit.pitch.p-mod` | `P MOD: OP1` | PITCH/SEQ, PAGE > to page | EG1 and LFO1 to pitch, velocity, their control sources and the velocity destination | documented; code |
| S8 | `edit.level.eg` | `EG:OP1` | LEVEL/EG/VOICE, PAGE > to page | ATK, DECAY, REL, LEVEL, SUS, CURVE | documented; code |
| S9 | `edit.level.ktrk` | `KTRK:OP1` | LEVEL/EG/VOICE, PAGE > to page | level key tracking: low and high slope, centre key, low and high curve | documented; code |
| S10 | `edit.level.lmod` | `LMOD:OP1` | LEVEL/EG/VOICE, PAGE > to page | LFO1 and velocity to level, control source | documented; code |
| S11 | `edit.mod.eg1` | `EG1 PITCH` | MOD/V.PATCH, PAGE > to page | ATK, DECAY, REL, SUS, CURVE | documented; code |
| S12 | `edit.mod.eg2` | `EG2 FLTR` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S13 | `edit.mod.eg3` | `EG3` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S14 | `edit.mod.lfo1` | `LFO1 OP` | MOD/V.PATCH, PAGE > to page | WAVE, SPEED, KSYNC, PHASE, TEMPO (sync), FADE | documented; code |
| S15 | `edit.mod.lfo2` | `LFO2 FLTR` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S16 | `edit.mod.lfo3` | `LFO3` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S17 | `edit.filter.filter` | `FILTER` | FILTER/MISC, PAGE > to page | TYPE, CUTOFF, EG2, ENABLE, RESO, CTRL | documented; code |
| S18 | `edit.filter.fltr-mod` | `FLTR MOD` | FILTER/MISC, PAGE > to page | cutoff key tracking (LOW, HIGH, CENTER), LFO2, CTRL | documented; code |
| S19 | `edit.effect.fx1` | `FX1` | EFFECT/GLOBAL, PAGE > to page | effect type, ENABLE, and four parameters that depend on the type | documented; code |
| S20 | `edit.effect.fx2` | `FX2` | EFFECT/GLOBAL, PAGE > to page | the same | documented; code |
| S21 | `edit.effect.fx3` | `FX3` | EFFECT/GLOBAL, PAGE > to page | the same | documented; code |
| S22 | `edit.arp` | `ARPEGGIATOR` | SHIFT+MODE/ARP | RUN (off, on, latch), PTRN, RESO, GATE, OCT | documented; code |
| S23 | `edit.seq.sequencer` | `SEQUENCER` | SHIFT+PITCH/SEQ, PAGE > to page | TEMPO, RESO, SWING, MODE (direction), LENGTH (1–16 steps), ACTIVE (notes, motion or both) | documented; code |
| S24 | `edit.seq.seq-note` | `SEQ NOTE`; the selected step blinks | SHIFT+PITCH/SEQ, PAGE > to page | for the step chosen with STEP 1–16: LANE (which of six notes), NOTE, START, ACTIVE, VEL, GATE | documented; code |
| S25 | `edit.seq.motion` | `MOTION`; the selected step blinks | SHIFT+PITCH/SEQ, PAGE > to page | LANE 1–6, what it moves (scope and destination), VALUE at the chosen step, SYNC, CURVE | documented; code |
| S26 | `edit.seq.seq-util` | `SEQ UTIL` | SHIFT+PITCH/SEQ, PAGE > to page | TARGET (notes or a motion lane), FUNC and its arguments. **YES does it** | documented; code |
| S27 | `edit.voice` | `VOICE` | SHIFT+LEVEL/EG/VOICE | ASSIGN (poly, mono, mono legato), GLIDE, TIME, UNISON, DETUNE, SPREAD | documented; code |
| S28 | `edit.v-patch` | `V.PATCH` and the numbers 1–12, the current one highlighted | SHIFT+MOD/V.PATCH | for each of 12 connections: source, intensity, control source, destination | documented; code |
| S29 | `edit.misc.prog-pitch` | `PROG PITCH` | SHIFT+FILTER/MISC, PAGE > to page | transpose, octave, bend up and down, LFO1 to pitch | documented; code |
| S30 | `edit.misc.prog-misc` | `PROG MISC` | SHIFT+FILTER/MISC, PAGE > to page | program level, algorithm feedback, oscillator phase, lo-fi | documented; code |
| S31 | `edit.misc.user-alg` | `USER ALG`, `Press 'YES' to edit user algorithm` | SHIFT+FILTER/MISC, PAGE > to page | nothing; the way into `user-alg.*` | documented; code |
| S32 | `edit.misc.op-util` | `OP UTIL`, `PRESS 'YES' TO EXECUTE` | SHIFT+FILTER/MISC, PAGE > to page | COPY OP, COPY EG or COPY KTRK; FROM and TO. `SELECT DIFFERENT OPs` if they are the same | documented; code |
| S33 | `user-alg.fm-matrix` | `FM MATRIX`: a grid of dots, operators across and down | SHIFT+FILTER/MISC, PAGE > to page, YES, PAGE > to page | for the operator chosen with OP SELECT: its own feedback, its level into each other operator | documented; code |
| S34 | `user-alg.direct-out` | `DIRECT OUT` | SHIFT+FILTER/MISC, PAGE > to page, YES, PAGE > to page | which operators are heard directly | documented; code |
| S35 | `edit.global.tune` | `Global Parameters`, Cat. `TUNE` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Master Tune, Transpose | documented; code |
| S36 | `edit.global.midi` | `Global Parameters`, Cat. `MIDI` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Global Channel, Local Control, Clock, Convert Position, Rx and Tx switches, Aftertouch Src | documented; code |
| S37 | `edit.global.ctrl` | `Global Parameters`, Cat. `CTRL` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Velocity Curve, Aftertouch Curve, Prog Chg Lock, Knob Mode, SST Hold Time; on the module also Note Trigger Vel | documented; code |
| S38 | `edit.global.seq` | `Global Parameters`, Cat. `SEQ` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Trigger Quantize, Record Quantize, Metronome, Metronome Level, High Click, Key Trig Velocity | documented; code |
| S39 | `edit.global.sys` | `Global Parameters`, Cat. `SYS` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Auto Power Off, Screen Bright, LED Bright, System ID, USB Network (`RESTART REQUIRED` after changing it) | documented; code |
| S40 | `value-list` | `Change Wave?` or `Change Effect?`, a list, `NO` and `YES` | EFFECT/GLOBAL, DATA ENTRY A | the waveform or effect type. Closes by itself after a short time, keeping the choice | code |
| S41 | `randomize.settings` | `Randomize`, `PRESS 'YES' TO RANDOMIZE` | DICE | SCOPE (the program or a part of it), TYPE (RND, SHFFL, NOISE), AMT | documented; code |
| S42 | `randomize.confirm` | `Randomize Program?` (or the scope chosen), over the page | DICE, YES | nothing | documented; code |
| S43 | `initialize` | `Initialize all param values?` | SHIFT+DICE | nothing | documented; code |
| S44 | `recall` | `Revert current changes?` | SHIFT+WRITE/RECALL | nothing | documented; code |
| S45 | `write.name` | `Write Program` and the name, YES and NO blinking | WRITE/RECALL | the name: PROGRAM changes the character, SHIFT the kind of character, PAGE or DATA ENTRY moves the cursor, SHIFT+PAGE < deletes, SHIFT+PAGE > inserts a space | documented; code |
| S46 | `write.destination` | `Write destination`, the program it goes to | WRITE/RECALL, YES | the program number to write to: PROGRAM or a DATA ENTRY knob | documented; code |
| S47 | `import-sysex` | `Import SysEx?`, `Overwrite programs` and the range of 32 | receive a DX7 bank | the first of the 32 programs: PROGRAM or PAGE | documented; code |
| S48 | `power-off-countdown` | a notice that auto power-off is on, with the minutes left | wait | nothing | code |
| S49 | `factory-reset.choice` | `Factory Reset`, `WHAT DO YOU WANT TO RESET?` | power-on: SHIFT+WRITE/RECALL | Preset, Global or All: PROGRAM or PAGE | documented; code |
| S50 | `factory-reset.confirm` | `Reset all preset programs?`, `Reset global settings?` or `Reset all data?` | power-on: SHIFT+WRITE/RECALL, WRITE/RECALL | nothing | documented; code |
| S51 | `utility.diagnostics` | `Diagnostics` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | `Show Controller Values`; `Turn On All Leds` (off, on, animated, flashing steps) with `Begin` and `End` | code |
| S52 | `utility.test-signal` | `Test Signal` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | a test tone: Enable, Frequency, Level, Channel | code |
| S53 | `utility.stats` | `Stats` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | nothing; CPU use, voices sounding, voices stolen, temperature | code |
| S54 | `utility.build-info` | `Build Info` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | nothing; the version | code |
| S55 | `life` | a grid of cells that plays notes; `A:Mutate B:Rate C:Auto`, `D:Tone E:Root F:Rhythm` | SHIFT+EFFECT/GLOBAL, SHIFT+NO+YES | DATA ENTRY A–F, as labelled; NO and YES move a value from −3 to 0 (the octave, inferred). PLAY does nothing here | code; inferred (the octave) |
| S56 | `snake` | a snake game: `Speed:`, `Points:` | STEP 1+STEP 4+STEP 6+STEP 9 | PAGE < or NO turns left, PAGE > or YES right | code |
| S57 | `service.factory-test` | `Factory Test`, then entry, all LEDs, switches/LEDs, knobs, rotary encoder, calibration, OLED, pedal, keyboard, end | power-on: REC+DUP.+STEP 1 | STEP 16 goes on (YES on the encoder page), and on the last page **switches the unit off**; the calibration page sets the wheels and aftertouch. Pages for parts a model lacks are left out | code |
| S58 | `service.kis-test` | `KIS Test`: four pages, `Internal` (with a MIDI loop-back check), `Model And Version`, `Audio`, `Auto Power Off` | power-on: REC+DUP.+STEP 2 | STEP 16 goes on, and on the last page **switches the unit off** | code |
| S59 | `service.validation` | `Service Validation`, then a page titled `Validation`: entry, MIDI loop-back, all LEDs, switches/LEDs, knobs, rotary encoder, wheels, OLED, pedal, keyboard, aftertouch, audio | power-on: REC+DUP.+STEP 3 | STEP 16 goes on; there is no end page | code |
| S60 | `service.oled-test` | `OLED Test`, and nothing more: the synth program adds no test pages | power-on: PAGE <+OP SELECT + | nothing | code |
| S61 | `service.usb-boot` | `USB Boot Mode` | power-on: REC+DUP.+SEQUENCER/FAVORITES | nothing; Korg's USB Boot Utility also shows the buttons | documented (the mode); code (the buttons) |

These lie over any of the pages. They are told apart by the LEDs, and most of them can be on together with a page
change.

| ID | Overlay | You see | How it starts and ends | Tag |
|---|---|---|---|---|
| O1 | Sequencer playing | PLAY lit; the steps run | PLAY; again to stop. It always starts from step 1 | documented |
| O2 | Key trigger | each key starts the sequence, transposed to the key | SHIFT+PLAY; held long, with latch | documented |
| O3 | Step recording | REC lit, STEP 1 blinking, the display on `SEQ NOTE` | REC while stopped. Ends by itself after the last step, or with REC. A held key + STEP records a tie | documented |
| O4 | Real-time recording | REC and PLAY lit | REC while playing, or PLAY then REC. Records notes and up to six knob, slider or wheel movements (`Motion Full` after six). REC ends it; recording a movement also ends by itself after the set number of steps | documented |
| O5 | Mute while CLEAR is held |  | CLEAR held while playing; in real-time recording it deletes the notes instead | documented |
| O6 | Choosing steps to erase | `Select step(s) to clear`, `Release to erase steps` | CLEAR held while stopped, then STEP 1–16; **erases when you let go** | documented; code |
| O7 | Choosing steps to copy | `Select step(s) to duplicate`, `Select destination` | DUP. held, STEP for the source (two for a range), then for each destination; copies when you let go | documented; code |
| O8 | STEP buttons mute steps | SEQUENCER lit, no SEQ page on the display, REC dark | STEP turns a step off or on. Motion goes on through a muted step | documented |
| O9 | STEP buttons choose a step | SEQUENCER lit, a SEQ page on the display or REC lit | STEP selects the step and shows `SEQ NOTE`; SHIFT+STEP on the selected step lengthens its gate by 25 % | documented |
| O10 | STEP buttons jump | the sequencer playing | SHIFT+STEP jumps to that step and shortens the pattern while it lasts | documented |
| O11 | STEP buttons recall favourites | FAVORITES lit | SEQUENCER/FAVORITES. STEP recalls, SHIFT+STEP 1–4 changes bank, WRITE held + STEP stores the current program there | documented |
| O12 | STEP buttons play notes (module) | both LEDs lit | SEQUENCER/FAVORITES. 1–13 an octave, 14 velocity, 15 and 16 octave down and up | documented |
| O13 | Arpeggiator | `Arpeggiator Run = On`, `Latch` or `Off`, for a moment | ARPEGGIATOR; held, latch | documented |
| O14 | SHIFT locked | every control does its second function | SHIFT twice quickly; SHIFT once to end | documented |

## Moves

YES is OP SELECT +, NO is OP SELECT −. `back` is the page that was showing before the dialog.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `home` | if auto power-off is on, a notice comes first: YES opens GLOBAL SYS, anything else closes it | none | documented; code (the notice) |
| M2 | `analyzer.*`, `edit.*`, `user-alg.*` | ALGO | `home` |  | none | documented; code |
| M3 | `home` | ALGO | same | All Sound Off | `B0 78 00` | documented; code |
| M4 | `home` | SHIFT+ALGO | same | the display stays; the opsix sends a MIDI-CI Discovery message | none | code |
| M5 | `home`, `edit.*`, `user-alg.*` | ANALYZER | `analyzer.spectrum` |  | none | documented; code |
| M6 | `analyzer.spectrum` | ANALYZER | `analyzer.oscilloscope` |  | none | documented; code |
| M7 | `analyzer.oscilloscope` | ANALYZER | back | to the page before the analyzer | none | documented; code |
| M8 | `home`, `analyzer.*`, `edit.mode`, `edit.pitch.*`, `edit.level.*`, `edit.mod.*`, `edit.filter.*`, `edit.effect.*`, `edit.arp`, `edit.seq.*`, `edit.voice`, `edit.v-patch`, `edit.misc.*`, `user-alg.*` | PROGRAM | `program-list` | Prog Chg Lock can limit this to the home page, or to SHIFT+PROGRAM: `Locked: Use on the Home page`, `Locked: Use Shift+Program`. **Not from GLOBAL (M95)** | none | documented; code (the messages, GLOBAL) |
| M9 | `program-list` | PROGRAM | same | the highlighted program sounds at once | none | documented |
| M10 | `program-list` | PAGE > | same | one program on; PAGE < one back; stops at the ends | none | documented; code (one at a time) |
| M11 | `program-list` | YES | back | keeps the new program; **unsaved edits to the old one are lost** | none | documented; code |
| M12 | `program-list` | NO | back | returns to the previous program | none | documented; code |
| M13 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | MODE/ARP | `edit.mode` |  | none | documented; code |
| M14 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | PITCH/SEQ | `edit.pitch.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M15 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | LEVEL/EG/VOICE | `edit.level.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M16 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | MOD/V.PATCH | `edit.mod.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M17 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | FILTER/MISC | `edit.filter.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M18 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | EFFECT/GLOBAL | `edit.effect.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M19 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+MODE/ARP | `edit.arp` |  | none | documented; code |
| M20 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+PITCH/SEQ | `edit.seq.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M21 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+LEVEL/EG/VOICE | `edit.voice` |  | none | documented; code |
| M22 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+MOD/V.PATCH | `edit.v-patch` | shows the connection last used | none | documented |
| M23 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+FILTER/MISC | `edit.misc.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M24 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+EFFECT/GLOBAL | `edit.global.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M25 | `edit.pitch.*` | PITCH/SEQ | next, wraps | already in the group | none | code |
| M26 | `edit.level.*` | LEVEL/EG/VOICE | next, wraps | already in the group | none | code |
| M27 | `edit.mod.*` | MOD/V.PATCH | next, wraps | already in the group | none | code |
| M28 | `edit.filter.*` | FILTER/MISC | next, wraps | already in the group | none | code |
| M29 | `edit.effect.*` | EFFECT/GLOBAL | next, wraps | already in the group | none | code |
| M30 | `edit.seq.*` | SHIFT+PITCH/SEQ | next, wraps | already in the group | none | code |
| M31 | `edit.misc.*` | SHIFT+FILTER/MISC | next, wraps | already in the group | none | code |
| M32 | `edit.global.*` | SHIFT+EFFECT/GLOBAL | next, wraps | already in the group | none | code |
| M33 | `edit.v-patch` | SHIFT+MOD/V.PATCH | same | already there: the next of the 12 connections; PAGE does it too | none | documented (PAGE); code (the button) |
| M34 | `edit.pitch.*`, `edit.level.*`, `edit.mod.*`, `edit.filter.*`, `edit.effect.*`, `edit.seq.*`, `edit.misc.*`, `user-alg.*` | PAGE > | next, wraps |  | none | documented; code (going round) |
| M35 | `edit.pitch.*`, `edit.level.*`, `edit.mod.*`, `edit.filter.*`, `edit.effect.*`, `edit.seq.*`, `edit.misc.*`, `user-alg.*` | PAGE < | prev, wraps |  | none | documented; code (going round) |
| M36 | `edit.global.*` | PAGE > | next | stops at SYS; DATA ENTRY A or D does the same | none | documented; code (the stop) |
| M37 | `edit.global.*` | PAGE < | prev | stops at TUNE | none | documented; code (the stop) |
| M38 | `edit.global.*` | PAGE < x4 | `edit.global.tune` | from any category, because it stops at the first | none | code |
| M39 | `edit.pitch.*` | PAGE > to page | `edit.pitch.pitch` | until the title reads `PITCH`; from there count | none | documented; code |
| M40 | `edit.level.*` | PAGE > to page | `edit.level.eg` | until the title reads `EG`; from there count | none | documented; code |
| M41 | `edit.mod.*` | PAGE > to page | `edit.mod.eg1` | until the title reads `EG1 PITCH`; from there count | none | documented; code |
| M42 | `edit.filter.*` | PAGE > to page | `edit.filter.filter` | until the title reads `FILTER`; from there count | none | documented; code |
| M43 | `edit.effect.*` | PAGE > to page | `edit.effect.fx1` | until the title reads `FX1`; from there count | none | documented; code |
| M44 | `edit.seq.*` | PAGE > to page | `edit.seq.sequencer` | until the title reads `SEQUENCER`; from there count | none | documented; code |
| M45 | `edit.misc.*` | PAGE > to page | `edit.misc.prog-pitch` | until the title reads `PROG PITCH`; from there count | none | documented; code |
| M46 | `user-alg.*` | PAGE > to page | `user-alg.fm-matrix` | until the title reads `FM MATRIX`; from there count | none | documented; code |
| M47 | `edit.mode`, `edit.pitch.*`, `edit.level.*`, `user-alg.*` | OP SELECT + | same | the next operator; OP SELECT − the one before | none | documented |
| M48 | `edit.global.*` | OP SELECT + | same | the next parameter; OP SELECT − the one before. DATA ENTRY B or E too; C or F sets the value | none | documented; code |
| M49 | `edit.misc.user-alg` | YES | `user-alg.*` | leave it by opening any other page | none | documented; code |
| M50 | `edit.misc.op-util` | YES | same | **copies over the TO operator** | none | documented; code |
| M51 | `edit.seq.seq-util` | YES | same | **does the chosen function**, CLEAR included, to the steps | none | documented; code |
| M52 | `edit.seq.sequencer`, `edit.seq.seq-note` | STEP 1–16 | `edit.seq.seq-note` | SEQUENCER lit; selects that step | none | documented |
| M53 | `edit.seq.motion` | STEP 1–16 | same | selects the step whose value is edited | none | documented |
| M54 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | REC | `edit.seq.*` | the `SEQ NOTE` page; sequencer stopped: **step recording starts**, so it is not a way to get about | none | documented |
| M55 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | PLAY | same | starts or stops the sequencer | `FA` to start, `FC` to stop | documented |
| M56 | `edit.effect.*` | DATA ENTRY A | `value-list` | the effect type | none | code |
| M57 | `edit.mode` | DATA ENTRY D | `value-list` | the waveform | none | code |
| M93 | `edit.mod.lfo1`, `edit.mod.lfo2`, `edit.mod.lfo3` | DATA ENTRY A | `value-list` | the LFO's waveform | none | code |
| M94 | `value-list` | wait | back | after a short time, keeping the choice. Any other button or knob does the same, and then its normal job. PAGE only moves one entry along the list | none | code |
| M95 | `edit.global.*` | PROGRAM | same | **changes the selected global setting at once** (H14) | none | code |
| M58 | `value-list` | YES | back | keeps the choice | none | code |
| M59 | `value-list` | NO | back | goes back to the old value | none | code |
| M60 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | DICE | `randomize.settings` | lies over the page you were on | none | documented; code |
| M61 | `randomize.settings` | YES | `randomize.confirm` |  | none | documented; code |
| M62 | `randomize.settings` | DICE | `randomize.confirm` |  | none | code |
| M63 | `randomize.settings` | NO | back | closes the page | none | code |
| M64 | `randomize.confirm` | YES | `randomize.settings` | **randomises** | none | documented; code |
| M65 | `randomize.confirm` | DICE | `randomize.settings` | **randomises; each further DICE does it again without asking**, until YES or NO is pressed | none | code |
| M66 | `randomize.confirm` | NO | `randomize.settings` |  | none | code |
| M67 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+DICE | `initialize` |  | none | documented; code |
| M68 | `initialize` | YES | back | **sets every parameter of the program in use to the INIT values**; `Program Initialized` | none | documented; code |
| M69 | `initialize` | NO | back |  | none | documented; code |
| M70 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+WRITE/RECALL | `recall` |  | none | documented; code |
| M71 | `recall` | YES | back | **drops all unsaved edits**; `Program Recalled` | none | documented; code |
| M72 | `recall` | NO | back |  | none | documented; code |
| M73 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | WRITE/RECALL | `write.name` | when you let go, unless a STEP was pressed meanwhile (that stores a favourite) | none | documented; code (on release) |
| M74 | `write.name` | YES | `write.destination` | WRITE does the same | none | documented; code (WRITE) |
| M75 | `write.destination` | YES | back | **overwrites the program shown**; `Write Completed`. WRITE does the same | none | documented; code (WRITE) |
| M76 | `write.name`, `write.destination` | NO | back | `Write Cancelled`; the typed name is not kept | none | documented (NO cancels); code (the message); inferred (the name) |
| M77 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | receive a DX7 bank | `import-sysex` | a 32-voice DX7 bank dump arrives over MIDI or USB; judged half a second after its last block. A bad one gives `No readable data` or `Unsupported data` | the bank dump itself, 4,104 bytes | documented; code (the half second, the length) |
| M78 | `import-sysex` | YES | back | **overwrites 32 programs**, from the number shown. If the program in use is one of them it is loaded again, without its unsaved edits | none | documented; code |
| M79 | `import-sysex` | NO | back |  | none | documented; code |
| M80 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | wait | `power-off-countdown` | Auto Power Off on, and no panel, key or MIDI use for most of the four hours | none | documented (the time); code (the notice) |
| M81 | `power-off-countdown` | YES | `edit.global.*` | the SYS page | none | code |
| M82 | `power-off-countdown` | NO | back | any other button does what it normally does | none | code |
| M83 | `off` | power-on: SHIFT+WRITE/RECALL | `factory-reset.choice` |  | none | documented; code |
| M84 | `factory-reset.choice` | WRITE/RECALL | `factory-reset.confirm` |  | none | documented; code |
| M85 | `factory-reset.confirm` | YES | same | **resets what was chosen**; `Factory Reset Completed`, then switch off and on | none | documented; code |
| M86 | `factory-reset.confirm` | NO | `factory-reset.choice` | the choice page itself has no way out: to leave without a reset, switch off there | none | documented; code (no way out) |
| M87 | `home` | PAGE <+PAGE >+ALGO | `utility.diagnostics` | hold both PAGE buttons, press ALGO, on the home page | none | code |
| M88 | `utility.*` | SHIFT+PAGE > | next, wraps | plain PAGE > steps through the fields first, then to the next page | none | code |
| M89 | `utility.*` | SHIFT+PAGE < | prev, wraps | the other way | none | code |
| M90 | `utility.*`, `life`, `snake` | ALGO | `home` | any page-group button leaves too. Not while `Show Controller Values` is on: switch that off first | none | code; inferred (leaving) |
| M91 | `edit.global.*` | SHIFT+NO+YES | `life` | hold SHIFT and NO, press YES, on any GLOBAL page | none | code |
| M92 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | STEP 1+STEP 4+STEP 6+STEP 9 | `snake` | all four held at once, sequencer stopped, STEP buttons on SEQUENCER or FAVORITES. **The presses also do their normal job** | none | code |
| M96 | `off` | power-on: REC+DUP.+STEP 1 | `service.factory-test` | all held before switching on (H15) | none | code |
| M97 | `off` | power-on: REC+DUP.+STEP 2 | `service.kis-test` | as M96 | none | code |
| M98 | `off` | power-on: REC+DUP.+STEP 3 | `service.validation` | as M96 | none | code |
| M99 | `off` | power-on: PAGE <+OP SELECT + | `service.oled-test` | as M96 | none | code |
| M100 | `off` | power-on: REC+DUP.+SEQUENCER/FAVORITES | `service.usb-boot` | H6 | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Change the algorithm | `home` | DATA ENTRY A; past 40 is the user algorithm | documented |
| T2 | Make a user algorithm | `user-alg.fm-matrix` | OP SELECT for the operator, DATA ENTRY for its level into each other one; then `user-alg.direct-out`. Choose "User" as the algorithm on `home` | documented; inferred (the order) |
| T3 | Save a program | `write.destination` | PROGRAM to the number, YES | documented |
| T4 | Try an edit against the saved program | `recall` | YES gives the saved one back. There is no undo: the edit is gone | documented |
| T5 | Copy one operator to another | `edit.misc.op-util` | COPY OP, FROM, TO, YES | documented |
| T6 | Route a controller to a parameter | `edit.v-patch` | pick one of the 12 connections; source, intensity, destination | documented |
| T7 | Set the MIDI channel or the clock source | `edit.global.midi` | OP SELECT to Global Channel or Clock, DATA ENTRY C or F. Saved at once, for all programs | documented |
| T8 | Stop it switching itself off | `edit.global.sys` | Auto Power Off to Off | documented |
| T9 | Guard against changing the program by accident | `edit.global.ctrl` | Prog Chg Lock: Shift or Home | documented |
| T10 | Record a sequence step by step | `edit.seq.seq-note` | stop the sequencer, SEQUENCER lit, REC, play each note or chord; save the program to keep it | documented |
| T11 | Erase one step | any page | hold CLEAR, press the STEP, let go of CLEAR | documented |
| T12 | Clear a motion lane | `edit.seq.seq-util` | TARGET to the lane, FUNC to CLEAR, YES | documented |
| T13 | Store a favourite | any page | FAVORITES lit; hold WRITE, press a STEP | documented |
| T14 | Load a DX7 bank | `import-sysex` | choose the first program *before* sending; check the range shown; YES | documented |
| T15 | See the version and the CPU load | `utility.build-info`, `utility.stats` | nothing to set | code |

## Take care

The rows with a state or a move number erase or replace something; the others only need knowing.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M75 | overwrites the program shown, after the two questions of the Write pages | documented |
| H2 | M78 | overwrites 32 programs at once, and drops the unsaved edits of the one in use if it is among them | documented; code (the edits) |
| H3 | M85, `factory-reset.confirm` | Preset restores the factory programs, Global the settings; **All also erases every user program**. Never switch off during it | documented |
| H4 | M68, M71, M64, M65 | the edit in use is replaced and there is no undo. The saved program isn't touched until you write | documented; code (no undo) |
| H5 | M50, M51 | copy over an operator, or change or clear steps, at once and without a question. Only M71 gets the old state back, with the rest of the edits | documented; inferred (no question, no undo) |
| H6 | `service.usb-boot` | the unit becomes a USB disk holding its own system; it is for Korg's recovery tool. To get out, pull the power plug | documented; code |
| H7 | `service.factory-test` | its calibration page stores new wheel and aftertouch calibration | code; inferred (that it is stored) |
| H8 | Choosing another program, by knob, favourite or MIDI | unsaved edits are lost, the recorded sequence with them | documented |
| H9 | Auto power-off, on by default | after about four hours without use the unit switches off; unsaved edits are lost | documented |
| H10 | The snake buttons | with FAVORITES lit, each of the four presses also recalls a favourite, which drops unsaved edits; with SEQUENCER lit they switch steps off and on | code; documented (what STEP does) |
| H11 | Show Controller Values on the Diagnostics page (no buttons work as usual) | while it is on, button and knob movements are shown instead of acting. The PROGRAM knob still works: use it to switch this off | code |
| H12 | The Test Signal page | a continuous tone while Enable is on: turn the volume down first | code |
| H13 | USB Network on the SYS page | needs a restart, and the wrong choice cuts Korg's software off from the unit; MIDI over USB is separate | documented; inferred (MIDI) |
| H14 | M95 | someone expecting the program list alters a global setting instead, and it is kept at once | code |
| H15 | `service.kis-test`, `service.validation`, `service.oled-test` | no way back to normal running was found but switching off. The combinations differ by one button, so a slip can give USB Boot Mode (H6) | code |

## Remote navigation

**No.** A script can't press the opsix's buttons or learn which page shows. It can change the sound and the program
behind the page.

| ID | Fact | Tag |
|---|---|---|
| N1 | **Pages can't be opened over MIDI.** No CC, SysEx or Property Exchange message for a page or a button is documented or was found in the OS 3.1.2 code | documented; code |
| N2 | **One dialog can be opened**: a 32-voice DX7 bank dump brings up the import question. It can't be answered over MIDI, so it waits for a hand | documented; code (no remote buttons) |
| N3 | **The display can't be read.** Nothing sends its text, the page or the LEDs | documented; code |
| N4 | What can be read: the current program and channel (the ChannelList resource), the program names (ProgramList) and the values of 22 parameters (X-ProgramEdit), over MIDI-CI Property Exchange; see [midi-documented.md](midi-documented.md) | documented |
| N5 | What can be changed without a page: the parameters with a CC, the program (bank select and program change, if Rx Prog Chg is on), and start and stop (`FA`, `FC`, if Rx Transport is on). These change the sound, not the page | documented |
| N6 | The USB network API ([midi-undocumented.md](midi-undocumented.md)) reads and sets every parameter, and has calls for randomise and undo. Its message definitions have no call for a page, a button or the display; the nearest thing is an event that carries a panel layer number. It hasn't been tried on a unit | code |
| N7 | **To get to a known page by hand**: ALGO. From the Write, Initialize, Recall and import questions press NO first. Don't press ALGO twice: on the home page it silences the sound | documented; code |

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `import-sysex` | the question can't be answered over MIDI | **yes**: a DX7 bank dump opens it | NO on the panel; YES overwrites 32 programs | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | None of this has been seen on a unit. The page names and what each page sets are from the manual (edition E6, 2023, older than OS 3.1) and agree with the code; going round, "pressed again", the hidden pages and the notices are from the code alone |
| Q2 | Documented and code disagree on one small thing: the manual says PAGE steps through the GLOBAL pages like any other; the code stops at TUNE and SYS |
| Q3 | The manual's own picture of the `SEQUENCER` page shows a field KEYTRG where its parameter list has ACTIVE. ACTIVE is taken to be the newer one |
| Q4 | The service-mode buttons (M96–M100) are from the code and haven't been tried. The factory reset's, read in the same way, agree with the manual |
| Q5 | Whether any service page erases user data, and whether the normal power button works there |
| Q6 | What the Life page does to the program in use: whether its notes or its scale are kept anywhere |
| Q7 | Whether STEP opens `SEQ NOTE` from the `SEQ UTIL` page as it does from `SEQUENCER` |
| Q8 | The code also holds a page for editing colours, with load and save. Nothing was found that opens it |
| Q9 | Whether SHIFT + a LEVEL slider opens the waveform list, as DATA ENTRY does |
| Q10 | The value list for Auto Power Off in OS 3.1.2 holds `20m` beside the documented Off and 4 hours; whether it can be chosen isn't known |


# Korg opsix: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | opsix / opsix SE / opsix module Owner's Manual | E6, 2024 | [korg.com, opsix downloads](https://www.korg.com/us/support/download/product/0/874/) | MIDI chart, CCs, sync |
| D2 | opsix Property Exchange MIDI Implementation | v1.0, 9 Sep 2025 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5488/) | MIDI-CI messages, identity |
| D3 | opsix Property Exchange Resource List | v1.0, 9 Sep 2025 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5489/) | PE resources |
| D4 | Korg System Updater Owner's Manual | E4 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5389/) | the USB network, ports 50000/50001, the USB Network setting |
| D5 | Korg USB Boot Utility Owner's Manual | E4 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5390/) | USB Boot Mode, the BCM2710 boot driver |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | opsix OS 3.1.2 update (`opsix_system_update_3_1_2.zip`) | 25,992,169 | `f7f08c9e7ee0595905cc9d9f2585c41dc8c6667ace4ef9bd398393ab5b92da52` | Korg: [storage.korg.com](https://storage.korg.com/korgms/KorgSystemUpdater/opsix_system_update_3_1_2.zip), as listed in the System Updater's product list |
| B2 | its `Operator6` (the synth program) | 19,236,240 | `f4805f03f9ee773270bfc8ec2046edc40d2d68441b5c1fc190c6d7399b89274d` | inside B1 |
| B3 | its `Operator6_KeyScannerFirmware.bin` | 18,776 | `057c402710b10118b4f1f798b5d9a8271628ef8e6ca4da100e305ca74717c559` | inside B1 |
| B4 | its `Operator6_Panel0Firmware.bin` | 62,280 | `347d6afc111e0789fbe3400fe0480eeb0a0071b7520e9013fc9dc1696712e649` | inside B1 |
| B5 | its `Operator6_Panel1Firmware.bin` | 19,568 | `35188324fffb63b07d7732fb48571af1e5fee21976cce323ad2a65812f832412` | inside B1 |
| B6 | Korg System Updater 1.1.0, macOS | 12,710,068 | `43cc66b1cd4f9a7fd43e2b4bd7a90f23d1a22747cf61339386f639f11c31f67f` | [korg.com](https://www.korg.com/us/support/download/software/0/874/5131/) |
| B7 | opsix Sound Librarian 1.3.0, macOS | 40,157,833 | `08df951a249864b995248e104f2bc2103b73afa70a786b268b13567ac295fc18` | [korg.com](https://www.korg.com/us/support/download/software/0/874/4704/) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 | `Operator6` (AArch64, built in) and the three MCU images (ARM Cortex-M, raw binary at `0x08000000`) |
| T2 | Python [protobuf](https://github.com/protocolbuffers/protobuf) | rebuilding and checking the embedded `.proto` descriptors; decoding the sound files |
| T3 | macOS `pkgutil --expand-full` | unpacking the updater and librarian packages without installing them |

## Prior art

| ID | Project | Relevance |
|---|---|---|
| R1 | [korginc/wavestate_OSS](https://github.com/korginc/wavestate_OSS/tree/opsix), branch `opsix` | Korg's open-source list for the opsix: the Yocto package set (avahi, dropbear, openssh, rpcz, zeromq 4.1.4, protobuf …) and patches; no kernel or device tree |
| R2 | [thesamet/rpcz](https://github.com/thesamet/rpcz) | the RPC library the API is built on (request header, status codes) |
| R3 | [zeromq/libzmq](https://github.com/zeromq/libzmq) | the transport (4.1.4 in the program) |

Two web searches (16 Dec 2026, for the API's identifiers and for the port with protobuf/rpcz/ZeroMQ) found no earlier public write-up of the opsix's network API or its power-on keys.
