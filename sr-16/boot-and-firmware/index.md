# Alesis SR-16: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program ROM, 64 KB | main board; socketed on early units by a seller's claim (unverified) | 1.00 (the manual's example); 1.04 | documented (1.00); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| V2 | Sample ROMs | main board, two of 512 KB | one set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

No list of versions or dates from Alesis was found. Alesis never published an image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a sign-on message; then the pattern and song selected at power-off come back | documented |
| B2 | the Start/Stop footswitch is read once to learn whether it is normally open or closed, so it must be plugged in and not pressed | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **PLAY + ERASE**, held for at least three seconds after switching on | clears memory and reinitialises every parameter; also the cure Alesis gives for a locked-up unit | yes: patterns, songs, drum sets | documented ([reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)); reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/alesis-re-initialization-routines/)) |

Not at power-on but related: FILL in the Backup menu shows the version, and PATTERN/SONG + PLAY plays the demo (documented).
No test mode is documented or reported; the HR-16's QUANT + MIDI/UTIL has no SR-16 counterpart in the documents.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in ROM and no loader is documented, so an update is a chip change; a seller claims early units have the program socketed | no loader inferred; the socket unverified |
| U3 | Back up to tape or SysEx before opening the unit; a reinitialise clears memory | documented (K1) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The versions between 1.00 and 1.04, their dates and changes |
| Q2 | Whether the SR-16 has a self test like the HR-16's, and its keys |
| Q3 | What program the current production SR-16 runs, and on what board |
