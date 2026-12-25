# Linn LM-1: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 4 or 8 KB of battery-backed RAM | patterns, chains | the panel | documented |
| M2 | cassette, as two tones (1.3 and 2.1 kHz) | one pattern, one chain with its patterns, or everything | STORE, VERIFY, LOAD | documented |
| M3 | sample EPROMs | the drums | read by the drum generators only | documented |

## Formats

Patterns, chains and the tape data are **not decoded** here. Its successor's are: see the
[LinnDrum's](https://wiki.jamtronix.com/linndrum/file-formats/index.md#formats).

Sample EPROMs hold raw AM6070 codes, one byte a sample, no header; a long drum is simply split over two chips (code: the pairs found join
end to end). The code is described with the [LinnDrum's](https://wiki.jamtronix.com/linndrum/file-formats/index.md#sample-eproms), and [ivop/am6070towav](https://github.com/ivop/am6070towav) converts such chips to WAV.
