# Akai SG01: boot and firmware

## Firmware images

| ID | Item | Tag |
|---|---|---|
| V1 | no version, chip type or image was found for any of the three models | — |

## Boot sequence

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | DATA UP + DATA DOWN held at power-on | factory reset | yes: settings and the edited sound | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | none documented; a chip change is the likely route | inferred |
| U2 | save the edited sounds as a SysEx dump first; only the last edit survives power-off anyway | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program chip: mask ROM or EPROM, socketed or not |
| Q2 | Whether the three models share one program, with only the sound ROM changed |
| Q3 | Whether any test mode exists |
