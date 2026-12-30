# Simmons SDS 9: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Simmons, SDS 9 user guide | April 1985; a 16-page copy (contents, setup, play, modes) | [ManualsLib](https://www.manualslib.com/manual/1062380/Simmons-Sds-9.html) | concept, sockets, playing, modes, the chapter list |
| D2 | SDS 9 schematics, redrawn by an owner | 2004–2006, 16 pages | [Internet Archive](https://archive.org/details/sm_SDS9-schematics) | the computer, converters, multiplexers, voices and outputs; the address decode |
| D3 | Simmons, SDS 9 owner's manual | 56 pages | [ManualsLib](https://www.manualslib.com/manual/1000929/Simmons-Sds-9.html) | not read |
| D4 | Reverb listing photos of an SDS 9 | listing 84797250 | [Reverb](https://reverb.com/item/84797250-simmons-sds9-6-channel-drum-synthesizer-1985-black) | the panel drawing; the snare, rim A and rim B EPROM labels |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

Not linked here: the images are not the maker's to share.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | main program 6.0 (27128, IC47) | 16,384 bytes | `1eaf9ceb07b42294201ba08346a67cbd418b2360a7fd1e95a427e737e1c157c0` | a dump shared publicly |
| R2 | rim A sounds (sound EPROM) | 8,192 bytes | `8cdceb7b219dd2214894471dcf3e7a32f29ad7377d63c0a1e23d91dd7b5c8622` | the same dump |
| R3 | rim B sounds (sound EPROM) | 16,384 bytes | `5ee4e665fc42f3dce713a544dea8ae538634b308b31029dec870e9891371ac51` | the same dump |
| R4 | snare sounds (sound EPROM) | 8,192 bytes | `d70328d42e39c46c980eb33bfc77630799da4a5c20c357e3a33906a85aab362a` | the same dump |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `8051:BE:16:default` | the 6.0 program: start-up, interrupts, serial set-up, the note path |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Electronics & Music Maker, Aug 1985: Simmons' 9th](https://www.muzines.co.uk/articles/simmons-9th/9117) | Nigel Lord's review: voices, snare EPROMs and the EPROM blower, echo, MIDI, tape |
| A2 | [Home & Studio Recording, Sep 1985: Simmons SDS9](https://www.muzines.co.uk/articles/simmons-sds9/8359) | Nigel Lord and Paul White: each voice's parameters, the three snare EPROMs, Auto Trigger's four modes |
| A3 | [International Musician & Recording World, Jul 1985: Simmons SDS9](https://www.muzines.co.uk/articles/simmons-sds9/12562) | review |
| A4 | [One Two Testing, Jul 1985: Simmons SDS9](https://www.muzines.co.uk/articles/simmons-sds9/11803) | review |
| A5 | [StillNotWorking/sds7mrkII](https://github.com/StillNotWorking/sds7mrkII) | a replacement CPU and memory board for the SDS7, a related Simmons brain |
| A6 | [MikeMnemonic/Simmons_SDS6_Emulator](https://github.com/MikeMnemonic/Simmons_SDS6_Emulator) | an emulation of the SDS6 sequencer |
| A7 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Simmons entry (28 Dec 2026) |
| A8 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Simmons heading (28 Dec 2026) |
