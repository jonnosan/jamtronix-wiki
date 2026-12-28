# Korg volca (first generation): sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | volca bass owner's manual | 2013 | korg.com support | sync jacks, global parameters, sequencer functions, MIDI channel |
| D2 | volca bass MIDI implementation chart | v1.01, 2013 | korg.com support | the documented receive set; the "nothing transmitted / no SysEx" rows |
| D3 | volca bass MIDI implementation (text) | rev 0.01, 2013 | korg.com support | CC numbers, Song Position scope |
| D4 | volca bass service manual | 2013 | hardware-project archive (community-hosted) | the main part number, 10 MHz crystal, the SYNC comparator, the unpopulated MIDI OUT, the test-mode entry and inspection list |
| D5 | volca beats owner's manual | 2024 edition | korg.com support | parts, FUNC key functions, global parameters |
| D6 | volca beats MIDI implementation chart and text | v1.00 / rev 0.01, 2013 | korg.com support | notes per part, CC numbers, the "nothing transmitted / no SysEx" rows |
| D7 | [volca sample2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/867/4951/) | Korg | korg.com support | status replies and the 7-bit packing (its own function bytes differ) |
| D8 | [volca fm2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/892/4952/) | Korg | korg.com support | the same four function bytes as these two models, documented |
| D9 | [volca fm MIDI implementation](https://www.korg.com/us/support/download/manual/0/558/2963) (text) and [chart](https://www.korg.com/us/support/download/manual/0/558/2974) | 8 Apr 2016 | korg.com support | the fm's receive set ([volca-fm.md](https://wiki.jamtronix.com/volca/volca-fm/index.md)) |
| D10 | [volca fm owner's manual](https://www.korg.com/us/support/download/manual/0/558/2903/); another edition in a [third-party copy](https://www.manualslib.com/manual/1423127/Korg-Volca-Fm.html) | 2016 | korg.com support; manualslib.com | the fm's power-on keys |
| D11 | [volca fm System Updater 1.07](https://www.korg.com/us/support/download/software/0/558/3012/) | 10 Sep 2019 | korg.com support | the maker's latest fm firmware (not read) |

## Firmware builds read

| ID | File | Size | SHA-256 | Where from |
|---|---|---|---|---|
| FW1 | `volcabass_sys_0102.wav` (volca bass System Updater 1.02) | 16,001,884 bytes | `a2bea4d82ec7d65d585e9fcc8d9f3df4445f9a3b68cad91a718b8462ef35610f` | Korg's System Updater, korg.com support → volca bass |
| FW2 | `volcabeats_sys_0104.wav` (volca beats System Updater 1.04) | 9,782,264 bytes | `20b965026f95ca8781254489bd5e9de1c41385862c8ffd58bed3bedb9b716e44` | Korg's System Updater, korg.com support → volca beats |
| FW3 | `volcabeats_sys_0103.wav` (1.03) | 9,780,224 bytes | `6596d66e43205039cd6262ed5dcc08cd6b457b6797b881a0acea5d85825de72b` | the same page |
| FW4 | `volcabeats_sys_0102.wav` (1.02) | 9,825,464 bytes | `95f0d3a20a3d153931e9ffd4d0b655335f96fb15d363f43d1a61ec6b76ea1348` | the same page |

These are maker-issued update files; the hashes are of the WAVs so you can check your own download. The decoded
flash images are **never** stored in this repo. Decoding is: demodulate the audio to bits, strip the packet
framing, expand the fill packets, drop the CRC footer (see [boot-and-firmware.md](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md)). A
correct decode gives 65,536 bytes for the bass and 32,768 for the beats, with every block CRC matching.

## Tools

- Ghidra's built-in ARM Cortex module on the raw image at base `0x0`, and capstone for per-function Thumb-2
  listings (literal pools resolved by hand).
- A short Python demodulator (cycle timing → bits → packets, checksums and CRCs verified).
- Unicorn, to run the beats firmware's own pattern and SysEx routines against crafted input.
- A decoder and encoder for each pattern format, checked by round trip on the bass factory patterns and on blocks
  written by the beats firmware in the emulator.

## Prior art

| ID | Project / write-up | Covers |
|---|---|---|
| P1 | [nitro2k01, "Korg monotribe firmware analysis"](https://blog.gg8.se/wordpress/2011/12/04/korg-monotribe-firmware-20-analysis/) | the monotribe's audio-firmware packet format and checksum: the lineage of the volca's |
| P2 | [Ludo6431, monotribe decoder (gist)](https://gist.github.com/Ludo6431/1431500) | a Python decoder: the two tones, the LSB-first framing, the packet checksum |
| P3 | [sowbug/TribeDuino](https://github.com/sowbug/TribeDuino) | a real-time Arduino decoder for the monotribe stream |
| P4 | [Emil's volca firmware decoder and encoder](https://uglyduck.vajn.icu/ep/archive/2018/01/MIDI_Note_Velocity_for_Korg_Volca_FM.html) | C source that decodes and encodes the update audio of the whole volca range (both modulation families): the header struct, the fill packet, the CRC footer |
| P5 | [labestiaroot/vbassreworkd](https://github.com/labestiaroot/vbassreworkd) (REWORKD) | a C patch set for volca bass 1.02: hook addresses, a RAM map that agrees with the one read here, a partial pattern struct, the MCU and touch-controller identification. No SysEx |
| P6 | [mpasserini/volca-bass-custom-firmware](https://github.com/mpasserini/volca-bass-custom-firmware) | a modified bass 1.02 that sends each step's stored velocity on the MIDI OUT and fixes legato there |
| P7 | [pauloricca/beatroots](https://github.com/pauloricca/beatroots) | a byte patcher for volca beats 1.04 turning the PCM parts into synth voices; the image footer check |
| P8 | [MicheleDataBeat/volcastudio-xl](https://github.com/MicheleDataBeat/volcastudio-xl) | an editor for the volca sample using the same Korg grammar (request `10` / `1C`, dump `40` / `4C`, 7-bit packed) with a different model byte and payload |
| P9 | [korginc/volcasample](https://github.com/korginc/volcasample) | Korg's own SDK for the volca sample: a pattern struct framed by a magic and a product code, the family convention seen here |
| P10 | [Utopian Labs, "Korg volca beats MIDI out"](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/) | the beats' transmit pad and what a fitted MIDI OUT sends |
| P11 | [mosynthkey/volca-seq-editor](https://github.com/mosynthkey/volca-seq-editor) | a sequence editor for volca keys and bass that works by playing notes into real-time record, on the stated basis that they have no SysEx |
| P12 | [Gearspace, "Volca (sample) firmware hack?"](https://gearspace.com/threads/volca-sample-firmware-hack.1232112/) | reported to mention undocumented SysEx pattern dumps on several volcas; known here from search excerpts only |
| P13 | [Emil's Projects, January 2018](https://uglyduck.vajn.icu/ep/archive/2018/01/) | the volca fm's CPU (MB9BF164L) and flash layout from a J-Link session; the fm update files decoded and re-encoded |
| P14 | [Unofficial volca fm firmware 1.08/1.09](https://www.reddit.com/r/volcas/comments/dj7f7v/volca_fm_firmware_108_unofficial_velocity_on_note/) ([altstrument](https://altstrument.org/firmware/korg-volca-fm/pajen-volca-fm)) | a modified fm firmware: velocity, DX7/Dexed SysEx, CC program and pattern load |
| P15 | [pajen/volcafmpatchdecoder](https://github.com/pajen/volcafmpatchdecoder) | the fm's audio program export decoded to DX7 SysEx |
| P16 | [hj-oja/vdcf](https://github.com/hj-oja/vdcf) | custom firmware for the volca drum; its update boot loader is separate and never overwritten |
| P17 | [altstrument: volca fm](https://altstrument.org/devices/korg-volca-fm) | the catalogue of the fm's unofficial firmware and tools |
| P18 | [altstrument: volca bass](https://altstrument.org/devices/korg-volca-bass/) and [volca beats](https://altstrument.org/devices/korg-volca-beats/) | bass: [REWORKD](https://github.com/labestiaroot/vbassreworkd), the [velocity and legato firmware](https://github.com/mpasserini/volca-bass-custom-firmware), [Volca.CC](https://github.com/JHAvrick/volcacc), [VolcaShare](https://github.com/waterjump/volca-share), [Volca Revival Studio](https://github.com/fantuz/KORG-VOLCA-revival); beats: [BEATROOTS](https://github.com/pauloricca/beatroots) and a [node.js driver](https://github.com/danielstern/volca-beats) |
| P19 | [awesome list: Volca](https://github.com/Lapin/awesome-music-gear-firmware#volca) | [BEATROOTS](https://github.com/pauloricca/beatroots) for the beats, among items for the drum, fm and sample |
| P20 | [FW//RADAR: volca bass custom firmware](https://fwradar.com/p/korg-volca-bass/custom-firmware) | lists the velocity and legato firmware |
| P21 | [Edisyn's Korg Volca editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/korgvolca) | one CC editor for every volca, the bass and beats included, with its own SysEx format for saving patches |
| P22 | [JHAvrick/volcacc](https://github.com/JHAvrick/volcacc) ([app](https://jhavrick.github.io/volcacc/)) | a web patch editor for the bass |
| P23 | [waterjump/volca-share](https://github.com/waterjump/volca-share) ([site](https://www.volcashare.com)) | shared bass patches, sent as CCs |
| P24 | [MosrednA/VolcaMos](https://github.com/MosrednA/VolcaMos) | a VST3 preset browser and patch editor for the keys and bass |
| P25 | [netchose/volca_beat_editor](https://github.com/netchose/volca_beat_editor) | a browser editor for the beats' MIDI parameters |
| P26 | [danielstern/volca-beats](https://github.com/danielstern/volca-beats) | a node.js driver for the beats |

No published description of the SysEx pattern functions on these two models, of the beats pattern layout, or of
the per-step bass layout was found; neither was a transcription of either model's factory patterns. Several forum
threads that may hold more could not be read while this was written.
