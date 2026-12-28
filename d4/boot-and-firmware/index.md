# Alesis D4 and DM5: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | D4 program | one 27C512 EPROM at U5, in a 28-pin socket | 1.00 (pre-production), 1.01 to 1.04 | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=16)) |
| V2 | DM5 program | the software EPROM at U15; the parts list has one 28-pin DIP socket, its position not given | 1.01 | documented |

Alesis published no image or update file.

### Software history

| ID | Version | Date | What changed | Tag |
|---|---|---|---|---|
| H1 | D4 1.01 | 15 Sep 1991 | first production release; drumset names changed from 1.00 | documented |
| H2 | D4 1.02 | 13 Dec 1991 | flam and roll trigger fix; trigger TYPE replaced by crosstalk, decay and noise floor on a new page, with a velocity curve; non-destructive RAM test; lower self-test trigger threshold; trigger 9 note on most presets; better voice stealing; real-time bytes inside SysEx ignored; new trigger dump `05`; System Info request no longer sends the whole memory; Display Message `04` fixed | documented |
| H3 | D4 1.03 | 2 Jan 1992 | voice allocation dropout fixed; note selection on triggers 3, 7, 11 fixed | documented |
| H4 | D4 1.04 | 19 Mar 1992 | crash on a flurry of notes with SINGLE or GROUP voices fixed; SysEx timeout 250 ms (from 80 ms); MIDI BUFFER OVERFLOW shown correctly; lower self-test trigger threshold | documented |
| H5 | DM5 1.01 | 22 Sep 1995 | first production release | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the reset circuit holds the CPU and shuts the SRAM's chip enable until the raw supply is steady (and again when it falls below about 7.2 V) | documented |
| B2 | the quiet power-up circuit keeps the outputs off until reset ends | documented |
| B3 | the unit sends its Universal identity reply (version and revision) on MIDI OUT | documented |
| B4 | the DM5 comes up in the last drum set and page used | documented |
| B5 | the software version shows in DRUM SET mode with both cursor buttons pressed together | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **MIDI + DRUMSET** (D4) | self test: RAM, ROM checksum, LEDs, MIDI loop-back (needs a cable OUT to IN), output levels, triggers, buttons, DAC trim; MIDI steps on | the RAM test was destructive before 1.02 | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=12)) |
| K2 | **OUTPUT + VOICE** (D4 and DM5; release at once on the DM5) | clears memory and reinitialises: drum sets, MIDI and trigger settings to defaults, the edit buffer | yes | documented |
| K3 | **DRUMSET + GROUP** (DM5) | Individual Test mode: the VALUE dial picks a test, STORE runs it, MIX + OUTPUT leaves | not stated | documented |
| K4 | **DRUMSET + MIDI** (DM5) | All Test mode: every test in turn | not stated | documented |

The DM5's tests, in order: ROM, RAM, each LED, all LCD pixels, switches and encoder (end with both cursors), MIDI
loop-back, the four outputs (OUTPUT steps), the 12 trigger inputs one at a time with a cable from MAIN LEFT (never all
at once) (documented). Not at power-on: DRUM SET held with PREVIEW plays the demo, any button stops it (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no loader, no update SysEx, no card. A newer version is a new EPROM at U5 {U15} | inferred |
| U2 | back up first: the System (All) dump (MIDI page 5 on the DM5) or a request for each structure ([X10](https://wiki.jamtronix.com/d4/midi-documented/index.md#X10)) | documented |
| U3 | after a new EPROM, reinitialise (K2) if the unit misbehaves; this clears memory, so reload the backup | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the DM5's EPROM is socketed on every board, and its size |
| Q2 | DM5 versions after 1.01 |
| Q3 | Whether a D4 EPROM runs on a DM5 board or the reverse (the D56IFT changes the memory map, so unlikely) |
