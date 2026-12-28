# Oberheim DPX-1: menu map

Software 2.2, from the owner's manual and the 2.1/2.2 addendum; the service menu (S18, S19) is from the 2.2 program,
read off line; nothing watched on a unit. Complete: the panel has six functions, chosen with the Function key, each
with a few two-letter pages stepped with the arrow keys.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Function | steps through the six functions, an LED lighting for each | none | documented |
| C2 | `<`, `>` | step pages or values; held, they scroll | none | documented |
| C3 | ENTER | open a page's value; confirm; on some pages run the action | none | documented |
| C4 | LOAD DISK | load from the drive with a disk in it | the CDS3 drive starts its own loads | documented |
| C5 | VOLUME slider | output level | MIDI CC 7 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> patch: power
    patch --> channel: Function
    channel --> tune: Function
    tune --> dump: Function
    dump --> ctrl: Function
    ctrl --> ext: Function
    ext --> patch: Function
    patch --> loading: LOAD DISK
    loading --> patch: done
    off --> service: power-on keys
    service --> patch: exit
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `patch` | the patch number | (home) | the preset | documented |
| S2 | `channel` | the MIDI channel, or `on` for omni | Function | channel, omni | documented |
| S3 | `tune.pitch` | `Pi` | Function, Function | fine tune 00–99, 50 centre | documented |
| S4 | `tune.filter` | `Fi` | Function, Function, > | filter brightness 00–99 | documented |
| S5 | `tune.note` | `tn` | Function, Function, >, > | MIDI note transpose | documented |
| S6 | `tune.range` | `tr` | Function, Function, >, >, > | key map transpose | documented |
| S7 | `tune.sample` | `ts` | Function, Function, >, >, >, > | playback rate transpose | documented |
| S8 | `dump.disk` | `dd` | Function x3 | write memory to a 3.5" disk | documented |
| S9 | `dump.params` | `SP` | Function x3, > | save the panel settings to that disk | documented |
| S10 | `dump.sample` | `Sd` | Function x3, >, > | send a recording, or `AL` for all, by sample dump | documented |
| S11 | `ctrl.enable` | `CE` | Function x4 | controllers on or off | documented |
| S12 | `ctrl.echo` | `EC` | Function x4, > | MIDI echo | documented |
| S13 | `ext.format` | `Fd` | Function x5 | format a 3.5" disk | documented |
| S14 | `ext.filter` | `FL` | Function x5, > | filter tracking limit | documented |
| S15 | `ext.dual` | `do` | Function x5, >, > | dual oscillator mode | documented |
| S16 | `ext.version` | the software version | Function x5, >, >, > | — | documented; its place in the list inferred |
| S17 | `loading` | the format code (`E2`, `P2`, `En`, `Cd`, `UF`, `dP`) | LOAD DISK | — | documented |
| S18 | `service.menu` | a two-digit test number, 00 to 15 | unknown | which test to run | code |
| S19 | `service.test` | the test running; test 00 lights LEDs as keys are pressed | unknown | — | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `patch` | the drives are tried first | none | documented |
| M2 | `patch` | Function | `channel` | | none | documented |
| M3 | `channel` | Function | `tune.pitch` | | none | documented |
| M4 | `tune.*` | > | next | | none | documented |
| M5 | `tune.*` | < | prev | | none | documented |
| M6 | `tune.*` | Function | `dump.disk` | | none | documented |
| M7 | `dump.*` | > | next | | none | documented |
| M8 | `dump.*` | < | prev | | none | documented |
| M9 | `dump.*` | Function | `ctrl.enable` | | none | documented |
| M10 | `ctrl.*` | > | next | | none | documented |
| M11 | `ctrl.*` | < | prev | | none | documented |
| M12 | `ctrl.*` | Function | `ext.format` | | none | documented |
| M13 | `ext.*` | > | next | | none | documented |
| M14 | `ext.*` | < | prev | | none | documented |
| M15 | `ext.*` | Function | `patch` | | none | documented |
| M16 | `patch` | LOAD DISK | `loading` | a disk in a drive | none | documented |
| M17 | `loading` | done | `patch` | | none | documented |
| M18 | `patch` | Function x3 | `dump.disk` | | none | documented |
| M19 | `patch` | Function x4 | `ctrl.enable` | | none | documented |
| M20 | `patch` | Function x5 | `ext.format` | | none | documented |
| M21 | `off` | power-on: the keys read as `0x44` | `service.menu` | which keys is not known (probably two held together) | none | code; inferred (two keys) |
| M22 | `service.menu` | up key (bit 1) | same | the number goes up, to 15 at most | none | code; inferred (which panel key) |
| M23 | `service.menu` | down key (bit 0) | same | the number goes down, to 00 at least | none | code; inferred (which panel key) |
| M24 | `service.menu` | select key (bit 2) | `service.test` | | none | code; inferred (which panel key) |
| M25 | `service.test` | test ends | `service.menu` | | none | code |
| M26 | `service.menu` | exit key (bit 3) | `patch` | start-up RAM rebuilt, then a normal start | none | code; inferred (which panel key) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Make a backup disk | `ext.format` | ENTER with a blank 3.5" disk; then `dump.disk`, ENTER | documented |
| T2 | Keep the panel settings with it | `dump.params` | ENTER | documented |
| T3 | Send all sounds by sample dump | `dump.sample` | step to `AL`, ENTER | documented |
| T4 | Use a Mirage disk with two oscillators | `ext.dual` | on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `ext.format` | a disk that is not blank shows `nb`; a second ENTER erases it | documented |
| K2 | `dump.disk`, `dump.params` | a second ENTER on an `nb` disk overwrites it | documented |
| K3 | an incoming sample dump | clears memory when it starts | documented |
| K4 | `off` | switching off loses memory | documented |
| K5 | `service.test` | the memory tests write patterns over work RAM or sample memory, so loaded sounds are lost; test 15 writes an Oberheim header and 19 bank entries, to a disk by inference | code; inferred (that it writes a disk) |

## Service tests

The menu's table of 16 entries is at `0x415246`, the tests between `0x4142c0` and `0x41518a`. What each touches is
read from the code; what each is for is inferred from that. Nothing here survives power-off except a disk, so only a
test that writes a disk changes anything lasting.

| ID | Test | Touches | Changes | Tag |
|---|---|---|---|---|
| V1 | 00 | the panel: each key toggles an LED; the display latches are written with zero first (whether that blanks or lights the digits is not known) | nothing | code |
| V2 | 01, 02 | work RAM, two blocks: writes an address pattern, reads it back, waits and reads again | work RAM (rebuilt on exit) | code |
| V3 | 03 | the MIDI port's registers: sets them up and sends a test byte | nothing lasting | code; inferred (a loop-back test) |
| V4 | 04 to 08 | sample memory at `0x800000`: write and read-back passes from two starting words | the loaded sounds | code |
| V5 | 09 to 11 | the counter chips at `0xFF8C01`, `0xFF8A01` and `0xFF8801`: each sent a read-back command (`0xEE`), its status checked and its counters cleared | nothing lasting | code; inferred (the fitted 8254s F, E and D, by offset and the command byte) |
| V6 | 12 | the serial-port and floppy registers and the disk latch: resets the floppy controller | nothing lasting | code; inferred (a drive test) |
| V7 | 13 | an interrupt-driven routine also used in normal running, run twice with a wait for a key between | not traced | code |
| V8 | 14 | nothing: returns to the menu | nothing | code |
| V9 | 15 | writes an Oberheim header and 19 bank entries through the disk routines | **a disk, by inference** (19 banks is the HDX-20's layout) | code; inferred (the target) |

## Remote navigation

No. MIDI selects presets and moves samples by the sample dump standard; no message presses a key or reads the
display. The 2.2 code confirms it: the display is write-only latches that no SysEx returns, and the keys are read from
the panel's matrix, which no SysEx feeds ([midi-undocumented.md](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md#H2)) (code).

## Open questions

| ID | Question |
|---|---|
| Q1 | Where Software Version sits among the extended functions in 2.2 |
| Q2 | Which panel keys are the service menu's key bits, and which held at power-on open it |
| Q3 | What service tests 13 and 15 do, and whether 15 writes a floppy or the HDX-20 |
