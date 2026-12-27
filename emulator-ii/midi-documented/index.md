# Emulator II: documented MIDI implementation

What E-mu's owner's manual and service manual say, restated. No MIDI implementation chart or SysEx document for this model was found.

## Sources

The EII+ owner's manual as restored by the Emulator Archive in 2002, covering the EII, EII+ and EII+HD up to
operating system 3.1, read in the online copy at [manualslib.com](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html); E-mu's 1985
[service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual) for the MIDI hardware and its test. Details in [sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md).

## Conventions

| ID | Item | Value | Source | Tag |
|---|---|---|---|---|
| N1 | Where MIDI settings live | in each preset; different presets can use different channels | [owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126) | documented |
| N2 | Basic channel | 1–16, default 1; the preset sends and receives on it | [owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126) | documented |
| N3 | Receive mode | off (ignores MIDI), omni (any channel, the default), poly (the basic channel only) | [owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126) | documented |
| N4 | SysEx | none documented in the owner's manual or the service manual | — | documented (by absence) |
| N5 | Hardware | MIDI in through a 6N138 opto-isolator, in and out on the SCN2651 USART that also serves RS-232, interrupting the main CPU | [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual) | documented |
| N6 | Controllers on the specification sheet | continuous sources: left wheel, right wheel, pedal and MIDI controls A, B and C; footswitch sources 1 and 2. Destinations: pitch, filter cutoff, level, LFO to pitch, cutoff and level, attack rate; footswitches to sequencer control, sustain, release, sostenuto, preset advance or sample | [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual) | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on and off, velocity | played and sent; never more than eight notes at once, whatever the mode | [owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html) | documented |
| D2 | Program change | sent and received when the preset's patch-change setting is on | [owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127) | documented |
| D3 | Local control | an internal setting: off parts the keyboard from the sound while it still sends MIDI | [owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127) | documented |
| D4 | System reset (`FF`) | **sent** on request from MIDI set-up, to reset other instruments; not received, since the unit starts empty until a disk is booted | [owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127) | documented |
| D5 | MIDI mode 4 (mono) | treated as the multitimbral mode | [owner's manual, MIDI supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html) | documented |
| D6 | Controllers | wheels, pedals and incoming MIDI controllers can be routed to filter cutoff and to LFO depth | [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii) | reported |
| D7 | Sequencer sync | the eight-track sequencer and arpeggiator follow MIDI, SMPTE, or a click of 24, 48 or 96 to the quarter note | [owner's manual, introduction](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13) | documented |
| D8 | Supermode (OS 3.1) | receives on eight MIDI channels into eight presets at once, by a map made from blank sequencer tracks (each track hears two channels: 1 and 9, 2 and 10, and so on); only while the sequencer module is active and not running; no controllers. 3.1 also maps program change 1 to preset 1 (an offset of one before), on an EII+ toggles the double-memory banks on program change 0, and stops echoing preset changes to MIDI Out | [E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf) | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Two things changed over the model's life and are worth checking on any unit:

| ID | Item | What the sources say | Tag |
|---|---|---|---|
| X1 | MIDI on the first units | fitted, but not working fully on a 1984 review unit; full MIDI promised for the first UK batch | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| X2 | Multitimbral MIDI mode | among the additions up to late 1987 | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| X3 | MIDI software update | E-mu issued a hardware change order to let a new MIDI software update run (on the USART and its resistors), from board serial 26; earlier boards need it | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| X4 | E-mu's MIDI test | loop MIDI Out to In, hold keys, pull the cable: the notes must keep sounding (the unit plays its own echoed notes) | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); inferred (why) |
