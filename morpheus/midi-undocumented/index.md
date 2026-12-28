# E-mu Morpheus and UltraProteus: undocumented MIDI

## Summary

None found. No firmware was read. The family's remote front panel, documented for the
[Proteus SoundEngine](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (commands `17`, `18`, `19`) and read
from the [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md)'s code, is a lead for product `0C`; nobody is reported to have
tried it.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 0C dd 17 F7` | front panel request, by analogy with the SoundEngine | inferred; untried |
| U2 | `F0 18 0C dd 19 0s F7` | switch press, by analogy | inferred; untried |

## How it was found

Not found: these are leads from relatives' documents and code. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether `17` and `19` work under product `0C` |
| Q2 | What the manual's command list holds beyond the pages read here |
