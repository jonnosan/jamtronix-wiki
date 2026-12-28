# Waldorf Microwave: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Microwave I OS | two socketed 27512 EPROMs, low and high byte; on later digital boards (after a redesign) the low and high positions are swapped | 1.0, 1.25 (SysEx addenda), 2.00 of 1 March 1994, the last; issued as EPROM sets | documented (service documentation, SysEx 2.00); last reported ([Wikipedia](https://en.wikipedia.org/wiki/Waldorf_Music)) |
| V2 | Microwave I with OS 2.0 | some digital boards crash with 2.0 (a black bar on the display) until address lines A1–A4 of the 68000 are terminated with two resistor networks | | documented (service documentation) |
| V3 | Microwave II/XT/XTk OS | flash, MX29F400, 512 KB, holding a 256 KB OS image (mapped at `100000`–`13FFFF`) and the presets; one OS for all three, the hardware detected | 2.0x to 2.16 (SysEx document), 2.18 (manual, August 1999), 2.33 the last | documented; flash part reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)); 2.33 reported ([altstrument](https://altstrument.org/devices/waldorf-microwave-xt/)) |
| V4 | Waldorf's distribution | the Microwave II update is a MIDI file on Waldorf's legacy page ([waldorfmusic.com](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/)); not linked from here | | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Microwave I: the display shows a welcome message, then plays | documented (service documentation) |
| B2 | Microwave II: the adapter puts it in standby; the Power button starts it; the display shows the OS version and its build date, then the sound | documented |
| B3 | Microwave II: the 68331 boots from flash at `100100`, copies the image into RAM, then streams the DSP program through the host port: the DSP's bootstrap takes a 256-word loader at P:`0100`, which takes chunks (P, X, Y, X and Y interleaved, jump) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| B4 | Microwave II: with the voice expansion, all three DSPs get the same program; a test value sent round their ring at boot tells them apart | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| B5 | Microwave II: switching off is holding Power through a ten-second countdown | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **Mode** held at power-on (Microwave I), released at the welcome message | service mode, after a warning that it will destroy stored data and OK: software version, run-time hours, memory init and test, key test, LED test, MIDI loop test, voice test, filter tuning | the memory test re-initialises sound RAM; it needs a card in the slot or the OS crashes; back up to a card first | documented (service documentation) |

No power-on keys are documented for the Microwave II; [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) reports that the stock OS has a power-up front-panel test, which it removes.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Microwave I: replace both EPROMs, notches toward the inside; a blank display afterwards means swapped or bent chips | documented (service documentation) |
| U2 | Microwave II: play the update MIDI file into MIDI In, MIDI clock and time code off; no receive mode. The display reads Receiving System Update, then Updating System | documented |
| U3 | Microwave II: the unit must stay on while it writes: losing power then can leave it beyond repair | documented |
| U4 | XTk: only OS 2.18 or later; an older file can ruin it for good | documented |
| U5 | Microwave II: the Dump menu's System item sends the running OS out of MIDI Out, to update another unit or to record | documented |
| U6 | An update replaces the OS only: sounds, multis, wavetables and globals stay | reported ([altstrument](https://altstrument.org/firmware/waldorf-microwave-xt/tallent-edition)) |
| U7 | Custom OS: [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) patches Waldorf's 2.33 file in a browser page; the result is played in as U2, and Waldorf's file played again restores the stock OS | reported ([altstrument](https://altstrument.org/firmware/waldorf-microwave-xt/tallent-edition)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Microwave II's flash keeps a boot block that survives a failed write (the part is a top-boot-block type) |
| Q2 | The Microwave I's memory map and the ASIC's registers |
| Q3 | The keys, if any, that start the Microwave II's front-panel test |
