# Behringer DEQ2496 (Ultracurve Pro)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe). Two hardware versions: V1 (firmware up to 1.4) and V2 (firmware 2.x) |
| I2 | Model(s) covered | the DEQ2496 Ultracurve Pro, **V2 hardware** in full; V1 hardware only for its update file (it is a different processor) |
| I3 | Firmware studied | **2.5** (the last V2 release) read in full; **1.4** (V1) unpacked and identified. All firmware addresses in this folder are for **2.5** |
| I4 | Units examined | one V2 unit running 2.5, over DIN MIDI on 15 Dec 2026: identify, screen dumps, 21 of its 33 menu pages, the edit buffer and all 64 preset slots read; on 17 Dec 2026 every page of all menus but BYPASS, COMPARE and auto-EQ drawn and read from screen dumps; all five self-sent streams switched on and off; value and selector parameters written, read back and restored; direct-mode CCs; a preset stored, read back and recalled; **test tones played through the unit** to name every stream field and measure its compressor and limiter; a power cycle under a steady tone; the power-on logo editor; `62` in NRPN mode |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2002 (documented: [behringer.com](https://behringer.com/en/about)) |
| I8 | Latest official firmware | 2.5 (V2 hardware), 1.4 (V1 hardware) (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | Behringer's SysEx implementation document (V1.4) and the manual's chart, both checked against the code and the unit; several differences | [midi-documented.md](https://wiki.jamtronix.com/deq2496/midi-documented/index.md) |
| S2 | Undocumented MIDI | **the five unknown reply commands named** (self-sent streams), an undocumented "send everything" command, and **the edit buffer's layout mapped**, so every setting can be read back | [midi-undocumented.md](https://wiki.jamtronix.com/deq2496/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the external bus (flash, both SHARCs), the LCD drive, the peripherals the code uses | [hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md) |
| S4 | Boot and firmware update | update format for both hardware versions, the V2 boot stream, and **seven power-on key combinations**, including a factory test and a hidden boot-logo editor | [boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage mapped; settings decoded | [file-formats.md](https://wiki.jamtronix.com/deq2496/file-formats/index.md) |
| S6 | Menu map | complete for every menu page, the questions and the power-on modes; most menu pages seen on a unit, the rest from the code; **a script can open every menu page but auto-EQ, and read the screen** | [menu-map.md](https://wiki.jamtronix.com/deq2496/menu-map/index.md) |

## Main findings

1. **The edit buffer is a full read-back of the unit.** Behringer's document offers no way to read one value; but
   the reply to "request preset 0" carries every setting, and its byte layout is mapped here for every value
   parameter [measured 15 Dec 2026]. Any EQ, dynamics, width, delay or bypass setting can be read over MIDI.
2. **Five self-sent streams**, switched on by writing offset 127 = 1 in a module: meters (`26`), compressor and
   limiter levels and gain reduction (`27`), the selected dynamic-EQ band (`28`), **the 61-band RTA** (`29`, while
   its page is shown) and the **measured input sample rate** (`2A`), each field named and scaled with test tones
   [code; measured 15 Dec 2026]. [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) had listed these as replies of unknown purpose.
3. **`62` makes the unit send every parameter as NRPN messages**, all thirteen modules including those the edit
   buffer lacks, about 300 values [code; measured 15 Dec 2026]. It needs CC mode NRPN, which (like every MIDI switch
   on the UTILITY page) can only be set at the panel [code; measured 15 Dec 2026].
4. **Replies carry the unit's own channel as the device byte**, not `00`; a channel above 15 silences every reply
   [code; measured 15 Dec 2026 (the first)].
5. **A value write (`22`) is ignored unless its channel-mode byte matches the unit's current mode** (dual mono or
   stereo link) [code; measured 15 Dec 2026]. In stereo link, left offsets set both sides and right offsets are ignored, with
   exceptions (DEQ timing and frequency, the right-side GEQ CCs) that set the right side alone [measured 15 Dec 2026].
6. **The NRPN layout differs from the document's chart**: CC 99 is the module, CC 98 the offset, CC 6/38 the value,
   and CC 38 commits the write [code].
7. **The flash-write command (`34`) is accepted by the running application**, not only by the boot loader [code].
8. **Power-on keys**: GEQ+PEQ+DEQ runs a factory hardware test, WIDTH+FBD+DYN the audio tests, PAGE opens a
   **boot-logo editor** that sends the logo out as a ready-to-flash SysEx file (a logo backup from the unit itself),
   METER turns off the front LED meter [code; measured 15 Dec 2026 (the logo editor and its dump)].
9. **Settings save themselves to flash** a few seconds after a change, so MIDI edits survive power-off [code;
   measured 15 Dec 2026]. Power-cycling the unit in a signal chain costs a 2–3 ms gap and no click [measured 15 Dec 2026].
10. **V1 and V2 hardware are different machines**: V2 is a Blackfin, V1 an ARM; they share the MIDI protocol but
   not firmware [code].

## Sources

[sources.md](https://wiki.jamtronix.com/deq2496/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
