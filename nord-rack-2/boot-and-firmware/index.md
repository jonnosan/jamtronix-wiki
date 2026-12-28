# Clavia Nord Rack 2: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Nord Lead 2 and Rack 2 OS | one OS chip on the main board, which Clavia sold as a replacement "EEPROM" | 1.0 (the manual), 1.03 and 1.04 in the field, 1.06 the last (dated 1 January 2003 by Clavia; a minor memory fix) | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)); 1.03, 1.04 and the fix reported ([electro-music.com](https://electro-music.org/forum/post-294871.html)) |
| V2 | Nord Lead 2X and Nord Rack 2X OS | a 512 KB ROM; one image serves both models, and an eight-byte signature (`nr2`, `nL2`, each ended by a zero byte) names both. The dump is a raw image (no packing or encryption) of plain 68331 code and data; whether the part is a mask ROM or programmable is open ([Q3](#Q3)) | 1.00 (the version string in the image), the only one | the signature, the version string and the raw image: code; the signature also reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp)); the only version documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)) |
| V3 | Sounds | the Nord Lead 2's programs 1–40 are RAM; their factory versions are kept in ROM as performances L0–L9 | | documented |
| V4 | 2X DSP programs | inside the 2X ROM: DSP A's program at `015745`, DSP B's at `016479`, a coefficient table at `00F841`; see [hardware.md](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#dsp56362-programs) | 1.00 | code |

Clavia never published an OS file for these models. The 2X OS 1.00 was read for this folder ([sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#firmware-builds-read)); the Nord Lead 2 and Rack 2's OS was not, so the boot sequence below and the 2X rows of the update table are for the 2X only.

## Boot sequence

Nord Lead 2X OS 1.00.

| ID | Step | Tag |
|---|---|---|
| B1 | The reset vector gives a stack at `140000` and a start address of `0000C2` | code |
| B2 | The reset code programs the 68331's chip selects and sets up the serial interface of its queued serial module, which is the MIDI port | code |
| B3 | It copies `18000` bytes (96 KB) from ROM `1001` into RAM at `100000` and runs the OS there: entry `1000C8`, with the base register A4 loaded with `110832`; all OS code addresses its data relative to A4 | code, matches [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md), which reports the copy length as read from the ROM (reported) |
| B4 | The OS boots both DSPs through their host ports with one uploader routine (`10E7C0`), DSP A first, then DSP B, and then sends them a coefficient table and 12 voice-configuration blocks ([D1](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D1)–[D5](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D5)) | code |
| B5 | At start-up, a routine at `100490` walks a single bit across the keyboard and port lines | code; that it is a power-on self test is likely (inferred) |
| B6 | A second path starts at `0000C6`, taken when D6 holds `12345678`: the bootstrap loader ([U4](#U4)) | code |
| B7 | At every power-on, Local is set on and the Special functions off | documented |

### Power-on keys

None documented or reported. The 2X read found no test, service or engineering mode ([S1](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md#S1)); keys held at power-on were not studied as such.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Nord Lead 2 and Rack 2: the OS is changed by fitting a new chip; Clavia offered 1.06 that way and no longer has stock. No MIDI or card update exists in Clavia's documents | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)) |
| U2 | A unit on an older OS needs a chip with 1.06 or its own chip reprogrammed; a programmer and the chip's part number are needed, not given by Clavia | reported ([electro-music.com](https://electro-music.org/forum/post-294871.html)); the steps inferred |
| U3 | Back up programs and performances first, by Dump All or to a card | documented (the dump); its use here inferred |
| U4 | 2X: the ROM holds a serial bootstrap loader. Its entry from reset is `0000C6`, taken when D6 holds `12345678` ([B6](#B6)); the serial-download routine at `000184` sets up the 68331's serial interface again (SCCR0 set to 9), reads bytes from it, which is MIDI, and keeps a checksum near `110602`. The loader streams a new application into RAM, shows its progress as a bar on the front-panel LEDs, and runs it. No chip is changed. Clavia documents no such update and issued no 2X update | code; documented (no update issued) |
| U5 | 2X: the running OS can reach the loader. Entry 63 of a 68-entry command table in RAM at `117C00` is a routine at `1106D8` that jumps to `0000C6` | code |

What starts the 2X's loader from outside (a SysEx message or another trigger), the framing of an image on the wire, and what the checksum near `110602` covers were not read. Persistence was not examined: the code read shows the loader loading into RAM and running the image, and whether an image is ever written back to the ROM or the EEPROM, or is gone at the next power-on, is open ([Q5](#Q5)). So the loader is a reset-time serial loader; it is not known to make a unit recoverable, nor to be an owner's update path.

## Custom firmware

Nord Lead 2X OS 1.00; nothing here is known to hold for the Nord Lead 2 or Rack 2, whose route is the OS chip ([U2](#U2)).

| ID | Point | Tag |
|---|---|---|
| CF1 | The 68331 code is fully recovered: 384 functions, the MIDI parser and the DSP boot among them; the image is not encrypted or packed | code |
| CF2 | Both DSP programs are stored plain and can be extracted; they are ordinary DSP56300 code ([D1](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D1)–[D3](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D3)) | code |
| CF3 | A new application can be loaded into RAM over MIDI through the bootstrap loader, and run, with no chip swap, unlike the Nord Lead 2 ([U4](#U4)) | code |
| CF4 | Custom firmware for the 2X is feasible | inferred (from CF1–CF3) |

The read stopped at feasibility: the loader's on-wire framing and the checksum near `110602` were not reversed, whether a loaded image persists was not examined, and no image was built. Those are the unknowns that gate a custom build.

## Open questions

| ID | Question |
|---|---|
| Q1 | The Nord Lead 2's OS chip part, its size, and whether it is socketed on every board |
| Q2 | The Nord Lead 2's CPU and DSP count from a schematic |
| Q3 | Whether the 2X's ROM is a mask ROM or a programmable part |
| Q4 | Whether a Nord Lead 2 image runs on [Gearmulator](https://github.com/dsp56300/gearmulator)'s 2X hardware model |
| Q5 | How the 2X's bootstrap loader is triggered over MIDI, its framing, and what the checksum near `110602` covers; whether a loaded image is ever written back to the ROM or the EEPROM; the other entries of the 68-entry command table at `117C00` |
