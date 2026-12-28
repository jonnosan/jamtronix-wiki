# iConnectivity mio4 and iConnectMIDI4+: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | *Common System Exclusive Commands* | Rev. 27, 20 Nov 2026 | [iConnectivity (PDF)](https://cdn.iconnectivity.com/docs/Common_System_Exclusive_Commands.pdf) | the whole protocol, product IDs, operating modes, reset and save/restore IDs |
| D2 | *Common System Exclusive Commands* | Rev. 21, 6 Apr 2017 | [iConnectivity (PDF)](https://www.iconnectivity.com/s/iConnectivitySYSEXCmds.pdf) | the same, older; agrees with D1 for these two units |
| D3 | *Common System Exclusive Commands TNG* | Rev. 5 | [iConnectivity (PDF)](https://cdn.iconnectivity.com/docs/Common_System_Exclusive_Commands_TNG.pdf) | that these two units use the older protocol, not this one |
| D4 | *mio4 Owner's Manual* | Rev. 1.1 | [iConnectivity (PDF)](https://www.iconnectivity.com/s/mio4ManualRev1-1.pdf) | ports, power, the power button and LEDs, factory routing, filters |
| D5 | *iConnectMIDI4+* manual | Aug 2016 | [iConnectivity (PDF)](https://www.iconnectivity.com/s/ICM4Manual2016-08.pdf) | ports, power, the power button and LEDs, factory routing |
| D6 | Firmware downloads | v2.2.1, 20 Jan 2021 | [iConnectivity firmware page](https://www.iconnectivity.com/firmware) | the update files (F1, F2) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None decoded. The maker's update files were parsed for their framing only (header, command, length, checksum,
meta events, byte counts):

| ID | File | Model | Size | SHA-256 |
|---|---|---|---|---|
| F1 | [`MIO4_DFU_221_20210120.mid`](https://cdn.iconnectivity.com/firmware/MIO4_DFU_221_20210120.mid) | mio4 v2.2.1 | 401,089 bytes | `b81aceb9c2acc1fe8ac3391275edf15dcb920708264aee6017e8ff25edbd162b` |
| F2 | [`iConnectMIDI4_DFU_221_20210120.mid`](https://cdn.iconnectivity.com/firmware/iConnectMIDI4_DFU_221_20210120.mid) | iConnectMIDI4+ v2.2.1 | 472,065 bytes | `3cd705c32b435e2ef0d5d828a639b7c0c1cd45a729525b04ffd10cdcf891bc59` |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a short Python script (standard library) | splitting the update files into SysEx messages, checking each checksum and the MD5, counting byte values |
| T2 | the maker's [iConfig source](https://github.com/iConnectivity/iConfig) (read, not built) | the update procedure and the operating-mode values |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) (GPLv3, by the maker) | the old config app: the whole SysEx library (`GeneSysLib/`), the product table, the firmware updater; the operating modes in [`BootMode.h`](https://github.com/iConnectivity/iConfig/blob/master/GeneSysLib/Device/BootMode.h) |
| A2 | [mabu4ch/iConfig](https://github.com/mabu4ch/iConfig) | a fork of A1 used for an iOS config app |
| A3 | [dehnhardt/iconnconfig](https://github.com/dehnhardt/iconnconfig) ([announcement](https://lists.linuxaudio.org/archives/linux-audio-dev/2017-June/036783.html)) | a Linux/Windows config tool for these units, tested with the mio4; archived |
| A4 | [iconnectivity-js](https://npmjs.com/package/iconnectivity-js) | a Web MIDI library for the protocol; lists the iConnectMIDI4+ |
| A5 | [spgarbet/mioctl](https://codeberg.org/spgarbet/mioctl) | a command-line tool for the later mioXL/XM (TNG protocol), not these two |
| A6 | [iConnectivity support site](https://iconnectivitysupport.zendesk.com/hc/en-us) | alternating LEDs mean the boot loader; which jack to update through |
| A7 | [altstrument](https://altstrument.org/) ([its data](https://github.com/philmillman/altstrument)) | lists no custom firmware or tool for either unit |
| A8 | [Vaultnaemsae/iconfig-modern](https://github.com/Vaultnaemsae/iconfig-modern) | a rebuild of [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) 4.2.7 with Qt 6 for current Macs |
| A9 | [intelliriffer/iConfigMac26](https://github.com/intelliriffer/iConfigMac26) | another Qt 6 build of [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) for Apple Silicon Macs |
| A10 | [Drumfix/mio-rtpdriver](https://github.com/Drumfix/mio-rtpdriver) | a Linux ALSA client for the Ethernet port of iConnectivity's mio and iConnectMIDI units; notes where their network MIDI departs from the specification ([midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md#W11)) |
| A11 | [g-s-k/mio-rtp-rust](https://github.com/g-s-k/mio-rtp-rust) | a Rust rewrite of [Drumfix/mio-rtpdriver](https://github.com/Drumfix/mio-rtpdriver), unfinished |
| A12 | [iConnectivity/user-guides](https://github.com/iConnectivity/user-guides) | maker's own GitHub repo: the classic and TNG SysEx command guides as Markdown (guides/sysex-classic, guides/sysex-tng) and tools/sysex_check.py |

We found no teardown, processor identification, decode of the update payload, description of test mode, or
alternative firmware.
