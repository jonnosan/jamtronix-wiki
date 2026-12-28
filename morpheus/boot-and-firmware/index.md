# E-mu Morpheus and UltraProteus: boot and firmware

## Firmware images

| ID | Item | Tag |
|---|---|---|
| V1 | no version number, chip type or image of either model was found in any source read | — |
| V2 | E-mu's other modules of the time keep their program in a pair of EPROMs ([Proteus](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md), [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md)), so the same is likely here | inferred |

## Boot sequence

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | both cursor keys held at power-on (UltraProteus) | diagnostics; the owner's advice is to use only its initialise and reboot items | initialise does | reported ([polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)); on the Morpheus inferred |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | none documented; a chip swap is the likely route | inferred |
| U2 | back up presets, hyperpresets and midimaps over SysEx first ([emorphed](https://github.com/lentferj/emorphed), [Morphedit](https://github.com/SaintFlipper/morphedit)) | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program chips: type, size, socketed or not |
| Q2 | The OS versions released, and how a unit shows its version |
| Q3 | Whether the Morpheus has the UltraProteus's diagnostics keys |
