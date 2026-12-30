# Korg electribe 2: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | electribe MIDI Implementation | revision 1.00, 9 Jan 2015 | [Korg](https://www.korg.com/us/support/download/manual/0/367/2666/) (electribe sampler's: [Korg](https://www.korg.com/us/support/download/manual/0/368/2665/)) | every message in [midi-documented.md](https://wiki.jamtronix.com/electribe-2/midi-documented/index.md) |
| D2 | electribe / electribe sampler Owner's Manual | 2014 | [Korg](https://www.korg.com/us/support/download/manual/0/367/2007/) | the panel, the menus, connections |
| D3 | electribe Parameter Guide | 2014 | [Korg](https://www.korg.com/us/support/download/manual/0/367/3169/) | every parameter page, data utility, the shortcut list |
| D4 | System updates | 2.02 for the synth and the sampler, 21 Jul 2016; synth 1.19, the step before | [synth](https://www.korg.com/us/support/download/software/0/367/2578/), [synth 1.19](https://www.korg.com/us/support/download/software/0/367/3218/), [sampler](https://www.korg.com/us/support/download/software/0/368/2579/) | versions and the update path |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | electribe (synth) OS 2.02, `SYSTEM.VSB`, inside Korg's System Updater `electribe_system_v202.zip` (782,240 bytes, SHA-256 `b80e52a222e73295a910a4e6c7383a5383030b454b388c16176c95f5c690ae52`) | 2,097,408 bytes | `41fc5f1c33209ef381d1c9fef21a72380bcd8d3431c9c1350a964f5c619ab8b8` | [Korg's download page](https://www.korg.com/us/support/download/software/0/367/2578/), freely downloadable; not redistributed here |

Only R1's header, first words, trailer and strings were read; nothing was disassembled.

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | `xxd`, `strings` and a few lines of Python | the header and trailer of R1, its word sum, its strings |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [bangcorrupt/hacktribe](https://github.com/bangcorrupt/hacktribe) ([wiki](https://github.com/bangcorrupt/hacktribe/wiki)) | the sampler patch, the update format, debrick by JTAG and the boot chain ([Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)), the factory test keys ([Test Mode](https://github.com/bangcorrupt/hacktribe/wiki/Test-Mode), from [discussion 109](https://github.com/bangcorrupt/hacktribe/discussions/109)) |
| A2 | [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe) | open replacement firmware; names the AM1802 and ADSP-BF523 |
| A3 | [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts) | the update header (model byte), a SysEx codec |
| A4 | [KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe) | BLECH (BLECHTRIBE) patch set over Korg's own firmware, with a plugin VM; GELUMPE patcher, editor and emulator |
| A5 | [EliasTX09/e2-remote](https://github.com/EliasTX09/e2-remote) (E2 Fernsteuerung) | remote panel over [BLECH](https://github.com/KuhlerBuhler/kuhlers-gelumpe)'s SysEx: buttons, knobs, display |
| A6 | [vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re) | a Ghidra project of the boot loader and firmware |
| A7 | [sk0ll0-dot/Digitribe](https://github.com/sk0ll0-dot/Digitribe) | dual-boot and a USB-boot protocol |
| A8 | [untergeekDE/electribe2-docs](https://github.com/untergeekDE/electribe2-docs) | file formats and specifications |
| A9 | [g-battaglia/e2s-tools](https://github.com/g-battaglia/e2s-tools), [konsumer/electribe_tools](https://github.com/konsumer/electribe_tools), [maks/elfer](https://github.com/maks/elfer), [gallegherplus/e2-pattern-change](https://github.com/gallegherplus/e2-pattern-change) | pattern, sample and SysEx tools |
| A10 | [altstrument: electribe 2](https://altstrument.org/devices/korg-electribe-2) | the catalogue of the above |
| A11 | [APOTHEKKER/PORK-Emulatribe-2](https://github.com/APOTHEKKER/PORK-Emulatribe-2) | a Windows emulator of the electribe 2 and electribe sampler that runs the owner's `SYSTEM.VSB` on an emulated ARM926 and its peripherals, installed through SOFTWARE UPDATE; [Hacktribe](https://github.com/bangcorrupt/hacktribe) and [BLECH](https://github.com/KuhlerBuhler/kuhlers-gelumpe) builds run too |
| A12 | [Kalilinuxloverr/district-e2s](https://github.com/Kalilinuxloverr/district-e2s) | DISTRICT, a fork of [BLECHTRIBE](https://github.com/KuhlerBuhler/kuhlers-gelumpe) 1.4.5 for the sampler: a patch to Korg's 2.02 `SYSTEM.VSB` that adds sample swapping from the card, import preview and an audio-in voice |
| A13 | [JonathanTaquet/Oe2sSLE](https://github.com/JonathanTaquet/Oe2sSLE) ([Its4Nik/Oe2sSLE-Web](https://github.com/Its4Nik/Oe2sSLE-Web), a browser port) | an editor for the sampler's `e2sSample.all` sample library |
| A14 | [daveschroeter/e2sedit](https://github.com/daveschroeter/e2sedit) | an earlier editor for `.all` sample libraries: per-sample loop, stereo, level and tuning fields, categories |
| A15 | [bmink/e2util](https://github.com/bmink/e2util) | shows and manages the patches and settings of both models in readable form |
| A16 | [GOONS: KORG electribe 2](https://djgoons.com/firmware/korg-electribe-2) | a custom-firmware directory's page: [Freetribe](https://github.com/bangcorrupt/freetribe), [BLECHTRIBE](https://github.com/KuhlerBuhler/kuhlers-gelumpe), [Oe2sSLE](https://github.com/JonathanTaquet/Oe2sSLE) |
| A17 | [FW//RADAR: Korg Electribe Sampler](https://fwradar.com/p/korg-electribe-sampler) | a firmware tracker's page for the sampler: Korg's releases 1.16 and 2.02 |
| A18 | [jack126guy: e2sSample.all data format](https://gist.github.com/jack126guy/b2d38db0c96ca247ae1ad385e011fd78) | Partial but concrete spec of the Sampler's sample file: 4096-byte header ("e2s sample all", offsets from byte 88), WAVE files each with an `esli` RIFF chunk (1172 bytes: sample number, 16-byte name, category 0-16 |
| A19 | [keijiro/e2edit](https://github.com/keijiro/e2edit) | Unity project with working code that edits electribe 2 sequence patterns over vendor SysEx (RtMidi); small, 2025-06, UI unfinished. Cross-check for the pattern SysEx rows |
