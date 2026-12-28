# Simmons SDS 9: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | one 27128 EPROM, 16 KB, at IC47 | not named in the documents read | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| V2 | Snare and rim sounds | separate 2764 or 27128 EPROMs behind the hatch; Simmons sold a library of them | — | documented; reported (the parts) |

Simmons published no program image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit always powers up in play mode on factory kit A1 (bank A lit, display 1) | documented |
| B2 | a power-up error code "F" exists; the user guide gives it a section, not read here | documented (the section's title) |
| B3 | the reset line holds the CPU while the supply settles; the RAM's supply switches to the battery when the mains goes | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |

### Power-on keys

None found in the pages read.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no loader and no update over MIDI or tape; a new program means a new 27128 at IC47 | inferred |
| U2 | back up first: the user kits, the kit sequence and the MIDI settings go to cassette or over MIDI | documented |
| U3 | the snare and rim EPROMs are owner-replaceable: Simmons's EPROM Blower records new samples into them | documented; reported ([Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which program versions exist (an owners' dump that circulates is labelled 6.0), and what changed between them |
| Q2 | What power-up error "F" means: a lost battery, a checksum, a missing EPROM |
| Q3 | Whether the program EPROM is socketed, and whether a test mode exists |
