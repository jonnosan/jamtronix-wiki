# Emulator (Emulator I): boot and firmware

## Firmware images

The boot program is a 1 KB 2708 EPROM holding Z80 code. Several per-unit images and a master "WILDCARD" image are
in public EPROM-dump archives and were read off line; the full operating system is not in any of them (it loads
from floppy at boot, and no OS disk image is in hand). The Emulator's software grew out of the earlier Audity
system, disk-based operating system included (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)).

| ID | Item | What is known | Tag |
|---|---|---|---|
| V1 | Boot ROM | 1 KB 2708 EPROM, Z80 code; initialises the hardware and loads the OS from floppy | code |
| V2 | First software | could not format disks; a separate initialisation disk was needed before samples could be saved | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| V3 | Multisampling upgrade | 2 to 12 samples across the keyboard instead of one per half; units with it carry an "M" after the serial number | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| V4 | 1982 revision | notes stop on key release, a library of over 100 disks, the sequencer, a lower price | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |

## Image layout and descramble

The dumped images are stored in **physical board order**: both the address lines and the data lines are permuted
relative to the Z80's own view of the ROM, so the raw dump does not disassemble. The line permutation is described
by the [unknown-technologies/emulator](https://github.com/unknown-technologies/emulator) project. Treating it as a
fact about the board wiring, a CPU-order byte is

    CPU byte i  =  DescrambleData( dump[ ScrambleAddr(i) ] )

a 10-bit address-line permutation together with an 8-bit data-line permutation. Descrambled this way, the 1 KB
image disassembles as clean Z80 code from reset `0x0000`.

| ID | Item | What is known | Tag |
|---|---|---|---|
| L1 | Order | dump is in board order; address and data lines permuted vs. the Z80 view (mapping per [unknown-technologies/emulator](https://github.com/unknown-technologies/emulator)) | code; mapping reported ([unknown-technologies/emulator](https://github.com/unknown-technologies/emulator)) |
| L2 | Validation | each serialled image reads back a serial consistent with its own board label, and the master image reads `0xFFFF`; the decoded bytes form a running Z80 program from reset — checked five ways | code |

## Boot sequence

Read from the descrambled boot ROM. No power-on key combination or service jumper is visible in the boot ROM; the
only conditional at start-up is the copy-protection gate (below).

| ID | Step | What happens | Tag |
|---|---|---|---|
| S1 | reset `0x0000` | `XOR A`, then the hardware I/O ports are initialised; `OTIR` tables are shipped to the output ports `0x63`, `0x53` and `0x52` | code |
| S2 | interrupts | the interrupt vector register is set and interrupt mode 2 is selected (vector page `0x04xx`); the stack is placed at `0x04E0`; interrupts enabled | code |
| S3 | copy-protection gate | at `0x0058` the ROM reads a hardware key register and compares it with the unit's own serial byte (see below) before continuing | code |
| S4 | load OS | past the gate, the boot ROM loads the operating system from floppy; the OS is not in the boot ROM | code |

## Copy protection

The boot ROM enforces a per-unit key. The gate sits in the boot path, not in the OS; the master "WILDCARD" image
has a single branch opcode changed so the gate always passes.

| ID | Where | What | Tag |
|---|---|---|---|
| P1 | `0x0058` | `IN A,(0x80)` reads a hardware key register. If it returns `0xFF` (open / no key fitted) the gate passes; otherwise the value is compared (`CP L`) with the unit's serial-low byte and the gate passes only on a match. A mismatch loops back to the start and the unit hangs | code |
| P2 | per-unit bytes | three bytes differ between images: the unit serial low byte, the serial high byte, and the gate's branch **opcode**. On a serialled image the branch is conditional (`JR Z`, enforce); the key read at port `0x80` must equal the serial-low byte | code |
| P3 | WILDCARD master | the master image carries serial `0xFFFF` and has the gate branch opcode patched from `JR Z` to an unconditional `JR`, so the comparison result is ignored and the ROM boots on any hardware — a service / master key | code; inferred (purpose) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the multisampling upgrade was sold as software; whether it also needed a chip change is not stated | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emulator/ghidra-labels.csv) (7 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | one unit's 1 KB boot ROM, put in CPU order first ([how](#image-layout-and-descramble)); the labels fit every image read, which differ in three bytes ([P2](#P2)) | code |
| J2 | Language | Ghidra's built-in `z80:LE:16:default`, raw binary | code |
| J3 | Memory blocks | the image at `0x0000`–`0x03FF`; RAM from `0x0400` | code |
| J4 | Entry points | reset `0x0000`; RST 38h `0x0038`, which goes to RAM | code |
| J5 | Where to start | the key check `0x0058` with its branch at `0x0062`, and what follows once it passes, `0x00BB` | code |
| J6 | Traps | a raw dump gives nonsense until both line orders are undone; the port tables at `0x0069` are data in the middle of the code; several jumps go to RAM the operating system fills later | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The boot ROM loads the OS from floppy (answered). Which OS/software versions existed, and their dates, is still open |
| Q2 | Which hardware chip the port-`0x80` key register and the init ports belong to (no schematic in hand) |
| Q3 | Whether the disk-loaded OS has its own test mode; the boot ROM has none |
