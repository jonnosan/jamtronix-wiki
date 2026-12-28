# Access Virus: documented MIDI implementation

What Access documents, restated in our own words. Nothing was tried on a unit.

## Sources

The SysEx appendix and system chapters of Access's manuals: Virus C (OS 5/6) ([virus.info](https://www.virus.info/download/170)), Virus Rack XL ([virus.info](https://www.virus.info/download/175)), Virus B OS 4 with its OS 4.5 addendum ([virus.info](https://www.virus.info/download/181)), Virus Rack ([virus.info](https://www.virus.info/download/183)) and Virus A OS 2 with the 2.5.2 addendum ([virus.info](https://www.virus.info/download/185)). The tables below follow the Virus C manual; the older models use the same header and message numbers (documented in each manual, not compared byte for byte). Details in [sources.md](https://wiki.jamtronix.com/virus/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 00 20 33 01 dd …  F7`: Access's three-byte maker ID, product `01` (Virus), device ID `dd` | documented |
| N2 | Device ID | `00`–`0F` addresses one unit; `10` is omni. Set as MIDI DEVICE ID in the SYSTEM menu | documented |
| N3 | Parameter pages | a single sound is two pages of 128 one-byte parameters, A and B (256 bytes); page C holds multi and global parameters | documented |
| N4 | Part number | `00`–`0F` for the sixteen multi parts, `40` for the single buffer in single mode | documented |
| N5 | Checksum | on dumps: the sum of device ID, message byte, bank, program and the 256 data bytes, AND `7F`; optional. A dump with a wrong checksum is still taken, with an error on the display | documented |
| N6 | Page A by CC, page B by poly pressure | page A parameters also travel as control changes, page B as polyphonic pressure (`An nn vv`); each can be switched to SysEx only (MIDI CONTROL LowPage, HiPage). Page C is SysEx only | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Control change `Bn nn vv` | page A parameter `nn`; performance controllers (mod wheel, volume, hold) are not stored with a sound. With several parts on one channel, a sound parameter reaches only the lowest-numbered part | Virus C manual, appendix | documented |
| C2 | Poly pressure `An nn vv` | page B parameter `nn`, when HiPage is set to PolyPrs; not for use with a keyboard that sends poly pressure | appendix | documented |
| C3 | Program change, bank select | select singles and multis; each can be disabled in the SYSTEM menu (PROGRAM CHANGE ENABLE, MULTI PROGRAM CHANGE ENABLE) | system chapter | documented |
| C4 | MIDI clock | tempo for arpeggiators, LFOs and delay when CLOCK RX is on; the internal clock runs 63–190 BPM otherwise | system chapter | documented |

### SysEx parameter change and program change

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | `F0 00 20 33 01 dd 70 pp nn vv F7` | set page A parameter `nn` of part `pp` | appendix | documented |
| P2 | `… 71 pp nn vv F7` | set page B parameter | appendix | documented |
| P3 | `… 72 pp nn vv F7` | set page C (multi and global) parameter; the part byte is ignored for parameters that aren't per part | appendix | documented |
| P4 | `… 72 pp 1F vv F7` | part bank select, acted on at the next program change | tips chapter | documented |
| P5 | `… 72 pp 20 vv F7` | part bank change, at once | tips chapter | documented |
| P6 | `… 72 pp 21 vv F7` | part program change | tips chapter | documented |
| P7 | `… 72 00 69 vv F7` | multi program change. P4 to P7 work whatever the program change switches say | tips chapter | documented |

### Dumps and requests

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `… 10 bb ss <256 bytes> cs F7` | single dump: bank `00` is an edit buffer (`ss` = part, or `40`), `01`–`04` banks A–D | appendix | documented |
| D2 | `… 11 bb mm <256 bytes> cs F7` | multi dump: bank `00` the multi edit buffer, `01` the multi bank | appendix | documented |
| D3 | `… 30 bb ss F7` | single request | appendix | documented |
| D4 | `… 31 bb mm F7` | multi request | appendix | documented |
| D5 | `… 32 bb F7` | single bank request, banks A–D | appendix | documented |
| D6 | `… 33 01 F7` | multi bank request | appendix | documented |
| D7 | Bank and total dumps sent back | replace the RAM banks they name without asking; Access warns to back up the RAM banks first | sequencer chapter | documented |
| D8 | `… 34 F7` | arrangement request: the current multi and the singles its parts use | appendix | documented |
| D9 | `… 35 F7` | global request | appendix | documented |
| D10 | `… 36 F7` | total request: everything | appendix | documented |
| D11 | `… 37 00 ss F7` | controller dump request for part `ss`: the current values as CCs and poly pressure, for editors | appendix | documented |
| D12 | MIDI DUMP TX, MIDI DUMP RX | the same dumps started from the panel (SYSTEM menu); RX can verify an incoming dump against memory instead of storing it | system chapter | documented |

### OS update

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| U1 | the OS file | a standard MIDI file of SysEx; its bytes are not documented (see [midi-undocumented.md](https://wiki.jamtronix.com/virus/midi-undocumented/index.md#X1)) | update chapter | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The Virus B and Rack manuals warn that an OS for one hardware revision or model is refused by another with an error; which bytes carry that check is not documented.
