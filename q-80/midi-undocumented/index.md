# Kawai Q-80: undocumented MIDI

## Summary

Not studied. No firmware was read, and no source reports a message the Q-80 accepts beyond the documented ones. It
has no documented SysEx of its own, so any device-specific message would be new.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | not known |

## How it was found

Kawai's [owner's manual](https://www.manualslib.com/manual/997918/Kawai-Q-80.html), [Kawai's FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)
and the reviews in [Music Technology](https://www.muzines.co.uk/articles/kawai-q80/1138) and [Sound On Sound](https://www.muzines.co.uk/articles/fighting-hard/4495).
MAME has no Q-80 driver among its [Kawai drivers](https://github.com/mamedev/mame/tree/master/src/mame/kawai).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the program answers any SysEx under Kawai's ID (`40`), such as an identity or dump request |
| Q2 | What a Q-80 sends in reply to a Universal Identity Request (`F0 7E 7F 06 01 F7`); nothing documents one |
| Q3 | Whether DATA DUMP RECEIVE stores every SysEx message, or only those with an `F7` within the 64 KB |
