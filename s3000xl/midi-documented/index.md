# Akai S3000XL family: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit by us.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai's S2000/S3000XL/S3200XL MIDI system exclusive document, read through Frank Neumann's transcription of 26 Jan 2002 on [lakai](https://lakai.sourceforge.net/docs/s2000_sysex.html), which says it is unverified; a scan is in the [Internet Archive's S3000XL item](https://archive.org/details/S3000XLOM) | the XL additions | documented |
| R2 | the S2800/S3000/S3200 and S1000 documents ([S3000 family](https://wiki.jamtronix.com/s3000/midi-documented/index.md#sources)) | the inherited sets | documented |

Details in [sources.md](https://wiki.jamtronix.com/s3000xl/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 47 cc ff 48 …`, the same model byte `48` as the S1000 and S3000 | documented |
| V2 | Requests | carry no data; data messages carry an offset and a length, then nibbled data, low nibble first | documented |
| V3 | Inherited | most of the S3000 set holds for the S2000 and the XL models | documented |

## Messages

### Multi

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | `41` | request multi data: selector 0 the header, 1 a part | R1 | documented |
| E2 | `42` | multi data, the same selectors | R1 | documented |
| E3 | the multi | 16 parts, each pointing to a program and a MIDI channel; the header and parts are fetched separately, not in one request | R1 | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E4 | Program change | chooses the multi part by its MIDI channel, whatever channel the part is set to; the S3000's program change behaviour no longer holds | R1 | documented |
| E5 | Note on | can start sampling, or a hard-disk take (with a delay) | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| E6 | Start | can start a take | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| E7 | Standard MIDI Files | played from a DOS floppy, format 0 or 1, and sent out of MIDI OUT; a way to send stored SysEx | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl), [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |

### Modes

| ID | Item | Value | Source | Tag |
|---|---|---|---|---|
| E8 | Modes | eleven from eight mode keys: SINGLE, MULTI, SAMPLE, EFFECTS, an EDIT version of each, LOAD, SAVE, GLOBAL (MIDI and system settings) | R1 | documented |

## Where the unit differs from the documents

Tried on an S3000XL running OS 2.00 by [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) (reported); not by us.

| ID | The document | Reported | Tag |
|---|---|---|---|
| X1 | a request past the last item gives an error | true of the S1000 whole-block requests; the S3000 extended requests (`27`–`38`) return the previous request's data instead, well formed and with no error | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X2 | STAT gives the software version as two bytes, minor then major | OS 2.00 sends `00 11`, which reads as 17.00 | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X3 | every write is answered by REPLY | confirmed; an acknowledged write takes about 75 ms | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X4 | the screen follows a write unless bit 13 holds it back | confirmed: the panel redrew itself after a write | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X5 | the program header's polyphony | stores 31 where the panel shows 32 | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X6 | a name change by whole block deletes an item of the same name | byte-offset writes of a name do not | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X7 | the S2000 OS's SysEx table | holds the S1000 and S3000 functions; byte-offset writes change only the bytes named and are not range-checked | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
