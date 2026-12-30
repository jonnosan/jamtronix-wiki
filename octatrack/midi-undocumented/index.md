# Elektron Octatrack: undocumented MIDI

**We have read no firmware for this device.** Elektron publishes no SysEx specification, and the MIDI behaviour
others have added comes from mods, not from the stock OS.

## Summary

- Stock OS: nothing undocumented is reported by the projects we found. [mxldyn/octamax](https://github.com/mxldyn/octamax), which decompiled the MKII's OS 1.40C, reports SysEx only as the OS transport, and no editor or remote-panel command set (reported).
- Against the usual targets, stock: **test mode**: present, by keys at power-on (documented, [boot-and-firmware.md](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md)); **screen read** and **button press** over MIDI: none known, and none found in [mxldyn/octamax](https://github.com/mxldyn/octamax)'s decompilation (reported); Elektron's manual documents none.
- Mods add MIDI features: USB MIDI and audio ([sambanks/octabam](https://github.com/sambanks/octabam), [timhastie/octatrick](https://github.com/timhastie/octatrick)), MIDI scene locks ([bkkbrls-del/midisc](https://github.com/bkkbrls-del/midisc)), MIDI-track scales ([theremoteviewer/octa-passos](https://github.com/theremoteviewer/octa-passos)) (reported).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | OS SysEx | the `.syx` OS is the same `ELEK` container as the `.bin`, in 7-bit form; the startup menu's MIDI UPGRADE receives it and SEND UPGRADE sends the installed OS (documented: the transfer; reported: the container, [mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) | documented, reported |

## How it was found

Not by us: from the projects linked above and [altstrument](https://altstrument.org/devices/elektron-octatrack)'s catalogue.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the stock OS accept any SysEx beyond the OS transfer (a remote panel, a dump)? |
| Q2 | What TEST MODE checks, and whether it reports anything over MIDI |
