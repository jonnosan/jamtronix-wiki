# Behringer FBQ2496: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**Not studied.** No firmware image has been found and no unit examined, so nothing undocumented is known yet. The
manual documents only control changes ([midi-documented.md](https://wiki.jamtronix.com/fbq2496/midi-documented/index.md)), yet promises firmware updates over
MIDI [documented], which suggests the firmware takes at least one SysEx message Behringer does not describe
[inferred].

## Messages

None found.

## How it was found

Not yet. The places to look first, by analogy with the siblings:

| ID | What | Why | Tag |
|---|---|---|---|
| L1 | a Behringer SysEx frame (`F0 00 20 32 …`) with an identify command | the [DEQ2496](https://wiki.jamtronix.com/deq2496/midi-documented/index.md) and [REV2496](https://wiki.jamtronix.com/rev2496/midi-documented/index.md) both answer one | inferred |
| L2 | a firmware-write command like the DEQ2496's `34` | the manual's promise of MIDI updates; [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) handles the FBQ1000's firmware the DEQ2496's way | inferred; reported ([Malvineous/behringerctl](https://github.com/Malvineous/behringerctl)) |
| L3 | a settings dump or read-back | the manual says MIDI OUT sends program data and status information, without saying what | documented; inferred |
| L4 | model bytes to try | the siblings' are documented or known: DEQ2496 `12`, REV2496 `16`, FBQ1000 `1F` (by [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl)); `7F` reaches any Behringer product, so an identify sent to model `7F` should name the unit and its software version in its answer (`02` and ASCII text) | documented (the [REV2496](https://wiki.jamtronix.com/rev2496/midi-documented/index.md), `7F` included, and the [DEQ2496](https://wiki.jamtronix.com/deq2496/midi-documented/index.md) model `12`); code (the DEQ2496's `7F` wildcard); reported ([Malvineous/behringerctl](https://github.com/Malvineous/behringerctl)); inferred (that the FBQ2496 answers) |
| L5 | power-on keys | the siblings' boot loaders listen with a key held at power-on (UTILITY, SETUP); the FBQ2496's twelve keys are untried | reported (sibling pages); inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the unit answer a Behringer identify request, and with which model byte? |
| Q2 | Does it accept a firmware upload over SysEx, and from a boot loader or the application? |
| Q3 | What does MIDI OUT send, and when? |
| Q4 | Is there any way to read the filters the unit has set (frequency, bandwidth, gain) back over MIDI? |
