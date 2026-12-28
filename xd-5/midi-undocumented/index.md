# Kawai XD-5: undocumented MIDI

## Summary

None found; no firmware was read. Kawai's manual gives the frame and dump requests but no parameter-change message
and no data layout; one review notes that Kawai did not use MIDI controllers to reach internal functions, only Volume, program changes and an RPN for fine tune (reported: [Music Technology](https://www.muzines.co.uk/articles/kawai-xd5/2168)).
Kawai's own factory banks ([Kawai US downloads](https://kawaius.com/faq/what-downloads-are-available-for-other-kawai-legacy-digital-instruments-xd-5-z1000-gb-drp-r50))
are the obvious material for decoding the dump layouts.

## Messages

None.

## How it was found

From the owner's manual and a review.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the XD-5 takes a single-parameter message, as the K4's SysEx family does with its own function numbers |
| Q2 | The full dump-request table (function and subcommand per type), legible in a clean scan of the manual's page 52 |
| Q3 | The layouts of single, kit and output patches, from Kawai's published factory banks |
| Q4 | Whether a received "write" or "all data" dump obeys INT PROTECT |
