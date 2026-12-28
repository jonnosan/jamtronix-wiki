# Casio RZ-1: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | CPU internal ROM, 4 KB | inside the µPD7811; can't be read directly in 7811 mode. Read out in 2018 by a substitute program ROM that makes the CPU send it out of a port | one | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| V2 | Program mask ROM, 16 KB | beside the CPU, at `4000`; ends with the text "CASIO RZ-1; PLAY SONG=**; TEMPO=***" | one, no version shown | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| V3 | Sound ROMs, 2 × 32 KB | beside the sound chips | one | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/)) |
| A1 | Third-party firmware v1.96, v2.0u | an EPROM (27C128 or 27C256) in place of V2 | v2.0u adds 16 × 1 OLED support to v1.96 | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/)) |
| A2 | Third-party CPU ROM v2.0u | a 27256 holding V1 and a modified V2, for a µPD7810 fitted in place of the µPD7811 | checksum-16 `FA04` given by its author | reported ([R-Massive](https://zine.r-massive.com/casio-rz1-cpu-replacement/)) |

No image is linked here: Casio published none, and the third-party files are reached through their authors' pages.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the line out is muted at power-on by a port bit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| B2 | the unit starts in pattern play with the internal clock | documented |
| B3 | battery-backed memory keeps patterns, songs, tempo, samples, MIDI settings and the play mode | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **EDIT/RECORD + DELETE + INSERT/AUTO-COMPENSATE + CHAIN/BEAT** held at power-on | a RAM test | not stated | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |

The owner's manual read gives no power-on keys and no memory-clear procedure. A sample dump whose last bytes have any of
bits 0–4 set makes the RZ-1 reinitialise sample RAM at the next power-on (reported: [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Casio: none; both program parts are mask ROMs | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| U2 | Third-party firmware: desolder V2 and fit a socket, or lift its chip-select pin and piggy-back a socket; then an EPROM with the new program. Back up first: the swap loses the samples and rhythms | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/)) |
| U3 | CPU replacement: a µPD7810 on sockets with MODE0 pulled high, a 27256 for V2 with A14 wired, and a change to the read gate, so the external EPROM serves the 4 KB the 7811 held inside | reported ([R-Massive](https://zine.r-massive.com/casio-rz1-cpu-replacement/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Casio made more than one program |
| Q2 | What the RAM test shows, whether it erases memory, and how to leave it |
| Q3 | Whether the 4 KB internal program holds anything beyond start-up and drivers, such as a service mode |
