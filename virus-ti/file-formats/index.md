# Access Virus TI: file and filesystem formats

## Storage

| ID | Medium | What it holds | Tag |
|---|---|---|---|
| M1 | Update package | the OS 5.1.7.00 file for Access's Control Center: DSP firmwares, preset banks, display images, updater assets ([V1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#V1)) | code |
| M2 | Unit's own memory | the control MCU's OS in its own flash; where the DSP images and presets are kept was not examined | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)); the rest open |

## Formats

| ID | Format | Layout | Tag |
|---|---|---|---|
| R1 | Update package | IFF `FORM` without pad bytes, a `TABL` chunk and 52 member chunks; each DSP firmware a `FORM` of `F###`, `P###` and `S###` sub-chunks, unpacking to 35-byte records plus two checksum bytes ([T1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T1)–[T3](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T3)) | code |
| R2 | Preset banks in the package | carried in the `P` and `S` records; their contents were not decoded here | code |
| R3 | Display images | 43 write-only splash screens for the updater, 128 × 40 pixels at one bit a pixel | code |
| R4 | Updater assets | six HTML, PNG and CSS files for the updater's own screens | code |
| R5 | Preset bank files | described by [danielhuebert/access-virus-ti-preset-format](https://github.com/danielhuebert/access-virus-ti-preset-format), with tools to read and write them; not read here | reported ([danielhuebert/access-virus-ti-preset-format](https://github.com/danielhuebert/access-virus-ti-preset-format)) |
