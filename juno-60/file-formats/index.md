# Roland Juno-60: file and filesystem formats

The firmware image format is in [boot-and-firmware.md](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md); the DCB, which carries no patch data on
this model, is in [midi-documented.md](https://wiki.jamtronix.com/juno-60/midi-documented/index.md).

## Storage

All rows: documented (owner's manual, service notes), unless a row says otherwise.

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | 1 KB battery-backed static RAM (two 1024 × 4-bit chips) on panel board B | 56 patches, 7 banks × 8 | the panel CPU only; MEMORY PROTECT gates writes; the battery is to be changed about every five years, and a backup voltage under 2.5 V loses the memory | documented |
| S2 | Cassette tape, through SAVE and LOAD | the whole memory, all 56 patches at once | SAVE, VERIFY, LOAD on the panel | documented |
| S3 | Mask ROM of the panel CPU | the test banks 8 and 9 | the panel test mode ([K2](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#K2)) | documented |

## Formats

### Patch

What a patch holds, from the owner's manual and the service notes; the byte layout in RAM has not been decoded
(documented, unless a row says otherwise).

| ID | Field | Values | Tag |
|---|---|---|---|
| F1 | 16 programmable pots | the knobs of the LFO, DCO, HPF, VCF, VCA and envelope sections that the owner's manual marks as stored; each read as an 8-bit value; the pot scan starts at the LFO delay time | documented |
| F2 | 11 programmable switches, kept as 14 bits | the waveform, PWM-mode, polarity, VCA-mode and chorus selectors and the octave transpose switch; sent out as a 6-bit and an 8-bit field | documented (service notes: the counts; owner's manual: which controls are stored) |
| F3 | Not stored | the controls the manual does not mark: arpeggio, hold, volume, bender and its sensitivities, key transpose | documented (owner's manual: only the marked controls and the octave switch are written) |

### Tape

| ID | Item | Value | Tag |
|---|---|---|---|
| F4 | Modulation | each bit a burst of about 2.94 ms: a 0 is four cycles at 1.36 kHz, a 1 seven cycles at 2.38 kHz, sent from port 2.7 of the panel CPU and filtered; about 340 bit/s | documented (service notes) |
| F5 | Run | a pilot tone of 4 or 5 s, then the data; about 50 s for a save; the display goes dark while it runs; MANUAL stops it | documented (owner's manual) |
| F6 | Read back | the received tone is filtered, squared and timed on the CPU's T0 input to tell 0 from 1; VERIFY compares with memory, LOAD writes it (PROTECT off); `Er` on the display reports a bad tape | documented |
| F7 | Bit and byte order, framing, checksum | not decoded | — |
