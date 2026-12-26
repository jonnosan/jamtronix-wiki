# Fostex MR-8mkII / MR-8HD: file and filesystem formats

## Storage

| ID | Medium | How it is reached | Tag |
|---|---|---|---|
| S1 | CompactFlash (MR-8mkII) | the recording medium | code; inferred |
| S2 | ATA hard disk (MR-8HD) | an internal IDE/ATA disk; the image drives it (`ATA BUS`, `Disk Format`, `Advanced Format`) | code |
| S3 | USB | Host and Device modes; card/disk access, and hosting a USB device | code |

## Formats

The audio is WAV, as on the original MR-8. **Project data uses a tagged, XML-ish text format** on the medium:
the image contains tag pairs such as `<VERSION>…</VERSION>`, `<TEMPO_MAP>…</TEMPO_MAP>` and `<TRACKLIST>…</TRACKLIST>`,
and parenthesised field names like `(Tempo)`, `(Track)`, `(SEQ_FRAME_RATE)`, `(PROJ_CLIENT_DATA)`. The same tags
are in the `.adl` edit list on an original MR-8's card ([MR-8 card layout](https://wiki.jamtronix.com/mr-8/file-formats/index.md#card-layout)).
The **full schema was not decoded**, and no mkII or HD card was examined. Disk layout strings
(`Default_Num_Sectors_per_Track`, `Current_Sectors_per_Track`) accompany the ATA disk support.
