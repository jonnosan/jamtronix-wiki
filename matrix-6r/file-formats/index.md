# Oberheim Matrix-6R: file and filesystem formats

What user data the Matrix-6R stores and how. The SysEx messages that carry it are in
[midi-documented.md](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM: three 8 KB chips at 2000, 4000 and 6000; the last two write-protected by the rear switch | 100 patches, 50 splits, master data, work RAM | panel, SysEx, cassette | documented (contents); reported, chips ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| M2 | Cassette | all patches, splits and master data; or one patch or split | MASTER 20–23 | documented |
| M3 | SysEx | one patch, all patches with splits and master data | MASTER 10, 11 | documented |

## Formats

### Patch

The same 134-byte layout as the [Matrix-1000](https://wiki.jamtronix.com/matrix-1000/file-formats/index.md#single-patch-134-bytes-unpacked), sent as
nibbles (documented: Matrix-1000 manual; reported: [CMU patch format](https://www.cs.cmu.edu/~eli/music/m6-patch.html)).

### Split

36 data bytes in opcode 02 (documented: Matrix-1000 manual); the fields are not decoded here.

### Cassette

| ID | Operation | What it does | Tag |
|---|---|---|---|
| T1 | 20 STORE ALL | records everything; `SAVE CASS` shown | documented |
| T2 | 21 CHECK ALL | compares a tape with memory | documented |
| T3 | 22 LOAD ALL | replaces all memory; the rear Memory Protect must be off, per-patch protect is ignored | documented |
| T4 | 23 SELECTIVE LOAD | one patch or split from a tape into a chosen number | documented |
| T5 | Errors | CASS ERROR numbers; 10 means the tape runs fast; a tape from a unit with other software can fail to load | documented |

The tape signal is not described in the documents.

### Memory layout

Not decoded.
