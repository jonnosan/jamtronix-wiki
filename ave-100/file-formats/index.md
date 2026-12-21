# AVE-100: file and filesystem formats

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | Internal flash from 0x100000 | panel settings: 128 slots of 0x200 bytes, a used slot starting with 0xA5 | code |
| S2 | Internal flash at 0x111000 | the two pads' calibration | code |
| S3 | SDRAM | the looper's recording; lost at power-off, and not reachable from outside except as USB audio | documented; code |

## Formats

Not decoded: no stored item can be read or written from outside the unit, so nothing here has a byte table.
