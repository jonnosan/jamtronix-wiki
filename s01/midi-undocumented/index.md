# Akai S01: undocumented MIDI

Everything accepted or sent that the documents leave out.

## Summary

None found. The S01's own SysEx (model byte `57`) is documented to exist but its byte layout was never published, so
the whole format is undocumented; nobody is known to have decoded it, and no firmware was read here.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 47 … 57 …` | the S01's own sample and settings dumps (SOI). Layout not known | documented (that it exists); layout not found |

## How it was found

Not studied: no firmware read, no unit tried, and no third-party work on the S01's MIDI was found in searches of the
usual archives and code hosts.

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of the SOI dumps and of the dump request (the manual says a request is answered: [D15](https://wiki.jamtronix.com/s01/midi-documented/index.md#bulk-dump)) |
| Q2 | Whether the S01 answers a Universal Identity Request |
| Q3 | Which of the two MIDI inputs a dump goes to, or both |
