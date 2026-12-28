# Starting a firmware project

How to go from "I'd like this box to do something new" to a build of your own running on it: choosing a device, getting
its program, placing it in memory, reading it, and getting a new build back in without harming the unit. Each step
links to device pages that show it done. The facts on those pages carry their provenance tags; this page is a method,
and says only what they show.

## Steps

| ID | Step | What you need at the end of it |
|---|---|---|
| S1 | [Choose a target](#choose-a-target) | a device whose program you can get, read and put back |
| S2 | [Get the image](#get-the-image) | the bytes of one named firmware build, with its size and SHA-256 |
| S3 | [Place it](#place-it) | the image in order, at its load address, with the memory map around it |
| S4 | [Read it](#read-it-a-disassembler-and-an-emulator-for-your-cpu) | a disassembly you can navigate, and if you are lucky an emulator that runs it |
| S5 | [Add a debug monitor first](#add-a-debug-monitor-first) | a first patched build that answers ping, peek, poke and call over SysEx |
| S6 | [Get a build back in](#get-a-build-back-in) | a route for your own build, and a way back to the stock one |
| S7 | [Mind the hazards](#mind-the-hazards) | a list of what not to send and not to do while you work |

## Choose a target

The easiest targets have four things: a program you can get without taking the unit apart, a CPU your tools know, a
route for a new build that doesn't need a soldering iron, and a way back if the build fails. Each device page opens
with a **Firmware starter** box that answers those questions in one screen: CPU and Ghidra support, where the program is
kept, how updates get in, emulators, other people's firmware, how a custom build gets in, and the hazards.

| ID | To find | Use |
|---|---|---|
| C1 | devices of one kind or form, or older units | the filters on the [device list](https://wiki.jamtronix.com/#devices): Kind, Form, Before 2010 and Study level, e.g. [samplers before 2010](https://wiki.jamtronix.com/?kind=sampler&before=2010#devices) or [rack units](https://wiki.jamtronix.com/?form=rack#devices) |
| C2 | devices whose CPU has a free toolchain | the [toolchains on the Processors page](https://wiki.jamtronix.com/processors/#toolchains), then the CPU family filter on the device list |
| C3 | devices someone has already replaced the firmware of | the "alternative firmware" rows of the [software table](https://wiki.jamtronix.com/tables/software/) |
| C4 | devices whose update route is known | the [capabilities](https://wiki.jamtronix.com/capabilities/) and each device's Boot and firmware page |
| C5 | a device whose image has already been read here | Study level "firmware read" or "tried on a unit" on the device list |

A device with a disk-loaded operating system is a gentle start: the [Akai S900](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U2) runs an
OS from a boot floppy over its ROM and goes back to the ROM's OS when the disk is removed, which is how
[SuperOS-900](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U3) is installed. A program in a CPU's mask ROM is the hardest: the
[Ibanez HD1000](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F3) keeps its program inside its µPD7502, with no known way to read it out.

## Get the image

| ID | Source | What to know |
|---|---|---|
| G1 | **The maker's download** | the cleanest source: an update file the maker published for owners. Many vanished with the maker's old site, and a [Wayback Machine](https://web.archive.org/) copy of the download page is often the only one left. Each device's Sources page names the builds read and links the maker's file where the maker issued it |
| G2 | **Community dump archives** | [DBWBP's synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps), a long page of EPROM and ROM dumps of synths, drum machines, samplers and effects sent in by owners, and [The Synth Dump](https://thesynthdump.com/), an index of synth ROMs. What is on them is the makers' code, shared by owners; use it to study the device, and check the image against the size and SHA-256 a device's Sources page gives |
| G3 | **MAME** | MAME's drivers list the ROMs of every machine they run, each by size, CRC and SHA-1, so a dump can be checked against them even when MAME holds no copy. The [MAME source](https://github.com/mamedev/mame/tree/master/src/mame) is searchable by the device's name |
| G4 | **Reading the chip** | a socketed EPROM comes out and goes into any EPROM reader; note which socket each one came from, since pairs are often split by low and high byte. Flash soldered to the board can sometimes be read in place with a clip. A program in a CPU's own mask ROM usually can't be read without special methods, and the data sheet says whether the part has a read-out or test mode |
| G5 | **The unit itself** | some firmware hands its own program over MIDI or over a disk save, and some update loaders read back what they wrote; each device's Undocumented MIDI page has what was found |

Whatever the source, record the build's version, size and SHA-256 before you change anything, so you can tell later
which bytes you started from. Never publish the image itself: on this site a device's Sources page gives the size and
hash, and links a file only when the maker issued it.

## Place it

A dump is a list of bytes; the CPU sees them at addresses, sometimes reordered by the board.

| ID | Question | Where to look | Example |
|---|---|---|---|
| P1 | Where does the image sit in the CPU's address space? | the device's Hardware page, "Memory map"; the CPU's reset vector says where execution starts | the [S900's ROM sits in the top half](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#B1) of the address space at reset |
| P2 | Is the image one chip or several? | Hardware, "Chips"; Boot and firmware, "Firmware images" | the [S900's ROM](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#V2) is two EPROMs, one for the low bytes and one for the high bytes: interleave them before reading |
| P3 | Did the board's wiring reorder the bits? | Boot and firmware, "Firmware images" | the [QuadraVerb Plus dumps](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#F2) have their low address lines reversed; the [DSP2024P's EPROM](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#the-data-line-scramble) has two data lines swapped |
| P4 | Is there a header or a container around the code? | Boot and firmware, "Firmware images" and "Firmware update" | an update file usually wraps the image in a header with a length and a checksum, as the [E6400's OS image](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#M4) does |
| P5 | What else is at those addresses? | Hardware, "Memory map": RAM, the I/O chips, banked windows | the map tells you which stores are to peripherals and which are to memory |

Load the image into your tools at that address, with the I/O registers named from the memory map, before reading a
single routine: it is the step that makes the rest legible.

## Read it: a disassembler and an emulator for your CPU

The [Processors page](https://wiki.jamtronix.com/processors/) gives each device's CPU, and its
[toolchains table](https://wiki.jamtronix.com/processors/#toolchains) gives, per CPU family, whether
[Ghidra](https://github.com/NationalSecurityAgency/ghidra) has the processor built in, whether a module for it is in
[aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare/releases), what else disassembles it, which
compilers and assemblers build for it, and which emulator cores run it. The [emulations table](https://wiki.jamtronix.com/processors/#emulations)
lists the emulations of each exact part.

| ID | Tool | What it gives you |
|---|---|---|
| R1 | **A disassembler with a decompiler** (Ghidra, where it has the CPU) | cross-references, data types and a C-like view; the fastest way to find the MIDI handler, the panel loop and the update loader |
| R2 | **A plain disassembler** (MAME's unidasm, GNU objdump) | a listing for a CPU Ghidra lacks, and a second opinion where it has it |
| R3 | **An emulator of the whole device** (often a MAME driver) | runs the image with its peripherals: you can watch the firmware boot, set breakpoints, and try a patch with no risk to a unit. The Firmware starter box and the [software table](https://wiki.jamtronix.com/tables/software/) list the known ones |
| R4 | **A CPU core alone** | runs code but not the device: useful for testing routines, not for booting the firmware |
| R5 | **A compiler or assembler** for the CPU | needed for anything larger than a byte patch |

Start from what the firmware does that you can see: the strings on its display, the SysEx header from its MIDI
documentation, the I/O addresses of its UART. Each leads into the code that handles it.

Where we have read a device's firmware, its folder may carry a **Ghidra kit**: a quick start in
`boot-and-firmware.md` (language, memory blocks, entry points, where to begin) and a `ghidra-labels.csv` of the
routines and tables we named, which [`ghidra/import_labels.py`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) loads into your own
session ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The device page's Firmware starter box links it.

## Add a debug monitor first

Make the first patched build a small **SysEx-callable monitor** and nothing else: ping, peek, poke and call; then read
the screen and press the keys. It is how you learn the rest without reflashing. A guess from the disassembly (this is
the screen buffer, that routine presses a key, this RAM is free) then costs one SysEx message on a running unit, not a
new build and a flash, and every later feature is tried by poke and call before it is built in. Keep it in every build
after the first.

[A SysEx debug monitor: template spec](https://wiki.jamtronix.com/topics/debug-monitor-spec/index.md) gives the common set (framing, encoding, ops, the ping,
refusals, safety rules) and compares the ten monitors made for the devices here. Three to start from:

| ID | Device | What its monitor shows |
|---|---|---|
| M1 | [E6400, EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#the-monitor) | a monitor on a maker's command byte, with a poke floor that keeps the flash out of reach, hooks you point at uploaded routines, and 32 KB of RAM reserved for them |
| M2 | [SR-18, V2.07](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#the-sysex-monitor-protocol) | four ops in 512 bytes, then everything else through them: a remote panel, and the application flash rewritten over MIDI |
| M3 | [A-Station, OS 3.0.03](https://wiki.jamtronix.com/a-station/os-3.0.03/index.md#messages) | refusal codes, panel ops (keys, display, knobs) and, in later builds, ops that load a DSP program |

## Get a build back in

| ID | Route | How it works | What to watch |
|---|---|---|---|
| B1 | **EPROM swap** | burn the new image onto blank EPROMs of the same type and fit them in the sockets | keep the original chips; split and order the image as the board expects (P2, P3). The [DSP2024P](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#U3) should take a patched EPROM once its data lines are scrambled back (inferred) |
| B2 | **Boot disk** | the unit loads an OS from floppy, disk or card at each power-on and leaves its ROM alone | the safest route: removing the disk recovers. The [S900](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U2) works this way |
| B3 | **Update file** | the maker's update route writes your image to flash: from floppy, card, USB or SysEx | the flash holds the only copy; know the recovery route before the first try. The [E6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U1) updates from floppy, and [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) is a patched OS installed that way |
| B4 | **A loader of your own** | once one build of yours is in, it can load the next over MIDI or serial | each experiment then costs a transfer, not a flash |

**Checksums.** Many boot routines and power-on tests sum the program before they run it, so a patched image has to put
the sum right: change a spare byte, or the stored checksum, so the total comes out as the firmware expects. Find the
routine that checks it in the image before patching, and check how it reacts to a bad sum: some refuse to start, some
fall back to a loader. The [PCM 80's power-on test](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md#T2) expects the ROM's bytes to sum to
zero; the [E6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#B5) checks its OS's checksum at boot, and [doesn't check it while
updating](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U3), so a bad image shows only at the next start; the
[DSP2024P](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#U3) has no checksum at all.

## Mind the hazards

| ID | Hazard | What to do |
|---|---|---|
| H1 | **Messages that erase, write or reboot** | read the [messages not to send](https://wiki.jamtronix.com/tables/dont-send/) for the device before sending it anything from a script. A message that isn't listed is not thereby safe |
| H2 | **Memory writes with no gate** | some firmware lets SysEx write memory and run code there, stock or patched; the monitors of the [A-Station's unofficial OS](https://wiki.jamtronix.com/a-station/os-3.0.03/index.md#O2) and [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) do so on purpose, writing and running RAM, while their poke refuses the flash. Use them on a unit whose user data you have backed up |
| H3 | **An update that stops half-way** | a flash update that loses power or hits a bad disk sector can leave no working OS. The [E6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U10) was left so by a floppy with bad sectors, and updating again from a good disk restored it: its boot block is never rewritten |
| H4 | **Power-on keys and pins** | some units start a loader when a key is held or a pin is driven at power-on, and some loaders overwrite memory. A TR-606 or TB-303 switched on with pin 2 of its DIN SYNC socket held high starts a loader that writes its pattern memory, by the [TR-606's code and schematic](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md) |
| H5 | **The only copy** | before writing anything, keep a copy of what will be overwritten: the original EPROMs, a dump of the flash, a backup of the user data |

Each device's README gives its own hazards in row I12, and its Firmware starter box counts its messages not to send.

## Where others have done this

These sites collect other people's firmware work across many devices. Check them for your device before you start:
someone may already have read its program, or replaced it.

| ID | Resource | What it is |
|---|---|---|
| W1 | [altstrument](https://altstrument.org/) | a directory of custom firmware and tools for synths, grooveboxes, samplers, controllers and pedals, one page per device, with sources, licences and version history |
| W2 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | a curated list of custom firmware for music gear, links only, under brand and device headings |
| W3 | [GOONS custom firmware directory](https://djgoons.com/firmware) | a directory of custom firmware, mods and tools for grooveboxes, samplers, synths and controllers, with licence, install method and latest release |
| W4 | [FW//RADAR](https://fwradar.com/) | tracks makers' firmware releases per device, with custom-firmware pages for some devices |
| W5 | [Modwerk](https://github.com/repeat98/modwerk) | a community workshop and module SDK for modding hardware, starting with the Elektron Octatrack |
| W6 | [ajxs, "Introduction to Reverse-Engineering Vintage Synth Firmware"](https://ajxs.me/blog/Introduction_to_Reverse-Engineering_Vintage_Synth_Firmware.html) | a walk through reading a synth ROM in Ghidra, using the Yamaha DX7's firmware |
| W7 | [The Usual Suspects](https://theusualsuspects.io/) | free emulation plug-ins of classic synths and effects that run their original firmware |
