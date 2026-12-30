# Yamaha TG77: menu map

For the software described in the TG77 owner's manual (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)); no version is stated. The
TG77's pages form a tree under three modes, Voice, Multi and Utility; F1–F8 under the display pick branches, PAGE ◄ ►
moves between branches, EXIT climbs back, and every page has a JUMP number. This map has the modes, the edit levels
and Utility's four menus; the hundreds of edit pages are summarised. Every row is from the manual, and the Utility
menus' F-key order is inferred from its contents list. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | VOICE, MULTI, UTILITY | the three modes | program change 117 and up switch Voice and Multi mode in direct mode | documented |
| C2 | EDIT/COMPARE | edit the voice or multi in play; again to compare | none | documented |
| C3 | F1–F8; SHIFT for F9–F16 | the functions shown on the bottom line | none | documented |
| C4 | EXIT | up one level | none | documented |
| C5 | PAGE ◄ ► | next or previous function at the same level | none | documented |
| C6 | JUMP; SHIFT + JUMP (MARK) | go to a page by number; mark a page | none | documented |
| C7 | MEMORY, BANK/SELECT | memory (Preset 1, Preset 2, Internal, Card) and bank A–D; in edit, elements and operators | program change | documented |
| C8 | ELEMENT, OPERATOR | choose or mute elements and operators | none | documented |
| C9 | DATA ENTRY slider, −1/+1, cursor keys, number keys, ENTER | values and names | parameter change `F0 43 1n 34` | documented |
| C10 | COPY, EF.BYPASS | copy and store; bypass effects | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> voice: power-on
    voice --> voice_edit: EDIT/COMPARE
    voice --> multi: MULTI
    multi --> voice: VOICE
    multi --> multi_edit: EDIT/COMPARE
    voice --> utility: UTILITY
    multi --> utility: UTILITY
    utility --> utility_system: F1
    utility --> utility_midi: F2
    utility --> utility_card: F3
    utility --> utility_demo: F4
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `voice` | VOICE, memory, bank and number, the voice name | (home) | voice | documented; after the greeting, the mode of the last session, taken here as Voice |
| S2 | `voice-edit` | the voice edit tree: common, elements, operators, filters, EGs, effects | EDIT/COMPARE | | documented |
| S3 | `multi` | MULTI and the multi's 16 parts | MULTI | multi | documented |
| S4 | `multi-edit` | the multi edit tree: parts, output, effects | MULTI, EDIT/COMPARE | | documented |
| S5 | `utility` | the Utility menu | UTILITY | | documented |
| S6 | `utility-system` | System: master tuning, velocity, edit confirm, greeting message | UTILITY, F1 | | documented; F key inferred |
| S7 | `utility-midi` | MIDI: channels and device number, program change and its table, bulk dump | UTILITY, F2 | Bulk Protect | documented; F key inferred |
| S8 | `utility-card` | Card: save to card, load from card, format card | UTILITY, F3 | | documented; F key inferred |
| S9 | `utility-demo` | the demo songs | UTILITY, F4 | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `voice` | after the greeting | none | documented |
| M2 | any | VOICE | `voice` | | program change 117 or 122–124 in direct mode | documented |
| M3 | any | MULTI | `multi` | | program change 118–121 in direct mode | documented |
| M4 | `voice` | EDIT/COMPARE | `voice-edit` | | none | documented |
| M5 | `multi` | EDIT/COMPARE | `multi-edit` | | none | documented |
| M6 | `voice`, `multi` | UTILITY | `utility` | | none | documented |
| M7 | `utility` | F1 | `utility-system` | | none | inferred from the manual's order |
| M8 | `utility` | F2 | `utility-midi` | | none | inferred from the manual's order |
| M9 | `utility` | F3 | `utility-card` | | none | inferred from the manual's order |
| M10 | `utility` | F4 | `utility-demo` | | none | documented |
| M11 | `utility-system`, `utility-midi`, `utility-card`, `utility-demo` | EXIT | `utility` | | none | documented |
| M12 | `utility-demo` | F8 | same | plays or stops a demo song | none | documented |
| M13 | `voice-edit`, `multi-edit` | EDIT/COMPARE | same | compare with the stored data | none | documented |
| M14 | any | JUMP, number, ENTER | same | goes to that page | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything over MIDI | `utility-midi` | bulk dump | documented |
| T2 | Let a bulk dump in | `utility-midi` | Bulk Protect off | documented |
| T3 | Save to a card | `utility-card` | save to card | documented |
| T4 | Hear the demos | `utility-demo` | choose a song, F8 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `utility-card` | load from card replaces internal memory; format card erases a card | documented |
| K2 | `utility-demo` | loading the demo data replaces the voices and multis in use (inferred from the manual's prompt) | inferred |
| K3 | the hidden debug menu (keys not decoded) | its LRD2 item is "init ram", which by its name clears memory | code (the text); inferred (the effect) |

## Remote navigation

No. MIDI selects voices and multis, switches mode in direct program-change mode and edits every parameter by SysEx,
but no documented message presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | The Utility F keys for System, MIDI and Card (M7–M9) |
| Q2 | The JUMP numbers of the Utility pages |
| Q3 | Whether the demo overwrites internal voices or only the edit buffers |
