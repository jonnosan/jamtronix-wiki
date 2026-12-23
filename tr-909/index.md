# Roland TR-909 (Rhythm Composer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (owner's manual dated Dec 1983) |
| I2 | Model(s) covered | the TR-909: seven analog voices (BD, SD, three toms, RS, HC) and four 6-bit PCM voices (closed/open hi-hat, crash, ride), a 16-step sequencer with two battery-backed banks, an M-64C cartridge slot, tape sync, DIN sync in, MIDI IN and two MIDI OUTs |
| I3 | Firmware studied | the 8 KB program ROM in two builds: **v1.0** and **v4.0** (the bulletin-100236 update, Feb 1985). Addresses in this folder are hexadecimal and are for **v4.0** unless marked v1 |
| I4 | Units examined | **no unit examined.** The TR-909 was read for comparison with the TR-707; everything here is an off-line read of the two images, Roland's documents and other people's work. Nothing was sent to a unit, and **nothing here is "measured"** |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1983 (documented: [Roland](https://www.roland.com/us/roland-50th-anniversary/1980s/)) |
| I8 | Latest official firmware | v4.0 (February 1985) (documented) |

Its voices are also modelled in software by the [TR-8](https://wiki.jamtronix.com/tr-8/index.md).

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the service notes' MIDI implementation, the owner's manual and the chart restated; the code differs from them in five places | [midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md) |
| S2 | Undocumented MIDI | SysEx is the bank dump only; its undocumented details (cartridge dump, blocks in any order, load mode stays open); a software thru that passes SysEx; **no remote panel** | [midi-undocumented.md](https://wiki.jamtronix.com/tr-909/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU, chips, the whole address map, port roles, on-chip RAM variables, panel scan and voice timing | [hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md) |
| S4 | Boot and firmware update | the reset sequence, a **test-cartridge boot hook**, the power-on keys, the versions, and every v1.0 → v4.0 code difference; updates are ROM swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the battery-RAM bank layout byte by byte, the M-64C cartridge, and the tape format | [file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md) |
| S6 | Menu map | complete for the panel, from the manual and the code; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/tr-909/menu-map/index.md) |

## How far it was checked

The firmware was read in two topics. The **boot, test-hook and MIDI-receive** findings were read twice: a second,
adversarial read checked each claim against the listings, the ROM bytes and the documents, and what is written
here is what survived it; one point stayed uncertain and is marked unverified. The **data model, cartridge,
SysEx bank-dump details, tape, sequencer timing and the v1.0 → v4.0 comparison** were read once: their tags are
the first read's, with no second opinion. The second read did rebuild v1.0's factory bank and decode a public
`.syx` independently, and both came out byte-identical to the first read's.

## Main findings

1. **A signed-ROM-cartridge boot hook.** At reset the firmware calls `6000` (the cartridge window) when a
   cartridge is sensed, its last two bytes read `96 69`, and a write of `FF` to `6000` does not read back, so the
   cartridge is ROM, not an M-64C's RAM. On return it resumes the boot past the voice-latch init. No Roland
   document mentions it; no MIDI path reaches it [code, `034A`–`0369`; that it is a factory test cartridge is
   inferred, and [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md)
   calls it one too, reported]. No such cartridge is known.
2. **Non-Roland SysEx is passed to MIDI OUT**, which the service notes (p.15) say does not happen. The software
   thru copies every channel message, and every SysEx except the 909's own dump opcodes, to MIDI OUT. The two gate
   bits that could stop it are set by no instruction in v1.0 or v4.0, and on-chip RAM is cleared at reset [code].
   *Caveat:* no indirect write to those bits was found, but one is not fully excluded; and it was not tried on a
   unit. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md)
   repeats the service notes' line and did not test it.
3. **v4.0 ignores MIDI System Reset**, which the chart and the service notes list as received: it only echoes it.
   **v1.0 reboots on it**, a remote cold reset over MIDI [code].
4. **The documented factory-pattern reload (TRACK 1 + PATTERN 1 at power-on) does nothing on v4.0**: the loader is
   a bare return and its data area is erased. v1.0 has both [code].
5. **AN1 is read as the cartridge sense**, where the service notes list AN1 as unused [code].
6. **The SysEx bank dump does more than documented**: a dump includes the M-64C cartridge when the 909 is
   playing from it; blocks load singly and in any order; and the load mode stays open after one handshake
   [code, read once; that later blocks are accepted while running is inferred].
7. **No remote panel**: no message reads the display, LEDs or keys, and none injects a key [code].
8. **The bank byte layout, the cartridge handling and the tape format are decoded** (see
   [file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md)) [code, read once].
9. **v1.0 → v4.0**: 44 code regions differ, all in clock, transport and MIDI-out handling, plus the removed
   factory loader. Which change is bulletin 100236's fix for an F8 just after Start is **unverified**: two candidates
   fit [code; the effects inferred].

### Standing goals

| ID | Goal | State |
|---|---|---|
| G1 | Factory / test / service modes | **present, hardware only**: the test-cartridge hook (finding 1), two documented power-on keys (one a no-op on v4.0), and on v1.0 a reboot on System Reset. No self-test and no RAM check [code] |
| G2 | Remote panel: read the screen | **absent** [code] |
| G3 | Remote panel: inject a key | **absent**: received Start/Continue/Stop post transport requests only [code] |
| G4 | Anything else undocumented | **present**: the SysEx thru, the System Reset change, the AN1 cartridge sense, the dump details, the byte layouts, and the v1.0/v4.0 differences [code]. Details in [midi-undocumented.md](https://wiki.jamtronix.com/tr-909/midi-undocumented/index.md#standing-goals) |

## Sources

[sources.md](https://wiki.jamtronix.com/tr-909/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Compared with the TR-707 and TR-808

The three machines are compared row by row in
[compare-tr-707-808-909.md](https://wiki.jamtronix.com/tr-707/compare-tr-707-808-909/index.md) (hardware generation, memory map, data model,
timing, MIDI, storage, service modes and remote panel). The other two folders are [TR-707](https://wiki.jamtronix.com/tr-707/index.md) and
[TR-808](https://wiki.jamtronix.com/tr-808/index.md).
