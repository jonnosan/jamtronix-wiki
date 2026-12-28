# Casio RZ-1: undocumented MIDI

## Summary

The RZ-1 answers a SysEx dump protocol that Casio's owner's manual does not mention. [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)
worked it out and tested it: a computer can save and restore the four user samples and all rhythm data (patterns and
songs) without a tape. Whether Casio's service manual describes it is not known; the author says it is not from Casio's
documents.

## Messages

All reported by [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/); `n` is the MIDI channel less one.

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 44 01 00 7n 10 00` | asks the RZ-1 to send sample memory | reported |
| U2 | `F0 44 01 00 7n 14 00` | asks it to send rhythm memory | reported |
| U3 | `F0 44 01 00 7n 20 00`, data, `F7` | sends it sample memory | reported |
| U4 | `F0 44 01 00 7n 24 00`, data, `F7` | sends it rhythm memory | reported |
| U5 | `F0 44 01 00 70 30` | the RZ-1's answer to any of U1–U4; the same for all four, and with channel nibble 0 | reported |
| U6 | `7n 31` | from the computer: go on | reported |
| U7 | `7n 32` | from the RZ-1: more to send | reported |
| U8 | data | each byte as two nibbles, high first; up to 256 nibbles (128 bytes) a burst; no checksum described | reported |

### Sending (RZ-1 to computer)

The computer sends U1 or U2, then U6. The RZ-1 sends a burst, then U7 if more remains; the computer answers U6 each
time. The RZ-1 ends with `F7`. Answering only when U7 arrives works; flooding the RZ-1 with U6 tends to stop it early
(reported).

### Receiving (computer to RZ-1)

Take a saved dump, replace its `F0 44 01 00 70 30` with U3 or U4, and send it; the handshakes recorded in the dump go
with it (reported). A sample dump is 33,030 bytes, a rhythm dump 15,486 (reported).

### Practical notes

| ID | Note | Tag |
|---|---|---|
| P1 | The unit must be stopped, in standby, on channel 1 in the author's tests, with MIDI In and Out both connected | reported |
| P2 | Slow sending (about 1,000 bytes a second, split and throttled) works; many USB MIDI interfaces drop the long replies | reported |
| P3 | Loading samples overwrites all four sample pads | reported |
| P4 | The header `F0 44 … 7n` and the `7n 31` handshake follow the pattern of Casio's CZ synthesizers, with `01` for `00` | inferred from [R-Massive's comparison with the CZ](https://zine.r-massive.com/casio-rz-1-midi-sysex/) |

## How it was found

By [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/), from the unit's behaviour; R-Massive also offers a dump
utility and a WAV converter on that page. Nothing was read or tried here.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Casio's service manual documents these messages |
| Q2 | Whether the RZ-1 accepts any other operation codes than `10`, `14`, `20`, `24` |
| Q3 | Whether the dump works on channels other than 1 |
