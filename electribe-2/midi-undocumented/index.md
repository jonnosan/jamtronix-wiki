# Korg electribe 2: undocumented MIDI

**We have disassembled no firmware for this device**: Korg's 2.02 image was checked only for its header and its
strings. The undocumented MIDI known so far comes from other people's patched firmware, not from the stock image.

## Summary

- Stock firmware: Korg's implementation looks complete for what it offers (documented); nobody we found reports
  hidden stock messages.
- Against the usual targets, stock: **test mode**: yes, by keys held at power-on (reported: [Hacktribe wiki: Test Mode](https://github.com/bangcorrupt/hacktribe/wiki/Test-Mode)); its pages, among them a MIDI loop-back check, are strings in 2.02 (code); whether any of it answers MIDI is not known. **Screen read** and **button press**: none known on stock firmware.
- Patched firmware adds both: [BLECH](https://github.com/KuhlerBuhler/kuhlers-gelumpe) carries a SysEx channel that
  [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) uses to press buttons, turn knobs, read the display and
  read or write `SYSTEM.VSB` (reported). [Hacktribe](https://github.com/bangcorrupt/hacktribe) adds extended MIDI and
  NRPN on the sampler (reported).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | BLECH SysEx channel | remote panel: buttons, knobs, display read, firmware file read/write; **patched units only** | reported ([EliasTX09/e2-remote](https://github.com/EliasTX09/e2-remote), [altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-remote)) |
| U2 | Hacktribe's extended MIDI | NRPN and more MIDI control on the sampler; **patched units only** | reported ([bangcorrupt/hacktribe](https://github.com/bangcorrupt/hacktribe/wiki)) |

## How it was found

Not by us: from the projects linked above and [altstrument](https://altstrument.org/devices/korg-electribe-2)'s catalogue.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the stock firmware accept anything beyond Korg's list? A public Ghidra project ([vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re)) is the place to start |
| Q2 | Does the factory test mode ([boot-and-firmware.md](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#K4)) send or answer anything over MIDI beyond its loop-back check? |
