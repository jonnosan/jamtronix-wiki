# iConnectivity mio4 and iConnectMIDI4+: boot and firmware

## Firmware images

The maker publishes each update as a Standard MIDI File of SysEx messages; v2.2.1 (20 Jan 2021) is the latest for
both ([iConnectivity firmware page](https://www.iconnectivity.com/firmware)).

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Container | an SMF, format 0, one track, 96 ticks per quarter note | code (the maker's update files) |
| B2 | Track start | a sequencer-specific meta event `FF 7F 14 00 01 73 00` + a 16-byte **MD5 of all the SysEx events** (each with its SMF length byte), then a text event naming the file: `mio4 Firmware Update 2.2.1 2021-01-20` / `iConnectMIDI4+ Firmware Update 2.2.1 2021-01-20` | code (the files); documented (maker's source: the app checks the MD5) |
| B3 | Messages | every SysEx event is one update command `0x3FF` ([midi-undocumented.md](https://wiki.jamtronix.com/iconnectivity/midi-undocumented/index.md)); the app strips the SMF length byte and sends each in turn | code (the files); documented (maker's source) |
| B4 | Size | mio4: 4,481 messages, 302,166 payload bytes. iConnectMIDI4+: 5,258 messages, 356,004 payload bytes | code (the files) |
| B5 | Payload | 7-bit bytes; 112 of the 128 values occur, very unevenly (seven values each make up about 3.4 %), so not the flat distribution of packed random or enciphered data. **Not decoded**: whether it is packed, compressed or scrambled is open | code (the counts); inferred (the reading) |

## Boot sequence

| ID | Way in | What happens | Tag |
|---|---|---|---|
| K1 | Power button held about 2 s | sleep (green LED off); a touch wakes it | documented |
| K2 | Power button held about 4 s | the power LED turns red: **boot loader**, for firmware updates. mio4: MIDI 1 and 2 LEDs alternate; press and hold to leave. iConnectMIDI4+: MIDI 1–4 and the USB device LED flash; sleep then wake to leave | documented |
| K3 | Power button held about 7 s | all LEDs light: **hard reset** (what it resets is not stated) | documented |
| K4 | iConnectMIDI4+: button held while power is applied (or while waking from sleep) | boot loader: the unit waits for the supply to settle before starting the application, and a held button in that window enters the boot loader | documented |
| K5 | SysEx Reset `0x10`, ID 2 | restart into the boot loader | documented |
| K6 | SysEx Reset `0x10`, ID 1 | restart into the application | documented |
| K7 | Test mode | operating mode 3 exists; the way in is not documented | documented (exists); — (entry) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The app downloads the file, checks its MD5 (B2) and resets the unit into the boot loader (K5) | documented (maker's source) |
| U2 | It sends every `0x3FF` message in file order, each after the previous one's ACK | documented (maker's source) |
| U3 | It then resets the unit into the application (K6) | documented (maker's source) |
| U4 | "Recovery mode": a unit already in the boot loader is sent the file without the first reset | documented (maker's source) |
| U5 | The update goes through a particular USB device jack: jack 2 on the mio4, jack 3 on the iConnectMIDI4+ | documented (R2; maker's source) |
| U6 | Recovery from a failed update: enter the boot loader by button (K2/K4) and send the file again | inferred (from U4) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The payload encoding (B5) and the processor |
| Q2 | Whether the boot loader checks a signature or only the message checksums |
| Q3 | What test mode is and how it is entered (K7) |
| Q4 | What the 7-second hard reset clears: the stored setup, or nothing |
