# Roland Alpha Juno-1 and Alpha Juno-2: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

Roland's MIDI implementation for the HS-10 (the JU-1 under another name), chart version 1.1 dated 27 Jan 1986, in the
[HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf) (a scan, read by OCR, so bit patterns were
read with care); its format byte is labelled JU-1, JU-2. The HS-80's manual
([roland.com](https://cdn.roland.com/assets/media/pdf/HS-80_OM.pdf)) carries the same layout for the 61-key model. No
JU-1 or JU-2 owner's manual was found at Roland; details in [sources.md](https://wiki.jamtronix.com/alpha-juno/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | one basic channel 1–16, memorised; power-on mode 3 (omni off, poly); modes 1 and 3 received, a mono message switches on chord memory | documented |
| N2 | SysEx header | `F0 41 op 0n 23 …`: Roland, operation code, unit number = basic channel 0–15, format type `23` (JU-1, JU-2) | documented |
| N3 | Level and group | `20` and `01` for tone messages | documented |
| N4 | Gate | the MIDI function EXCL must be on for APR and IPR, both ways; bulk dump and load work whatever EXCL says; memory protect off to load | documented |
| N5 | Notes | sent 12–108; received 0–127, transposed by octaves into 12–108 | documented |
| N6 | Tone data in bulk | 32 bytes a tone, sent as 4-bit nibbles, low nibble first | documented |
| N7 | Checksum | DAT only: the data bytes plus the checksum sum to 0 in 7 bits | documented |

## Messages

### MIDI functions

All rows: documented ([HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf), MIDI function table), unless a row says otherwise.

| ID | Function | Values, default |
|---|---|---|
| F1 | 1 MIDI channel | 1–16 |
| F2 | 2 MIDI OMNI | on, off; off |
| F3 | 3 MIDI LOCAL | local control on, off |
| F4 | 4 MIDI aftertouch | on, off; on |
| F5 | 5 MIDI bender | on, off; on |
| F6 | 6 MIDI exclusive (EXCL) | on, off; off |
| F7 | 7 MIDI hold | on, off; on |
| F8 | 8 MIDI modulation | on, off; on |
| F9 | 9 MIDI program change | on, off |
| F10 | 10 MIDI volume | on, off; on |
| F11 | 11 MIDI portamento | on, off; on |

### Channel messages

All rows: documented (the MIDI implementation, sections 1 and 2), unless a row says otherwise.

| ID | Message | Function |
|---|---|---|
| C1 | `9n kk vv` | note on; the HS-10/JU-1 sends velocity 64, or a value from the foot control when it is set to dynamics; received velocity 1–127 |
| C2 | `9n kk 00`, `8n kk vv` | note off (velocity ignored) |
| C3 | `Bn 01 vv` | modulation, both ways |
| C4 | `Bn 04 vv` | foot controller: sent from the foot control jack set to aftertouch; received, it acts as channel aftertouch when AFTER is chosen |
| C5 | `Bn 05 vv` | portamento time, received |
| C6 | `Bn 07 vv` | main volume, sent from the foot control set to volume; received within the panel volume's range |
| C7 | `Bn 40 vv`, `Bn 41 vv` | hold and portamento switch, both ways |
| C8 | `Cn pp` | program change 0–127: 0–63 the memory group, 64–127 the preset group; sent when a tone is chosen and at power-on |
| C9 | `Dn vv` | channel aftertouch, received |
| C10 | `En ll mm` | pitch bend; the chart gives 9-bit resolution sent (later EPROMs send 14 bits: reported, [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| C11 | `Bn 7A 00`/`7F` | local off, on, received |
| C12 | `Bn 7B`–`7F` | all notes off; 124–127 also set omni and poly or mono |
| C13 | `FE` | active sensing, received |
| C14 | `F8`, `FA`–`FC`, `F2`, `F3` | clock, start, stop, song position and select: neither sent nor received |

### SysEx

All rows: documented (the MIDI implementation, sections 3 to 5), unless a row says otherwise.

| ID | Message | Function |
|---|---|---|
| X1 | `F0 41 35 0n 23 20 01 v×36 t×10 F7` (APR) | all tone parameters, then the 10-character name in Roland's 64-character table; sent when the group, bank or number changes |
| X2 | `F0 41 35 0n 23 20 01 v×36 F7` (APR, received) | all tone parameters without the name |
| X3 | `F0 41 36 0n 23 20 01 pp vv … F7` (IPR) | one or more parameter, value pairs; sent when a parameter is edited |
| X4 | `F0 41 37 0n 23 20 01 00 pp t… F7` (BLD) | bulk dump: from tone `pp`, four 32-byte tones (256 nibbles) a message, repeated through memory; started by DATA TRANSFER + BULK DUMP, received after DATA TRANSFER + BULK LOAD |
| X5 | `F0 41 40 0n 23 F7` (WSF) | want to send a file |
| X6 | `F0 41 41 0n 23 F7` (RQF) | request a file |
| X7 | `F0 41 42 0n 23 t… ss F7` (DAT) | four tones of data and a checksum |
| X8 | `F0 41 43 0n 23 F7` (ACK) | acknowledge |
| X9 | `F0 41 45 0n 23 F7` (EOF) | end of file |
| X10 | `F0 41 4E 0n 23 F7` (ERR) | communication error |
| X11 | `F0 41 4F 0n 23 F7` (RJC) | rejection: sent when the unit stops the sequence, and it stops on receiving one |

### Tone parameters

All rows: documented (the MIDI implementation, section 3, parameter list).

| ID | Numbers | Parameters |
|---|---|---|
| P1 | 0–2 | DCO, VCF and VCA envelope modes (normal, inverted, with dynamics; gate for the VCA) |
| P2 | 3–8 | DCO pulse, sawtooth and sub waveforms, range (4' to 32'), sub level, noise level |
| P3 | 9–10 | HPF cutoff (0–3), chorus on or off |
| P4 | 11–15 | DCO LFO, envelope and aftertouch depths, pulse width or PWM depth, PWM rate |
| P5 | 16–21 | VCF cutoff, resonance, LFO, envelope, key follow and aftertouch depths |
| P6 | 22–23 | VCA level and aftertouch depth |
| P7 | 24–25 | LFO rate and delay |
| P8 | 26–33 | envelope T1, L1, T2, L2, T3, L3, T4 and key follow |
| P9 | 34–35 | chorus rate, bender range |
| P10 | 36–45 | tone name, ten characters |
| P11 | 48 | tone modify: ENV TIME, BRILLIANCE, MOD DEPTH or MOD RATE up (0–3) or down (16–19); sent by the tone-modify buttons, ignored when received |

## Where the unit differs from the documents

Nothing measured or read from code yet. [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#Tone-APR) reports that a
tone sent back by APR shows its name but the name is not kept when the tone is written (reported).

| ID | Item | Tag |
|---|---|---|
| D1 | Bulk dump and load lock up with fast senders; a slower send rate is needed | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#error)) |
