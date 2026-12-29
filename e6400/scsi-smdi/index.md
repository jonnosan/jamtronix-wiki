# The E6400 on SCSI: disks, CD-ROM and SMDI with a SCSI2Pi board

What an E-mu E6400 does when its SCSI port is connected to a [SCSI2Pi](https://github.com/uweseimet/scsi2pi) /
[PiSCSI](https://github.com/PiSCSI/piscsi) board (a Raspberry Pi with a SCSI interface board), both as a **target**
(the board serves a hard disk and a CD-ROM to the sampler) and as an **initiator** (the board talks SMDI to the
sampler). Everything marked *measured* was done on one unit on 22 and 23 Dec 2026. Provenance tags are explained in the
[top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

All rows: measured 22–23 Dec 2026 (the setup used), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| I1 | Unit | one E6400 Classic running our [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) (SCSI behaviour as in 4.62; only the INQUIRY revision text differs) |
| I2 | Board | a PiSCSI **FULLSPEC** board, version 2.7, with a Raspberry Pi Zero W |
| I3 | Software | SCSI2Pi 6.5.3 (Raspberry Pi OS Trixie, 32-bit) |
| I4 | Findings as of | 23 Dec 2026 |

## Setup that worked

| ID | Item | Result | Tag |
|---|---|---|---|
| A1 | **Initiator needs a FULLSPEC board**; the smaller PiSCSI Zero boards can only be a target | SCSI2Pi's `s2pexec` says so in its manual | documented |
| A2 | The 32-bit SCSI2Pi `.deb` runs on the Pi Zero W's ARMv6 core | its binaries carry the ARMv6K, VFPv2 tags, and the daemon and `s2pexec` ran | measured 22 Dec 2026 |
| A3 | Termination: the board has two "Term Enable" switches; both on, at the end of the chain | the board makes its own termination power from its 5 V rail (a diode and fuse to the terminator network and DB25 pin 25) | documented ([schematic](https://github.com/PiSCSI/piscsi-hw/blob/main/piscsi_2p7/piscsi_sch.pdf)) |
| A4 | The E6400's SCSI cable did **not** power the board | the Pi stayed dark; the board's own USB power port worked | measured 22 Dec 2026 |
| A5 | E6400 setting: **Avoid Host on ID** = the initiator's ID (7); the E6400 itself stayed on ID 6 | | measured 22 Dec 2026 |
| A6 | After connecting, **Disk → Utils → Mount** lists the board's disk and CD-ROM as `Scsi2pi` drives (D1, D2) | the first Mount attempts found nothing; after the cable was reseated and the board restarted it found both (which of the two fixed it was not separated) | measured 22 Dec 2026 |
| A7 | Mount takes about 9 s with these two devices | the sampler selects IDs 0 to 5 in turn within about 1.5 s, goes back to the devices that answered, and lists the drives once the bus is quiet; it can be slow to answer over MIDI meanwhile | measured 23 Dec 2026 (bus lines logged on the board) |
| A8 | Mounting from a script over the [remote panel](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md): read the screen before pressing keys | the Disk key is a toggle, so Disk, F1, F1 sent blind reaches Mount only when another page is showing; from the Disk page it leaves it. F1 is a Utils menu on many other pages too, so look for the DISK banner at the left edge as well | measured 23 Dec 2026 |

## Disk and CD-ROM (the board as target)

| ID | Item | Result | Tag |
|---|---|---|---|
| B1 | The Load dialog reads an EMU3 disk image built off line ([file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md)) | folders, banks and a bank added on a computer were all listed and a bank loaded | measured 22 Dec 2026 |
| B2 | **Save to the board's disk** works | the saved bank was read back from the image file with an off-line EMU3 reader | measured 22 Dec 2026 |
| B3 | **SCSI2Pi's default write caching keeps the sampler's saves in memory until the daemon stops** | the image file lags the sampler; start the daemon with `-m write-through` (the config-file key of that name is rejected and stops the daemon starting) | measured 22 Dec 2026 |
| B4 | The CD-ROM device (always read-only) serves an EMU3 image: the Load dialog opens on it with its folder and bank list (the image tried held no banks) | | measured 22 Dec 2026 |
| B5 | To change an image while the sampler is mounted: stop the daemon, replace the file, start it, then Mount again | | measured 22 Dec 2026 |

## The board as initiator

| ID | Item | Result | Tag |
|---|---|---|---|
| C1 | INQUIRY to ID 6 | vendor `E-mu`, product `Emulator IV`, revision `4.63` | measured 22 Dec 2026 |
| C2 | TEST UNIT READY | reported as an error by `s2pexec` | measured 22 Dec 2026 |
| C3 | The target daemon and `s2pexec` can't run on the board at the same time | `s2pexec` refuses to start while the daemon is up | measured 22 Dec 2026 |
| C5 | A daemon started while `s2pexec` is using the bus ends with an error | after 0.1 to 3.4 s, although `systemctl start s2p` reports success; systemd then starts it again. `s2pctl -l` tells the truth: it lists the attached drives once they are served (about 0.3 s after a good start) and fails while the daemon is down | measured 23 Dec 2026 |
| C4 | `s2pexec`'s interactive mode (one process, many commands) did the first command and timed out on every later one | one process per command works | measured 22 Dec 2026 |

## SMDI over SCSI

Messages travel in SCSI SEND (opcode `0A`) and are answered through RECEIVE (`08`), whose CDB carries the length as a
big-endian 24-bit number in bytes 2 to 4. A message is the ASCII `SMDI`, a big-endian 32-bit message ID, a 24-bit body
length, then the body. The message layouts follow [rdmark/OpenSMDI](https://github.com/rdmark/OpenSMDI) and the
BlueSCSI-based sample transfer in [Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor/blob/main/docs/SMDI.md),
which first showed SMDI working on an E6400 [reported]. What this unit did with SCSI2Pi as the initiator:

| ID | Step | Message | Result | Tag |
|---|---|---|---|---|
| D1 | Identify | Master Identify `00010000` (empty body) | Slave Identify `00010001`, empty body | measured 22 Dec 2026 |
| D2 | Header of a sample that doesn't exist | Header Request `01200000`, body = sample number (24 bits) | Reject `00020000`, code `00200002` (no such sample) | measured 22 Dec 2026 |
| D3 | Send a sample: header | Sample Header `01210000`: number (3 bytes), bits (1), channels (1), sample period in ns (3), length in frames (4), loop start (4), loop end (4), loop control (1, 127 = no loop), pitch (2) and two bytes, name length (1), name (up to 16) | Transfer Ack `01220001`: number and the packet length the sampler wants (**512**) | measured 22 Dec 2026 |
| D4 | Send a sample: data | Begin Transfer `01220000` (number, packet length), then Data Packets `01100000` (packet number, big-endian 16-bit words) | each answered Send Next `01030000`; the last by End Of Procedure `01040000` | measured 22 Dec 2026 |
| D5 | The sampler takes **bigger packets than the 512 it asks for**, in both directions | — | 2,048 up to 120,000 bytes per packet all stored and read back identical; in a receive it sends the packet size asked for in Begin Transfer | measured 22 Dec 2026 |
| D6 | Speed of sending, one `s2pexec` process per message (170 to 300 ms each) | — | 512 bytes: 2.7 KB/s; 4,096: 13.8 KB/s; 12,000: 55 KB/s; 120,000: **333 KB/s** (1.76 MB in 5.3 s) | measured 22 Dec 2026 |
| D7 | A transfer left half done makes the sampler Reject every new Sample Header (code `00020002`) | — | an Abort `01050000` clears it | measured 22 Dec 2026 |
| D8 | After a send with no loop, the sampler reports different loop points from those sent (we sent 0 and length−1) | — | a read-back header showed start 4, end length−3 | measured 22 Dec 2026 |
| D9 | Sample numbers are 1 to 999; 0 is the sampler's clipboard and is refused | — | — | reported ([Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor/blob/main/docs/SMDI.md)) |
| D10 | Header of an existing sample | — | Sample Header `01210000` with the layout of D3; the name and rate read back correctly | measured 22 Dec 2026 |
| D11 | Receive a sample | Begin Transfer, then Send Next `01030000` (packet number) answered by Data Packets | works, and the audio read back **byte-identical** to what was sent | measured 22 Dec 2026 |
| D12 | Speed of receiving, 120,000-byte packets | — | 1.76 MB in 11.2 s (**157 KB/s**); 176 KB in 3.9 s at 12,000 and 59.5 s at 512 bytes per packet; the audio read back byte-identical every time | measured 22 Dec 2026 |
| D13 | **`s2pexec` must be given `-l 131072` (or a limit past the reply) when a reply goes to a binary `-F` file**: the file is written as long as the *formatted log text* of the reply, and that text is cut at the log limit (default 128 bytes, which is 640 characters) | — | without it a reply of any length arrives as 640 bytes; the bus transfer itself is complete (`s2pexec` reports all 4,110 bytes received, and a logic trace of the bus pins shows the sampler moving on to STATUS after the last byte). `-l 0`, documented as "no limit", gave an empty reply. The file also carries a junk tail after the reply: **62 bytes for every 16 bytes received, or part of 16**. With `-L debug`, `s2pexec` prints `Received N data byte(s)`, the true length: cut the file there, and compare N with the SMDI length field to catch a reply that was cut short (the tail would otherwise fill it up) | measured 22 and 23 Dec 2026 (replies of 5 to 120,014 bytes; N up to 30,014); the file length from the [SCSI2Pi source](https://github.com/uweseimet/scsi2pi/blob/scsi2pi_6_5_3/cpp/s2pexec/s2pexec_core.cpp) (`WriteData`) [code] |
| D14 | The BlueSCSI-based editor needed a "loose phase" mode to receive from this sampler | — | the sampler's phase lines were not seen to misbehave here: with the stock SCSI2Pi bus code every byte of a 4,110-byte reply arrived | reported ([Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor/blob/main/docs/SMDI.md)); not reproduced on this board |
| D15 | **"SMDI Xfer Timeout" on the sampler's screen** means a transfer was left open for 20 s | — | a Sample Header, or a Header Request for a sample that **exists**, opens a transfer; every message that leaves it open restarts a 20,000 ms timer, and when that runs out the sampler aborts the transfer and shows the box until OK (F6). So a tool that checks its work with a Header Request after a good transfer gets the box although the sample is complete. **Send an Abort `01050000` after the last Header Request**: no box. A finished send or receive, and a Header Request for a missing sample, close by themselves | code (state table at 0xF025A2, timer 0xAFC1E, box 0xAFBC8; the text is in 4.10a too); measured 23 Dec 2026 (six cases) |

## The remote panel over SMDI

SMDI message `F2020000` carries one E-mu SysEx message (F0 to F7, up to 512 bytes), so the
[remote front panel](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) works over SCSI with no MIDI cable:

| ID | Sent in `F2020000` | Answer | Tag |
|---|---|---|---|
| E1 | Identity request | `F2030000` with the usual SysEx reply | measured 23 Dec 2026 |
| E2 | Screen dump `51` | `F2030000` with the screen as **1,920 raw bytes**: 240×64, 30 bytes a row, MSB first, 1 = dark, no SysEx framing or 7-bit packing. No panel session is needed. The picture was identical to a read over MIDI | code; measured 23 Dec 2026 |
| E3 | Read LEDs `60`, read level `62` | `F2030000` with the SysEx reply | measured 23 Dec 2026 |
| E4 | Anything else | fed into the MIDI input as if from a port and acknowledged by an empty `F2020001`; a reply, if there is one, does not come back in the acknowledgement | code; measured 23 Dec 2026 |
| E5 | Through E4: open and close a session, keys `40`, message box `7F 0B` and `7F 0C` | work as over MIDI. End the message box text with a `00`, or stray characters follow it | measured 23 Dec 2026 |
| E6 | Through E4: drawing `30` | a filled and an outlined rectangle, a text and a 32×32 bitmap appeared on the live screen | measured 23 Dec 2026 |
| E7 | Speed, one `s2pexec` process per SCSI command | 0.22 s a screen, 0.17 s for a key press or release, nearly all of it process start-up. A page that is still being redrawn reads back part-drawn or blank | measured 23 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the BlueSCSI-based editor's "loose phase" problem (D14) occur with other hosts or other EOS versions, or only with that host's bus code? |
| Q2 | Raw MIDI in SMDI message `0200`, and collecting queued editor replies with `F204` ([midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md)), have not been tried from the board |
| Q3 | The larger send packets (D5) were tried on mono samples of 22 KB to 1.76 MB; stereo and 24-bit were not tried |
