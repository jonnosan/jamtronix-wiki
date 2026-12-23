# A-Station: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Novation, *A-Station User Guide* | v1.1 (MAN-AST-UK), 2001, for OS 1.1 | [Focusrite downloads](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/A-Station%20User%20Guide%20-%20EN.pdf) (linked from [Novation's legacy synth page](https://downloads.focusrite.com/novation/synthesisers-legacy/station)) | the documented MIDI implementation |
| W2 | Novation, *A-Station OS 2.1.02 upgrade notes* | 2005, 4 pp. | inside the OS zip (R1) | update steps, clock sources |
| W3 | polynominal.com, A-Station pages and chip photos | | polynominal.com | CPU and DSP parts |

## Firmware builds read

None of these files are in this repo.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | OS 2.1.02 package | `a-station-os2.zip` | 3,021,038 | `a8dcedc0d25928dba185bb5610c9c523bdc2188303bde90aea122258b4f513a0` | [Novation (Focusrite)](https://fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/novation/downloads/10671/a-station-os2.zip) |
| R2 | OS 2.1.02 update file | `astn_2102/astat2102.syx` | 51,900 | `88619a106a9599fd43b3bfb8e2b17a4fd54f8d46bc9cdc40d8013bbfb9222d58` | inside R1 |
| R3 | R2 decoded (F3–F7 in [boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md)): the image the addresses refer to | | 43,008 | `070f8385e235b278a9a48722c3956c715756cd8f9fd67809b2677ab404ab8f6c` | made from R2 |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | GNU binutils built for `h8300-elf` (`objdump`) | disassembly |
| T2 | Our own Python | the decoder, a checker for every block sum and the start and end messages, and a printer for the transmit tables |
| T3 | A MIDI interface and scripts | every "measured" row |
| T4 | Ghidra 12.2 with the H8 processor module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (H8/300H, advanced mode) | decompiling the boot, update, key-handling and transmit code; its auto-analysis was seeded with every call target from the binutils listing and every code pointer in the table area, which recovered about 5 KB of panel code reached only through tables |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Sound Quest MIDI Quest 13](https://www.squest.com/Products/MidiQuest13/Instruments/NovationA-Station/index.html) | an A-Station driver for the documented SysEx (it assumes OS 2.1.02) |
| Y2 | none found | no public firmware analysis of the A-Station or K-Station |
