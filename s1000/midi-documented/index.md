# Akai S1000 family: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai's S1000 MIDI system exclusive document, read through Frank Neumann's transcription of 25 Jan 2002 on [lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html), which says it is unverified; a scan is on the [Internet Archive](https://archive.org/details/Akai_S1000_SysEx_format) | messages, encoding | documented |
| R2 | Akai UK's notes on S1000 software version 2.0 (1989), [Internet Archive](https://archive.org/details/s-1000-software-update-features) | MIDI features added in 2.0 | documented |
| R3 | S1000 owner's manual for version 2.0, [Internet Archive](https://archive.org/details/synthmanual-akai-s1000-owners-manual-v2.0) | listed; not read for this page | documented |

Details in [sources.md](https://wiki.jamtronix.com/s1000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 47 cc ff 48 … F7`: Akai's maker ID `47`, the exclusive channel `cc` (0 to 127), the function code `ff`, then the model byte `48` (S1000) | documented |
| V2 | Numbers | several 7-bit bytes, least significant first | documented |
| V3 | Block data | program, keygroup, sample header, drum and miscellaneous blocks are sent as two bytes per byte: low nibble, then high nibble | documented |
| V4 | Names | 12 characters in Akai's own code, not ASCII: 0–9 are the digits, 10 a space, 11–36 A to Z, 37 `#`, 38 `+`, 39 `-`, 40 `.` | documented |
| V5 | Sample data | 16-bit, in MIDI Sample Dump Standard packets (with retransmission of packets that fail their checksum) | documented |
| V6 | Replies | a write (program, keygroup, sample header) answers with REPLY: 0 = done, 1 = error. A request for a number past the last item answers with an error, not data | documented |
| V7 | Blocks | program, keygroup and sample header blocks are about 150 bytes; memory holds about 480 blocks; a program is one block plus one per keygroup, each keygroup with four velocity zones | documented |

## Messages

### Status, lists and headers

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | `00` RSTAT | asks for the status | R1 | documented |
| E2 | `01` STAT | status: software version, free and total blocks and sample words, exclusive channel | R1 | documented |
| E3 | `02` RPLIST / `03` PLIST | asks for / sends the names of the programs in memory | R1 | documented |
| E4 | `04` RSLIST / `05` SLIST | the same for samples | R1 | documented |
| E5 | `06` RPDATA / `07` PDATA | asks for / sends or receives a program's common block | R1 | documented |
| E6 | `08` RKDATA / `09` KDATA | the same for one keygroup | R1 | documented |
| E7 | `0A` RSDATA / `0B` SDATA | the same for a sample header | R1 | documented |
| E8 | `0E` RDDATA / `0F` DDATA | the same for the drum trigger input settings | R1 | documented |
| E9 | `10` RMDATA / `11` MDATA | the same for the miscellaneous settings | R1 | documented |

### Sample data

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E10 | `0C` RSPACK | asks for sample data packets: start address, count, and a reduction option (interval, average or peak) | R1 | documented |
| E11 | `0D` ASPACK | tells the sampler to accept sample packets | R1 | documented |
| E12 | `1D` CASPACK | listed in the code table, not described | R1 | documented |
| E13 | Standard sample dump | a dump header received is taken as a new sample; packets follow. A sample made this way is named `MIDI nnnnn` | R1 | documented |

### Deleting and settings

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E14 | `12` DELP | deletes a program and its keygroups | R1 | documented |
| E15 | `13` DELK | deletes a keygroup | R1 | documented |
| E16 | `14` DELS | deletes a sample's header and data | R1 | documented |
| E17 | `15` SETEX | sets the sampler's exclusive channel | R1 | documented |
| E18 | `16` REPLY | the answer to a write: 0 = done, 1 = error | R1 | documented |

### Channel messages added in version 2.0

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E19 | Program change | can load a hard-disk volume: each volume can be given a load number, and that program change loads it | R2 | documented |
| E20 | Controller 67 (soft pedal) | can lower loudness and other targets, set on the MASTER TUNE page | R2 | documented |
| E21 | MIDI receive monitor | can show one channel or all | R2 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit here. Notes from others:

| ID | The document | Reported | Tag |
|---|---|---|---|
| X1 | the header layout of SDATA leaves out the channel byte, and MDATA writes a different letter where the channel goes | read as slips in the document by its transcriber ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |
| X2 | 150-byte program and keygroup blocks | confirmed on an S1000 over SCSI | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| X3 | a request past the last item gives an error | the whole-block requests do this on an S3000XL, which carries the same set | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
