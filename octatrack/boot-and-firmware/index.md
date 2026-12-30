# Elektron Octatrack: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Elektron publishes the OS as a `.bin` (for the card) and a `.syx` (for MIDI); the current release is **1.40C** | documented ([Elektron's OS 1.40C notes](https://elektron.se/wp-content/uploads/2025/03/OCTATRACK_OS1.40C_readme.pdf), [Elektron support](https://support.elektron.se/support/solutions/articles/43000568024)) |
| B2 | `.bin` layout: an `ELUP` header and a seed, then XOR-feedback obfuscation over (length + `ELEK` container of the aPLib-compressed OS), then an additive checksum. **No signature** | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| B3 | `.syx` carries the same container in 7-bit SysEx | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| B4 | The decompressed main OS (`ELEK` section 3, "MAIN OS") is 1,112,560 bytes of ColdFire code, loaded at `0x40000400`; [mxldyn/octamax](https://github.com/mxldyn/octamax) gives its SHA-256 as `164f3122…` (shortened there), with the firmware's own checksum passing on its decode; the kernel's banner is "ElektronOctatrack DPS-1" | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| B5 | MKI vs MKII image: one image for both per [nordseele/octalab](https://github.com/nordseele/octalab); [mxldyn/octamax](https://github.com/mxldyn/octamax) lists updater errors "MK1 not allowed" (version below `0156`) and "cannot downgrade" (below `0178`), which point to a model and version check ([B6](#B6)); [elekloader/elekloader](https://github.com/elekloader/elekloader) lists 1.40C for both, its core run on an MKII. Unsettled | reported |
| B6 | The updater (`0x4007f748`) deobfuscates and checks the file and returns -1 I/O error, -2 not a valid OS, -3 bad length, -4 bad checksum, -5 MK1 OS not allowed (version below `0156`), -6 cannot downgrade (below `0178`); versions are packed ASCII | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| B7 | A custom OS is feasible: no layer is signed, the checksum is additive, and [mxldyn/octamax](https://github.com/mxldyn/octamax), [sambanks/octabam](https://github.com/sambanks/octabam) and [elekloader/elekloader](https://github.com/elekloader/elekloader) rebuild valid files from the owner's stock 1.40C | inferred, from [B2](#B2) and the reported tools |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | **FUNCTION held at power-on** opens the startup menu; a TRIG key picks: 1 TEST MODE (a self test of the hardware), 2 EMPTY RESET (clears the battery-backed RAM; the card is untouched), 3 MIDI UPGRADE, 4 SEND UPGRADE, 5 EXIT | documented |
| K2 | After an upgrade the OS may upgrade the boot loader ("bootstrap"), so Elektron warns not to switch off until the unit has finished starting; its OS 1.11 notes record one such upgrade, to bootstrap version C | documented (the manual, [Elektron's OS 1.40C notes](https://elektron.se/wp-content/uploads/2025/03/OCTATRACK_OS1.40C_readme.pdf)) |
| K3 | Recovery from a bad mod: startup menu, then MIDI UPGRADE (TRIG 3) with a stock OS `.syx`. The menu runs from the boot loader, which OS updates and mods leave in place, so it works with a broken OS | documented (the menu, [K1](#K1)); reported (that it survives a broken OS: [mxldyn/octamax](https://github.com/mxldyn/octamax), [elekloader/elekloader](https://github.com/elekloader/elekloader), [altstrument](https://altstrument.org/devices/elektron-octatrack)) |
| K4 | At start-up the ColdFire uploads the DSP's program (routine `0x40001d4c`): 24-bit words, three bytes at a time through `0x20000014`, `18` and `1c`, with a handshake on the ready bit of `0x20000008`, then starts the DSP by writing `0x81` to `0x20000000`; where the program's bytes come from is open | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| K5 | With no Compact Flash card in, ENTER/YES held at power-on starts demo mode: 16 demo patterns, nothing saved | documented (the manual) |

## Kernel

All rows: reported, from [mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md) (MKII, OS 1.40C); none checked by us.

| ID | Point |
|---|---|
| KR1 | A custom preemptive microkernel; no signatures of a commercial RTOS (MQX, ThreadX, VxWorks) are found, only the banner "ElektronOctatrack DPS-1" |
| KR2 | Per-priority ready queues; the scheduler and context switch (`0x4000056e`) run on `TRAP #0` (a voluntary yield) and on the PIT at `0xFC080000` (reload `0xb3f`), the time slice |
| KR3 | Blocking message queues (post at `0x40000c3c`) wake the waiting task and reschedule; storage I/O and the audio path both use them |
| KR4 | Audio is producer and consumer: a trig becomes a voice command in a RAM mailbox (`0x40005178`); a control-rate frame builder (`0x4000c8a4`) updates the eight voices and writes a parameter frame into a ping-pong buffer in shared RAM (`0x800000e0`); the DSP reads it and does the signal work (playback, time-stretch, filters, effects) |
| KR5 | Card I/O: an async command queue feeds a dispatcher that drives the ATA task-file registers at `0x90000000` by PIO |

## Key addresses

Addresses in the OS 1.40C image (base `0x40000400`) and the hardware, as [mxldyn/octamax](https://github.com/mxldyn/octamax) reports them in its [ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md) and [NOTES.md](https://github.com/mxldyn/octamax/blob/main/NOTES.md); we have not checked them against an image. Names are descriptive.

All rows: reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)).

| ID | Address | What | Kind |
|---|---|---|---|
| KA1 | `0x40000400` | OS image load base (1,441 string pointers resolve with it) | data |
| KA2 | `0x4007f748` | OS update file check ([B6](#B6)) | function |
| KA3 | `0x4000056e` | scheduler and context switch | function |
| KA4 | `0x40000818` | `TRAP #0` wait or yield entry | function |
| KA5 | `0x40000c3c` | message-queue post | function |
| KA6 | `0x40001d4c` | DSP program loader ([K4](#K4)) | function |
| KA7 | `0x40005178` | voice mailbox write (flags `0x80` start, `0x10` and others) | function |
| KA8 | `0x4000c8a4` | DSP parameter frame builder | function |
| KA9 | `0x20000000` | DSP registers: control `00`, command and status `04`, ready `08`, data `14`, `18`, `1c` | I/O |
| KA10 | `0x90000000` | ATA task-file registers (Compact Flash), on FlexBus | I/O |
| KA11 | `0xFC0451xx` | ColdFire on-chip ATA host | I/O |
| KA12 | `0xFC04C010` | ColdFire interrupt controller | I/O |
| KA13 | `0xFC080000` | ColdFire PIT, the time slice | I/O |
| KA14 | `0x800068fc` | the running task's control block | RAM |
| KA15 | `0x800068d8` | head of the highest-priority ready queue | RAM |
| KA16 | `0x800049d8` | voice state, eight entries of `0xA8` bytes | RAM |
| KA17 | `0x800000e0` | DSP parameter frames, ping-pong | RAM |
| KA18 | `0x80006500` | MIDI track state | RAM |
| KA19 | `0x100b14cc` | current track | RAM |
| KA20 | `0x80000003` | current pattern | RAM |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | From the card: PROJECT > SYSTEM > OS UPGRADE, with the `.bin` on the card | documented |
| U2 | Over MIDI: startup menu MIDI UPGRADE, sending the `.syx` with Elektron's Transfer software; DIN only, not USB | documented |
| U3 | Unit to unit: SEND UPGRADE on one, MIDI UPGRADE on the other; faster with both MIDI links for Turbo | documented |

### Alternative firmware and tools

From [altstrument's catalogue](https://altstrument.org/devices/elektron-octatrack) (its [data](https://github.com/philmillman/altstrument)), 20 Dec 2026. Almost all are patches applied to a stock OS 1.40C that the owner supplies; altstrument reports that Elektron banned mod discussion on its forum on 16 Sep 2026, and that it moved to [elektronmods.com](https://elektronmods.com/) and [modwerk.app](https://modwerk.app/). The Model column gives the limit a project states, or "not stated".

| ID | Entry | What | Model | Tag |
|---|---|---|---|---|
| AF1 | [octabam](https://github.com/sambanks/octabam) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octabam)) | a modular build: bus and per-track effects, an FM machine, 255 kits per project, USB audio and MIDI, stock bug fixes; most mods below are octabam modules | not stated | reported |
| AF2 | [OCTAMAX](https://github.com/mxldyn/octamax) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octamax)) | the mod toolchain: OS decode and rebuild, hardware notes | MKII-focused | reported |
| AF3 | [Modwerk](https://github.com/repeat98/modwerk) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/modwerk)) | a web mod shop and module SDK built on octabam (formerly Octamod) | not stated | reported |
| AF4 | [octalab](https://github.com/nordseele/octalab) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octalab)) | notes, memory caves, mod development | MKI | reported |
| AF5 | [OType](https://github.com/nordseele/otype) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/otype)) | a mod set (docs: [otype-docs](https://nordseele.github.io/otype-docs/)) | MKI | reported |
| AF6 | [OctaDraw](https://github.com/nordseele/octadraw) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octadraw)) | a pixel editor for the 128 × 64 screen that exports ColdFire assembly, for mod writers | not stated | reported |
| AF7 | [octemu](https://github.com/markandrus/octemu) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octemu)) | an emulator and development environment for firmware changes | not stated | reported |
| AF8 | [octa-panel](https://github.com/timhastie/octa-panel) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octa-panel)) | a browser emulator with sound and a virtual panel, for testing 1.40C mods; built on octabam | not stated | reported |
| AF9 | [Octatrick](https://github.com/timhastie/octatrick) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octatrick)) | octabam additions: a two-operator FM machine, a scale quantiser, direct pattern jump, a tuner, USB MIDI and audio | tested on MKI | reported |
| AF10 | [ot-mods](https://github.com/Hteah/ot-mods) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ot-mods)) | octabam mods: one-key recording machines, accent, page loop, per-track trig mode, trig mute | MKI | reported |
| AF11 | [Kyoti](https://github.com/Zac-Kyoti/octatrack-kyoti-fw) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octatrack-kyoti-fw)) | builds keeping the stock feel: mute modes, direct pattern jump, a sidechain compressor, varispeed, bug fixes | MKI only | reported |
| AF12 | [PassOS](https://github.com/theremoteviewer/octa-passos) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/passos)) | 36 scales over 12 roots on MIDI tracks, a STOP guard; no DSP changes | MKI | reported |
| AF13 | [aCiDtRacK](https://github.com/braikomarko-hub/acidtrack-modules) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/acidtrack-modules)) | nine octabam modules: a modelled TB-303 voice, inserts, a granular delay, a scene-morph player | not stated | reported |
| AF14 | [STEP VIEW](https://github.com/Slingdinger/octatrack-step-view) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/step-view)) | an octabam module that draws and edits patterns on screen: all-track grid, 64-step page, piano roll | not stated | reported |
| AF15 | [midisc](https://github.com/bkkbrls-del/midisc) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/midisc)) | MIDI scene locks (patcher: [midisc-patcher](https://github.com/bkkbrls-del/midisc-patcher), [altstrument](https://altstrument.org/firmware/elektron-octatrack/midisc-patcher)) | not stated | reported |
| AF16 | [octa-bt-pt](https://github.com/bryantysinger/octa-bt-pt) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octa-bt-pt)) | a web tool that sets default effects for new projects, fixes a multiply bug and builds a flashable 1.40C image | not stated | reported |
| AF17 | [ems-octakit](https://github.com/LyingDalai/ems-octakit) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ems-octakit)) | replaces the four parts per bank with 256 kits per project | not stated | reported |
| AF18 | [Octaplay](https://github.com/devilfish707/Octaplay) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octaplay)) | an octabam module adding playhead modes: reverse, ping-pong, random, shuffle | not stated | reported |
| AF19 | [radiohagen modules](https://github.com/radiohagen/octatrack-modules) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/radiohagen-octatrack-modules)) | octabam modules: MIDI scales, loopback, follow, harmony, a Euclidean LFO, experimental voices | not stated | reported |
| AF20 | [MULTI-SAMPLER](https://github.com/Slingdinger/MULTI-SAMPLER) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/multi-sampler)) | octabam modules adding a MULTI machine (up to 8 voices per track from note-named samples) | not stated | reported |
| AF21 | [digislice](https://github.com/ClaidArremer/octatrack-digislice) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/digislice)) | an octabam module: a Flex machine playing sample-chain slices in the Digitakt manner | MKII | reported |
| AF22 | [mashup](https://github.com/ClaidArremer/octatrack-mashup) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/mashup)) | an octabam module: repeats, scrambles, half time, rolls on the main outs | MKII | reported |
| AF23 | [mocktron](https://github.com/ClaidArremer/octatrack-mocktron) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/mocktron)) | an octabam module: a master stage (cuts, shelves, drive, soft clip) on the main outs | MKII | reported |
| AF24 | [octaseq](https://github.com/ClaidArremer/octatrack-octaseq) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octaseq)) | an octabam module writing generative sequences (Euclid, Turing and others) into trigs | MKII | reported |
| AF25 | [shample](https://github.com/ClaidArremer/octatrack-shample) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/shample)) | an octabam module recording the main outs to the card bar to bar | MKII | reported |
| AF26 | [AERIA OS](https://github.com/femifleming/aeria-os) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/aeria-os)) | a separate OS written from scratch, not patched from Elektron's | MKII only | reported |
| AF27 | [octapy](https://github.com/jhw/octapy) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octapy)) | a Python library for projects | both | reported |
| AF28 | [ot-tools](https://gitlab.com/ot-tools/ot-tools) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ot-tools)) | a library and CLI for project files | both | reported |
| AF29 | [Octatrack Manager](https://github.com/davidferlay/octatrack-manager) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octatrack-manager)) | a project and sample manager | both | reported |
| AF30 | [OctaLib](https://github.com/snugsound/OctaLib) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octalib)) | a librarian that shows and swaps banks within a project | both | reported |
| AF31 | [OctaChainer2](https://github.com/KaiDrange/OctaChainer2) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octachainer2)) | sample chains with slice files | both | reported |
| AF32 | [OctaSlice](https://github.com/slevental/octaslice) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octaslice)) | slice files | both | reported |
| AF33 | [Ghostbreak](https://github.com/pmsorhaindo/ghostbreak) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ghostbreak)) | Python tools that generate drum breaks as Octatrack MKII projects | both | reported |
| AF34 | [rebirth2octatrack](https://github.com/alexandrubelc/rebirth2octatrack) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/rebirth2octatrack)) | converts ReBirth songs into octabam projects | both | reported |
| AF35 | [elekloader/elekloader](https://github.com/elekloader/elekloader) ([web builder](https://elekloader.github.io/elekloader/)) | a mod loader for several Elektron units that builds a custom OS from the owner's stock file, matched by hash; never touches the boot loader | MKI and MKII listed; core run on an MKII | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Do MKI and MKII take the same OS image (B5)? |
| Q2 | What TEST MODE checks, page by page |
| Q3 | Where the DSP program that [K4](#K4)'s loader uploads is kept in the OS image (open in [mxldyn/octamax](https://github.com/mxldyn/octamax)) |
