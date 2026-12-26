# Behringer REV2496: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | REV2496 user manual (English) | version 1.0, November 2003 | Behringer's own copy, archived: [web.archive.org](https://web.archive.org/web/20091229164934/http://www.behringer.com:80/EN/downloads/pdf/REV2496_P0255_M_EN.pdf) | panel, pages, MIDI chart, dump, specifications, power-on STORE |
| D2 | REV2496 MIDI Implementation | Rev A (version 1.0, January 2004) | a dealer's copy, archived: [web.archive.org](https://web.archive.org/web/20170611050735/http://c3.zzounds.com:80/media/REV2496_MIDI_Implementation_Rev_A-3ac81c2c19f3efdc7bbecccc38a74560.pdf) | every NRPN, the remote panel, the SysEx commands, the flash map |
| D3 | REV2496 preset sheet | Rev A | [web.archive.org](https://web.archive.org/web/20170611050741/http://c3.zzounds.com:80/media/REV2496_PresetSheet_Rev_A-8fad0a9066adddce694ea3073f402d5d.pdf) | the factory memories |
| D4 | REV2496 specification sheet | Rev A | [web.archive.org](https://web.archive.org/web/20170611050311/http://c3.zzounds.com:80/media/REV2496_ENG_Rev_A_Specs-e2ded07a794c771e319b89d4fbe2274b.pdf) | specifications |
| D5 | Schematic "REV2496F Ultraverb Pro" (analog I/O; digital I/O and MIDI; front panel) | revision B, 22 Oct 2003 | Behringer's drawings, posted in a [GroupDIY thread](https://groupdiy.com/threads/behringer-v-verb-rev2496-schematics-needed.55083/) | panel hardware, MIDI, I/O |
| D6 | Schematic "REV2496 Ultraverb Pro" (codec, digital I/O, clocks; DSP; controller and power) | revision D, 24 Nov 2003 | the same thread | the chips, boot straps, flash, power |
| D7 | Owner's teardown photos of a 1.2 unit | November 2022 | [sgerasimuk.blogspot.com](https://sgerasimuk.blogspot.com/2022/11/behringer-v-verb-pro-rev2496-rev-12.html) | chip markings, the flash label, the start screen |
| D8 | Sound On Sound review, Paul White | August 2004 | [soundonsound.com](https://www.soundonsound.com/reviews/behringer-rev2496-v-verb-pro) | specifications |
| D9 | Owners' threads on the update | 2013 | [audiofanzine](https://en.audiofanzine.com/behringer/forums/t.8273,v-verb-pro-rev-2496-firmware-update-how-to.html); [Logic Users Group](https://logic-users-group.com/threads/midi-control-for-behringer-v-verb.7943/) | distribution, procedure, NRPN on 1.2 |
| D10 | Repair threads | 2011, 2017 | [GroupDIY 46228](https://groupdiy.com/threads/behringer-rev2496-repair.46228/), [GroupDIY 66438](https://groupdiy.com/threads/behringer-v-verb-pro-2496-not-passing-signal.66438/) | boards and faults |

## Firmware builds read

Neither file is on Behringer's site; Behringer support sent both to owners on request, and they are passed around in
firmware archives. Check your own copy against these. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.2 update, `.syx` | 370,272 bytes | `07283ecd849e1e67c1e35db881639e64607220c42281c5d9b15afe077c8f81c3` | the copy Behringer support sends, from a firmware archive |
| B2 | 1.2 flash image, 512 KB | 524,288 bytes | `51dc201ea23a9467524285261b3563e46421d54b42b448b0860be8f753eee8e3` | the same package |
| B3 | a second 1.2 unit's flash, read from the chip | 524,288 bytes | `1f504971042a01885d65c802ca0e5e22c85b9ca0e0d55db781608d588781c050` | an owner's read, shared in a firmware archive; differs from B2 only in the temporary buffers |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A short Python unpacker (the DEQ2496's, with this unit's model byte and key) | the layers in [boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md) |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 | disassembling and decompiling the controller code |
| T3 | [MAME](https://github.com/mamedev/mame)'s SHARC disassembler | the DSP program |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [joelanders/reflecticon](https://github.com/joelanders/reflecticon) (folder `vverb/`) | an emulation of the whole unit that runs the 1.2 flash image (ARM7 and SHARC models), as a plugin driven by program changes and NRPNs; notes on the boot order, the panel chain, the LCD and NRPN handling |
| P2 | [Cubeast's V-Verb panel for Cubase](https://archive.org/details/v-verb-panel) (2006) | every parameter as an NRPN, the factory memory names |
| P3 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) | the same SysEx family on the DEQ2496 (nothing for this model) |
