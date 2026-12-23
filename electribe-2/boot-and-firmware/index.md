# Korg electribe 2: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Official releases: **2.02** for both the electribe (synth) and the electribe sampler, 21 Jul 2016, installed from the SD card; a synth on 1.18 or older goes through 1.19 first, a sampler on 1.15 or older through its own intermediate version | documented ([synth](https://www.korg.com/us/support/download/software/0/367/2578/), [synth 1.19](https://www.korg.com/us/support/download/software/0/367/3218/), [sampler](https://www.korg.com/us/support/download/software/0/368/2579/)) |
| B2 | `SYSTEM.VSB` = a 0x100-byte header + a 0x200000-byte application image; `BOOT.VSB` holds the AIS boot loader | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| B3 | The image is **not encrypted**: Hacktribe is a bsdiff patch over the raw file, checked by SHA-256 | reported ([Hacktribe how-to](https://github.com/bangcorrupt/hacktribe/wiki/how-to)) |
| B4 | The header selects the model; changing it lets the sampler's firmware run on the synth | reported ([bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts)) |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | No power-on key combination is documented by Korg; don't touch the panel while it starts | documented |
| K2 | With BLECH installed, **EXIT held at power-on** boots without the patches | reported ([KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe)) |
| K3 | Others have dual-boot `SYSTEM.VSB` and a USB-boot protocol, mostly tried in simulation | reported ([sk0ll0-dot/Digitribe](https://github.com/sk0ll0-dot/Digitribe)) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | DATA UTILITY > SOFTWARE UPDATE runs the update file copied from Korg's site into the card's KORG folder | documented |
| U2 | A failed write can leave the unit unbootable; recovery is by JTAG (OpenOCD), loading code into DDR | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |

### Alternative firmware and tools

From [altstrument's catalogue](https://altstrument.org/devices/korg-electribe-2) (its [data](https://github.com/philmillman/altstrument)), 20 Dec 2026:

| ID | Entry | Type, status | What | Tag |
|---|---|---|---|---|
| AF1 | [BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/blech-gelumpe)) | firmware, active | patch set for sampler 2.02 (a smaller set for the synth): a plugin VM, a Doom port; GELUMPE = patcher, an emulator that boots the real 2.02 ARM code, editors | reported |
| AF2 | [Hacktribe](https://github.com/bangcorrupt/hacktribe) ([wiki](https://github.com/bangcorrupt/hacktribe/wiki), [altstrument](https://altstrument.org/firmware/korg-electribe-2/hacktribe)) | firmware, archived | bsdiff patch to sampler 2.02: sampling, oscillators, FX, extended MIDI and NRPN | reported |
| AF3 | [Freetribe](https://github.com/bangcorrupt/freetribe) ([docs](https://bangcorrupt.github.io/freetribe-docs/), [altstrument](https://altstrument.org/firmware/korg-electribe-2/freetribe)) | firmware, archived | open replacement firmware and API (developer stage) | reported |
| AF4 | [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-remote)) | tool, active | browser remote panel for BLECH units | reported |
| AF5 | [Electribe 2 Pattern Change](https://github.com/gallegherplus/e2-pattern-change) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-pattern-change)) | tool, active | pattern select by bank select + program change | reported |
| AF6 | [e2s-tools](https://github.com/g-battaglia/e2s-tools) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2s-tools)) | tool, active | library + CLI for sampler libraries, patterns, SysEx dumps | reported |
| AF7 | [Electribe Tools](https://github.com/konsumer/electribe_tools) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/electribe-tools)) | tool, dormant | split and rebuild an all-patterns file | reported |
| AF8 | [Elfer](https://github.com/maks/elfer) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/elfer)) | tool, archived | tracker-style pattern editor over USB MIDI | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Is there a stock test or service mode, by keys or by SysEx? |
| Q2 | What the update header's fields are beyond the model byte (see the projects above) |
