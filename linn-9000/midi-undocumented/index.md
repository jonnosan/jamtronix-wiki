# Linn 9000: undocumented MIDI

## Summary

The routine that sorts incoming MIDI bytes was read in both programs. It settles what the manual leaves out: clock, transport and SysEx. No screen
reading, button pressing or memory access over MIDI was found.

## Messages

| ID | Message in | 5.17 | 6.62 | Tag |
|---|---|---|---|---|
| U1 | `F8` clock | ignored | moves the sequencer 2 steps of its 48 a quarter note, once started | code |
| U2 | `FA` start | ignored | starts from the beginning, if following is switched on | code |
| U3 | `FB` continue | ignored | goes on from where it is | code |
| U4 | `FC` stop | ignored | stops, if started by MIDI | code |
| U5 | `F2` song position | ignored | its two data bytes are taken | code |
| U6 | `F0` SysEx, and the other `F1`–`F7` | ignored; the data bytes after it are dropped | the same, except U5 | code |
| U7 | `FE` active sensing | ignored | ignored | code |

| ID | Message out | Seen in | Tag |
|---|---|---|---|
| U8 | `F8`, `FA`, `FB`, `FC` | both programs contain code that sends each. When they do was not traced | code |

6.62 has a "Midi: Real-time" screen text that 5.17 lacks (code); it is probably the switch for U1 to U5 (inferred).

**Service functions.** Both programs have the menu texts Memory Test, `Mstat`, `Mtest` and Command List (code). They are on the unit's own menus; no
MIDI message for them was found.

## How it was found

By disassembling the 8088 routine that begins at `0xFAB37` in 5.17 and `0xF6A88` in 6.62. Each compares the incoming byte with `F0`, then `F8`: 5.17 returns at once
for `F8` and above, 6.62 goes on to test each one.

## Open questions

| ID | Question |
|---|---|
| Q1 | When the unit sends clock, and whether it can be switched off |
| Q2 | What the memory test does to stored sequences |
| Q3 | Which version between 5.17 and 6.62 first followed MIDI clock |
