# Alesis SR-16: menu map

For the software described in the [SR-16 reference manual, Rev C](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)
(its example shows 1.00). Complete at the level of the four function menus and their pages; pattern recording, copy and
erase prompts are summarised. Every row is from the manual; button names as printed, and as listed by the
[MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp). Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 12 pads | play sounds; pick a pad on editing pages | notes, with DRUM IN on | documented |
| C2 | PLAY, STOP | transport; STOP tapped also sets the tempo | MIDI Start, Stop, with CLOCK IN on | documented |
| C3 | A, B, FILL | pattern variation; FILL also reads the version in the Backup menu | none | documented |
| C4 | PATTERN/SONG, PRESET/USER, PERFORM/COMPOSE | modes; each press toggles | none | documented |
| C5 | DRUM SET, RECORD SETUP, MIDI SETUP, BACKUP | function menus; the same button again leaves | none | documented |
| C6 | TEMPO/PAGE UP, TEMPO/PAGE DOWN | tempo; pages inside a function menu | none | documented |
| C7 | COPY, ERASE | held with other keys for copy and erase, including the SysEx sends | none | documented |
| C8 | Number keys 0–9, INC, DEC | values | none | documented |
| C9 | VOLUME knob | master level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: power-on
    pattern --> song: PATTERN/SONG
    song --> pattern: PATTERN/SONG
    pattern --> compose: PERFORM/COMPOSE
    pattern --> record: RECORD SETUP
    pattern --> drumset: DRUM SET
    pattern --> midi: MIDI SETUP
    pattern --> backup: BACKUP
    pattern --> demo: PATTERN/SONG+PLAY
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern` | PATTERN, the pattern's number, A or B, preset or user, its name | (home) | play, A/B/fill | documented |
| S2 | `song` | SONG and the song number | PATTERN/SONG | | documented |
| S3 | `compose` | COMPOSE: the pattern records as it loops | PERFORM/COMPOSE | | documented |
| S4 | `demo` | the demo song playing | PATTERN/SONG+PLAY | | documented |
| S5 | `record.quantize` | QUANTIZE SELECT | RECORD SETUP, TEMPO/PAGE UP to page | | documented |
| S6 | `record.swing` | SWING SELECT | RECORD SETUP, TEMPO/PAGE UP to page | | documented |
| S7 | `record.click` | CLICK SELECT | RECORD SETUP, TEMPO/PAGE UP to page | | documented |
| S8 | `record.click-vol` | CLICK VOL | RECORD SETUP, TEMPO/PAGE UP to page | | documented |
| S9 | `record.velocity` | VELOCITY | RECORD SETUP, TEMPO/PAGE UP to page | one of 11 curves | documented |
| S10 | `record.length` | LENGTH | RECORD SETUP, TEMPO/PAGE UP to page | beats at the end | documented |
| S11 | `record.start` | the beginning-length page | RECORD SETUP, TEMPO/PAGE UP to page | beats at the start | documented |
| S12 | `record.offset` | OFFSET | RECORD SETUP, TEMPO/PAGE UP to page | | documented |
| S13 | `record.step` | STEP MODE | RECORD SETUP, TEMPO/PAGE UP to page | step editing | documented |
| S14 | `record.name` | NAME | RECORD SETUP, TEMPO/PAGE UP to page | | documented |
| S15 | `drumset.select` | DRUMSET SELECT | DRUM SET, TEMPO/PAGE UP to page | 00–49 | documented |
| S16 | `drumset.sound` | a pad's sound | DRUM SET, TEMPO/PAGE UP to page | | documented |
| S17 | `drumset.volume` | VOLUME | DRUM SET, TEMPO/PAGE UP to page | 00–99 | documented |
| S18 | `drumset.panning` | PANNING | DRUM SET, TEMPO/PAGE UP to page | | documented |
| S19 | `drumset.tuning` | TUNING | DRUM SET, TEMPO/PAGE UP to page | | documented |
| S20 | `drumset.asn-mode` | ASN MODE | DRUM SET, TEMPO/PAGE UP to page | triggering mode | documented |
| S21 | `drumset.output` | OUTPUT | DRUM SET, TEMPO/PAGE UP to page | 1 Main, 2–0 Aux | documented |
| S22 | `drumset.save` | SAVE SET | DRUM SET, TEMPO/PAGE UP to page | | documented |
| S23 | `drumset.set-mode` | SET MODE | DRUM SET, TEMPO/PAGE UP to page | manual drum set override | documented |
| S24 | `midi.channel` | MIDI CH | MIDI SETUP, TEMPO/PAGE UP to page | 1–16, 00 omni | documented |
| S25 | `midi.drum-in` | DRUM IN | MIDI SETUP, TEMPO/PAGE UP to page | OFF, ON V1, ON V2 | documented |
| S26 | `midi.drum-out` | DRUM OUT | MIDI SETUP, TEMPO/PAGE UP to page | | documented |
| S27 | `midi.note` | NOTE with a note and pad | MIDI SETUP, TEMPO/PAGE UP to page | | documented |
| S28 | `midi.clock-in` | CLOCK IN | MIDI SETUP, TEMPO/PAGE UP to page | | documented |
| S29 | `midi.clock-out` | CLOCKOUT | MIDI SETUP, TEMPO/PAGE UP to page | | documented |
| S30 | `midi.thru` | MIDITHRU | MIDI SETUP, TEMPO/PAGE UP to page | | documented |
| S31 | `midi.program` | PRG CHNG | MIDI SETUP, TEMPO/PAGE UP to page | | documented |
| S32 | `midi.note-map` | NOTE MAP | MIDI SETUP, TEMPO/PAGE UP to page | NORMAL or MULTI-DRUMSET | documented |
| S33 | `backup.send-midi` | SEND OUT MIDI? | BACKUP, TEMPO/PAGE UP to page | | documented |
| S34 | `backup.store-tape` | STORE TO TAPE? | BACKUP, TEMPO/PAGE UP to page | | documented |
| S35 | `backup.verify-tape` | VERIFY TAPE? | BACKUP, TEMPO/PAGE UP to page | | documented |
| S36 | `backup.load-tape` | LOAD IN TAPE? | BACKUP, TEMPO/PAGE UP to page | | documented |
| S37 | `backup.load-pattern` | LOAD IN PATT | BACKUP, TEMPO/PAGE UP to page | | documented |
| S38 | `backup.load-song` | LOAD IN SONG | BACKUP, TEMPO/PAGE UP to page | | documented |
| S39 | `backup.free-mem` | FREE MEM and a percentage | BACKUP, TEMPO/PAGE UP to page | | documented |
| S40 | `backup.version` | VERSION and the number | BACKUP, FILL | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `pattern` | | none | documented |
| M2 | `off` | power-on: PLAY+ERASE | `pattern` | hold three seconds; memory cleared | none | documented |
| M3 | `pattern` | PATTERN/SONG | `song` | | none | documented |
| M4 | `song` | PATTERN/SONG | `pattern` | | none | documented |
| M5 | `pattern`, `song` | PERFORM/COMPOSE | `compose` | | none | documented |
| M6 | `compose` | PERFORM/COMPOSE | `pattern` | | none | documented |
| M7 | `pattern` | PATTERN/SONG+PLAY | `demo` | | none | documented |
| M8 | `demo` | STOP | `pattern` | | none | documented |
| M9 | `pattern`, `song`, `compose` | RECORD SETUP | `record.quantize` | page 1 | none | documented; that it opens on page 1 inferred |
| M10 | `pattern`, `song`, `compose` | DRUM SET | `drumset.select` | page 1 | none | documented; that it opens on page 1 inferred |
| M11 | `pattern`, `song`, `compose` | MIDI SETUP | `midi.channel` | page 1 | none | documented; that it opens on page 1 inferred |
| M12 | `pattern`, `song`, `compose` | BACKUP | `backup.send-midi` | page 1 | none | documented; that it opens on page 1 inferred |
| M13 | `record.*`, `drumset.*`, `midi.*`, `backup.*` | TEMPO/PAGE UP | next | | none | documented |
| M14 | `record.*`, `drumset.*`, `midi.*`, `backup.*` | TEMPO/PAGE DOWN | prev | | none | documented |
| M15 | `backup.*` | FILL | `backup.version` | | none | documented |
| M16 | `record.*` | RECORD SETUP | back | | none | documented |
| M17 | `drumset.*` | DRUM SET | back | | none | documented |
| M18 | `midi.*` | MIDI SETUP | back | | none | documented |
| M19 | `backup.*` | BACKUP | back | | none | documented |
| M20 | `backup.send-midi`, `backup.store-tape`, `backup.verify-tape`, `backup.load-tape`, `backup.load-pattern`, `backup.load-song` | PLAY | same | starts the transfer; STOP cancels | none | documented |
| M21 | any | MIDI SysEx from another SR-16 | `song` | always; playback stops and song 99 is selected | an SR-16 dump | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `backup.send-midi` | PLAY | documented |
| T2 | Restore from a computer | `pattern` | send the dump; it loads by itself | documented |
| T3 | Read the version | `backup.version` | read it | documented |
| T4 | Use it as a sound module | `midi.clock-in` | OFF; DRUM IN ON; NOTE MAP as needed | documented |
| T5 | Check free memory | `backup.free-mem` | read it | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | erases all user patterns, songs and drum sets | documented |
| K2 | M21 | a received dump replaces memory with no question asked | documented |
| K3 | `backup.load-tape` | replaces memory; a cancelled load leaves it partly loaded | documented |

## Remote navigation

No. MIDI can play pads, select drum sets by program change and run the sequencer, and a received dump replaces memory,
but no documented message presses a button or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a function menu always opens on page 1, as assumed in M9–M12, or on the last page used |
| Q2 | The exact screen text of the record-setup start page and the drum-set sound page |
| Q3 | The steps of the copy and erase prompts, and which send SysEx |
