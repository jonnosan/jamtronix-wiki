# AVE-100: documented MIDI implementation

## Sources

The user manual (English, V1.0.0) and the quick guide (Chinese/English, V1.0.0); details in [sources.md](https://wiki.jamtronix.com/ave-100/sources/index.md).

## Conventions

None: the documents describe no MIDI, and the unit has no MIDI sockets.

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | none | the documents mention no MIDI, Bluetooth or editor app | manual, quick guide, Audota's product page | documented |

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| X1 | Its USB port is a class-compliant audio interface in normal running, not just the "OTG recording" link the manual describes: the computer or phone also plays into it (see [hardware.md](https://wiki.jamtronix.com/ave-100/hardware/index.md)) | code |
| X2 | The manual's KeyLearn listens to "AUX IN or the mic"; the code feeds it the mic, AUX and USB playback together, left side | code |
