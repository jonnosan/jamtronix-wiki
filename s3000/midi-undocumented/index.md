# Akai S3000 family: undocumented MIDI

Everything accepted or sent that the documents read here leave out. No firmware was read for this page, and no
finding here was made on an S2800, S3000, S3200 or CD3000 itself: the rows carry over others' work on the S1000 and the
XL models, and say so.

## Summary

Little is known beyond Akai's own document. The SCSI path that carries SysEx on the S1000 and the S2000 very probably
exists here too, and the extended header access probably shares the XL models' lack of range checks. Both are untried.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | SCSI commands `09`, `0C`, `0D`, `0E` | SysEx and raw sample data over SCSI, as on the S1000 ([S1000 family](https://wiki.jamtronix.com/s1000/midi-undocumented/index.md#sysex-and-samples-over-scsi)) and the S2000 ([S3000XL family](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#scsi-remote)) | inferred |
| U2 | extended reads (`27`–`38`) past the last item | answered with the previous read's data on an S3000XL | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) for the XL; inferred here |
| U3 | Universal Identity Request | the XL family answers only on its own exclusive channel and has no broadcast; whether the S3000 answers an identity request is not known | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) for the XL |
| U4 | effects 1–20 | named like reverbs, they sound like a triple echo on the S3000 | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |

## How it was found

Not found here: each row names its source. U1 and U2 are carried over from related models.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the S3000 has the S2000's SCSI front-panel command (`20`) |
| Q2 | Whether extended reads are range-checked on the S3000 |
| Q3 | What functions `20`–`26` do |
| Q4 | Whether the S3000 follows MIDI clock, start or stop, for example for cue lists |
