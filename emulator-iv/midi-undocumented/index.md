# E-mu Emulator IV and e64: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

Read off line from the EOS 3.00b code (© 1997); nothing was tried on a unit. The SysEx dispatch is built as in Classic EOS 4.62
([e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md)): one top handler (0x3F810) takes universal non-real-time `F0 7E` (Identity among it),
universal real-time `F0 7F` (MMC) and E-mu `F0 18`, where the product byte picks the remote front panel (`7F`) or the editor and
catalogue protocol (`21`) [code]. The differences from 4.62:

| ID | Item | Function | Tag |
|---|---|---|---|
| X1 | **Remote front panel**, product `7F` (`F0 18 7F dd ss cc …`) | the input half as in 4.62: session, LCD drawing, key presses, data wheel, LEDs, data-entry events, takeover and message boxes. **No read-back**: no screen dump, no LED or level read | code |
| X2 | Editor protocol `F0 18 21 dd 55 cc …` and the remote-disk catalogue commands `05`, `06`, `07` | present as in 4.62, except the screen read `55 00` and `55 77` (absent) and the Wait handshake `55 7C` (present in 3.00b only) | code |
| X3 | SMDI over SCSI | base sample transfer and `0200` MIDI over SCSI present; E-mu's `F200`, `F202`, `F204` extensions absent, so there is no SCSI remote panel | code |

The remote-panel input protocol is therefore in a build of 1997. No new hidden or engineering mode was found [code].

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 7F dd …` (E-mu product `7F`) | remote front panel: press keys, turn the wheel; on EOS 4 also read the screen and LEDs. E-mu's 1996 document, *SMDIPepTalk*, names the Emulator IV series and SMDI as well as MIDI | reported ([lentferj/eosed](https://github.com/lentferj/eosed), [midimachines, 2016](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/)); on EOS 4.62 read from the code and tried on a unit in [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md); on 3.00b, code (below) |
| U2 | Front panel over SCSI | E-mu made front-panel emulation software for the Emulator III, used from a Macintosh on the SCSI bus; the EIV's Mac-on-SCSI setting is there for such software | reported ([Sound On Sound, April 1995](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html)) |

### Remote front panel on 3.00b: product `7F` (`F0 18 7F dd ss cc … F7`)

Dispatcher 0x8F5D0 (4.62: 0xAEC6A), panel handler 0x8F7EE (4.62: 0xAEE88). The byte layouts of each command, read from 4.62 and
tried on a unit, are in [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md#remote-front-panel-product-7f-f0-18-7f-dd-ss-cc--f7); the 3.00b
payloads were not decoded again.

| ID | cc | Function | 3.00b | 4.62 | Tag |
|---|---|---|---|---|---|
| R1 | `10`, `11` | open and close a session (flow-control window 0x400) | present | present | code |
| R2 | `30` | draw on the LCD (graphics stream) | present | present | code |
| R3 | `40` | press or release a front-panel key | present | present | code |
| R4 | `41` | data wheel, level | present | present | code |
| R5 | `42` | set or clear a front-panel LED | present | present | code |
| R6 | `43` | post a data-entry event | present | present | code |
| R7 | `7F` | takeover and give-back, repeat, message box, close box, soft-key labels | present | present | code |
| R8 | `51` | screen dump (reply) | **absent** | present | code |
| R9 | `52` | compressed screen dump (reply) | **absent** | present | code |
| R10 | `60` | read the LEDs (reply) | **absent** | present | code |
| R11 | `62` | read the level (reply) | **absent** | present | code |

So on 3.00b the panel can be driven **blind**: keys, wheel, LCD drawing, LEDs and takeover work over this protocol, but the 240 × 64
screen, the LEDs and the level cannot be read back.

### Editor protocol on 3.00b (`F0 18 21 dd 55 cc …`)

Handler 0x90EA4 (4.62: 0xED7E4). The command set of 4.62's [documented editor protocol](https://wiki.jamtronix.com/e6400/midi-documented/index.md#editor-protocol-f0-18-21-dd-55-cc-)
is present in both: parameter edit and request (`01`–`04`), names (`05`–`0C`), preset and sample dumps (`0D`–`0F`), memory requests
and replies (`10`–`15`), counts (`16`–`1F`), voices, zones and links (`20`–`22`, `30`–`34`, `40`–`42`), erase, defragment and
copy (`50`, `52`, `70`–`76`), ACK, NAK and EOF (`79`–`7F`) and the map dump (`80`) [code]. The payloads were not decoded again.

| ID | cc | Function | 3.00b | 4.62 | Tag |
|---|---|---|---|---|---|
| E1 | `55 00 xx 04` | screen read | **absent** | present | code |
| E2 | `55 7C` | Wait handshake | **present** (handler 0x92288) | absent | code |
| E3 | `55 77` | re-select the current sequence | **absent** | present | code |

### SysEx over SCSI (SMDI) on 3.00b

| ID | Item | 3.00b | Tag |
|---|---|---|---|
| S1 | SMDI sample transfer | present (the Sending and Receiving SMDI sample messages, the transfer time-out) | code |
| S2 | `0200` MIDI message over SCSI | present | code |
| S3 | E-mu extensions `F200`, `F202`, `F204` | **absent**: no reference to them in the image. In 4.62 they carry, among other things, the SCSI remote panel with the `51`, `60` and `62` replies over SCSI ([e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md#sysex-over-scsi-smdi)) | code |

## Delta against EOS 4.62

| ID | Direction | Item | Tag |
|---|---|---|---|
| D1 | 4.62 added | remote-panel screen and state read-back: `18 7F` `51`, `52` (screen dumps), `60`, `62` (LED and level reads) | code |
| D2 | 4.62 added | the editor's `55 00 xx 04` screen read | code |
| D3 | 4.62 added | SMDI `F200`, `F202`, `F204` extensions, with the SCSI remote panel | code |
| D4 | 4.62 has, 3.00b not | 4.62's Diagnostics strings and password prompt, none of which are in 3.00b; whether 3.00b has a test page under other wording is open ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#boot-sequence)) | code |
| D5 | 4.62 added | Ensoniq EPS/ASR disk import: no "Ensoniq" string in 3.00b, eight in 4.62 | code |
| D6 | 4.62 added | more ADAT and digital-I/O handling (1 string against 10) and R-FX diagnostics (none against 5) | code |
| D7 | 4.62 added | the editor's `55 77` re-select-sequence command | code |
| D8 | 4.62 removed | the editor's `55 7C` Wait handshake | code |
| D9 | unchanged | the memory map and external-chip windows; the floppy header and its checksum; the SysEx dispatch and the `18 7F`, `18 21` and `55` families (less the read-back); RAM base 0xF00400 and stack top 0xFFBFFE; base SMDI and `0200`; Identity Request. The only loader change is the flash size (1 MB against 2 MB) and the source of the RAM-init copy. The boot block was not compared: it is not on the floppy | code; inferred (the windows reached through base pointers) |

## How it was found

The EOS 3.00b OS payload was cut from its update-floppy image, loaded at 0x10000 and disassembled and decompiled in Ghidra (68020);
the dispatch code was read and compared with the same code in EOS 4.62. String and reference counts were made on both images.
Nothing was sent to a unit. The other facts on this page come from the manuals, E-mu's technical documents, reviews and the projects
linked where they are cited.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which version first answered the remote-panel messages: 3.00b (1997) has the input half; whether 2.x does is not known |
| Q2 | Which version first had the `F0 18 21` editor SysEx of Draft #30: 3.00b has it (code); versions before 3.00b were not read |
| Q3 | The exact Identity Reply 3.00b sends (family, member and version bytes): the request is handled, but the reply builder (around 0x8FD8E) was not traced |
| Q4 | Whether 3.00b, without the screen read, still sends the panel mirror (its own key and wheel events) during a session: the mirror's state variables (0xF03D70–0xF03D72) are there [inferred]; a trace or a unit would settle it |
