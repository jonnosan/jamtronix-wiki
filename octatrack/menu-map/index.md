# Elektron Octatrack: menu map

The main screens and menus at page level, for OS 1.40, from Elektron's manual (OS 1.40A); **nothing was watched on a
unit and no firmware was read.** The track parameter pages, the audio editor and the many sub-pages are grouped;
the manual lists their parameters. The manual covers the MKI panel; the MKII keeps the same functions with some keys
relabelled (inferred).

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route octatrack STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | FUNCTION | held, gives another key its second function (printed in red); held at power-on, the startup menu | none | documented |
| C2 | ENTER/YES, EXIT/NO | enter or confirm; close any menu or window | none | documented |
| C3 | Arrow keys | move in menus; LEFT/RIGHT with no menu open nudge the tempo | none | documented |
| C4 | TRACK 1–8 | focus a track; FUNCTION + TRACK mutes it; CUE + TRACK cues it | CC 49 (mute), 51 (cue) | documented |
| C5 | Track parameter keys (playback/SRC, AMP, LFO, FX1, FX2) | the five MAIN pages of the active track; FUNCTION + key, or a double press, the SETUP page | CCs 16–45 set the parameters | documented |
| C6 | MIXER | the mixer menu; FUNCTION + MIXER, the project menu | none | documented |
| C7 | MIDI | toggles MIDI mode (the MIDI sequencer); FUNCTION + MIDI, the parts menu | none | documented |
| C8 | PATTERN, BANK + TRIG | select pattern, bank; FUNCTION + PATTERN, arranger mode; FUNCTION + BANK, the context menu of the screen in view | program change selects the pattern | documented |
| C9 | TEMPO | the tempo menu; FUNCTION held, tapped repeatedly, taps the tempo | clock in | documented |
| C10 | REC, PLAY, STOP | grid record on/off, live record with PLAY, transport; with FUNCTION: copy, clear, paste | notes 33–35, Start, Stop | documented |
| C11 | SCENE A, SCENE B + TRIG; crossfader | assign scenes and morph between them | CC 55, 56, 48 | documented |
| C12 | AUDIO RECORD (AB, CD) | sample into the active track's recorder | CC 52–54, notes 60–71 | documented |
| C13 | PATTERN PAGE | the page edited; FUNCTION + PATTERN PAGE, the scale setup menu | none | documented |
| C14 | TRIG 1–16 | trigs, selections; in the startup menu, the choices | notes (trig mode dependent) | documented |
| C15 | DATA ENTRY knobs A–F, LEVEL | parameter values; FUNCTION + LEVEL, main volume | CCs | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> startup: FUNCTION held at power-on
    off --> audio: power
    startup --> audio: TRIG 5
    startup --> test_mode: TRIG 1
    startup --> midi_upgrade: TRIG 3
    audio --> midi: MIDI
    midi --> audio: MIDI
    audio --> project: FUNCTION+MIXER
    project --> audio: EXIT/NO
    audio --> mixer: MIXER
    mixer --> audio: EXIT/NO
    audio --> arranger: FUNCTION+PATTERN
    audio --> parts: FUNCTION+MIDI
    audio --> tempo: TEMPO
    audio --> track_params: AMP
    audio --> recording: FUNCTION+AUDIO REC AB
```

## States

### Startup menu

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `startup` | the startup menu: a choice on each of TRIG 1–5 | power-on: FUNCTION | nothing | documented |
| S2 | `test-mode` | the hardware self test | power-on: FUNCTION, TRIG 1 | nothing; checks the hardware | documented |
| S3 | `midi-upgrade` | READY TO RECEIVE MIDI UPGRADE, then progress on the TRIG LEDs | power-on: FUNCTION, TRIG 3 | waits for an OS over MIDI | documented |
| S4 | `send-upgrade` | the OS being sent | power-on: FUNCTION, TRIG 4 | sends this unit's OS out of MIDI OUT | documented |

### Main screens

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `audio` | the audio tracks: active track, part, pattern, machine | (home) | the sequencer and the sound of the active track | documented |
| S6 | `midi` | the MIDI tracks; the active track's channel under the part name | MIDI | the MIDI sequencer | documented |
| S7 | `mixer` | inputs AB/CD, headphones mix | MIXER | input levels and routing; mute and solo on the TRIG keys | documented |
| S8 | `tempo` | the BPM | TEMPO | tempo, nudge | documented |
| S9 | `arranger` | the arrangement rows | FUNCTION+PATTERN | arrangement play; FUNCTION + BANK opens its menu (edit, rename, change, chain, clear, save, reload) | documented |
| S10 | `parts` | the four parts of the bank | FUNCTION+MIDI | part select, edit, reload | documented |
| S11 | `track-params.page` | a track parameter MAIN or SETUP page | AMP | the machine's playback, amp, LFOs, two effects | documented |
| S12 | `recording.page` | RECORDING SETUP 1 or 2 of the active track | FUNCTION+AUDIO REC AB | the recorder's sources and behaviour; recorder trigs; FUNCTION + AUDIO REC CD opens SETUP 2 | documented |

### Project menu (FUNCTION + MIXER)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S13 | `project.project` | PROJECT | FUNCTION+MIXER | load, save, change projects and sets | documented |
| S14 | `project.system` | SYSTEM | FUNCTION+MIXER, DOWN | USB disk mode, OS upgrade, date and time, personalise, card tools, status | documented |
| S15 | `project.control` | CONTROL | FUNCTION+MIXER, DOWN x2 | audio, input, sequencer, MIDI sequencer, memory, metronome | documented |
| S16 | `project.midi` | MIDI | FUNCTION+MIXER, DOWN x3 | control (CC and note maps), sync, channels, turbo | documented |
| S17 | `submenu` | the sub-pages of the menu chosen | FUNCTION+MIXER, ENTER/YES | the settings listed above | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `audio` | the last project loads | none | documented |
| M2 | `off` | power-on: FUNCTION | `startup` | held while powering up | none | documented |
| M3 | `startup` | TRIG 1 | `test-mode` | | none | documented |
| M4 | `startup` | TRIG 2 | `startup` | EMPTY RESET: clears the battery-backed RAM | none | documented; inferred (where it ends) |
| M5 | `startup` | TRIG 3 | `midi-upgrade` | | none | documented |
| M6 | `startup` | TRIG 4 | `send-upgrade` | the receiving unit must already be in `midi-upgrade` | none | documented |
| M7 | `startup` | TRIG 5 | `audio` | EXIT: normal start | none | documented |
| M8 | `audio` | MIDI | `midi` | | none | documented |
| M9 | `midi` | MIDI | `audio` | | none | documented |
| M10 | `audio`, `midi` | MIXER | `mixer` | | none | documented |
| M11 | `audio`, `midi` | TEMPO | `tempo` | | none | documented |
| M12 | `audio`, `midi` | FUNCTION+PATTERN | `arranger` | | none | documented |
| M13 | `audio`, `midi` | FUNCTION+MIDI | `parts` | | none | documented |
| M14 | `audio`, `midi` | AMP | `track-params.page` | any of the five keys; FUNCTION + key for SETUP | none | documented |
| M15 | `audio` | FUNCTION+AUDIO REC AB | `recording.page` | SETUP 1 of the active track | none | documented |
| M16 | `audio`, `midi` | FUNCTION+MIXER | `project.project` | | none | documented |
| M17 | `project.*` | DOWN | next | | none | documented |
| M18 | `project.*` | UP | prev | | none | documented |
| M19 | `project.*` | ENTER/YES | `submenu` | RIGHT also enters | none | documented |
| M20 | `submenu` | EXIT/NO | back | | none | inferred |
| M21 | `project.*`, `mixer`, `tempo`, `parts`, `track-params.page`, `recording.page` | EXIT/NO | `audio` | any window closes with EXIT/NO | none | documented; inferred (returns to the track view) |
| M22 | `arranger` | FUNCTION+PATTERN | `audio` | | none | inferred |
| M23 | `audio` | PATTERN+TRIG | same | selects the pattern | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channels | `project.midi` | ENTER/YES, CHANNELS | documented |
| T2 | Follow external clock | `project.midi` | ENTER/YES, SYNC: clock and transport receive | documented |
| T3 | Update the OS from the card | `project.system` | ENTER/YES, OS UPGRADE | documented |
| T4 | Update the OS over MIDI | `midi-upgrade` | send the `.syx` with Elektron's Transfer software, DIN only | documented |
| T5 | Run the self test | `test-mode` | | documented |
| T6 | Mount the card on a computer | `project.system` | ENTER/YES, USB DISK MODE | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M4 | EMPTY RESET clears every unsaved pattern and part in the battery-backed RAM; the card is untouched | documented |
| K2 | `midi-upgrade` | the OS is rewritten; after an upgrade the OS may update the boot loader too, so don't switch off until it has started | documented |
| K3 | `project.system` | OS UPGRADE rewrites the OS; card tools can erase the card | documented |
| K4 | `test-mode` | what the test does beyond checking is not documented | inferred |

## Remote navigation

No. Notes and CCs reach the sequencer, the tracks, scenes and the recorders (and CC 61 asks for a dump of the audio
CCs), but nothing documented opens a page, presses a key or reads the screen. The browser emulator
[timhastie/octa-panel](https://github.com/timhastie/octa-panel) has a virtual panel for mod testing, not for a real unit
(reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | Where EMPTY RESET ends (back in the startup menu or a normal start) |
| Q2 | What TEST MODE shows, page by page |
