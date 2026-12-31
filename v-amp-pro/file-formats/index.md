# Behringer V-AMP PRO and BASS V-AMP PRO: file and filesystem formats

How a preset is held, from the code. How it travels over MIDI is in [midi-undocumented.md](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md).

## Storage

| ID | Medium | What it holds | How it is reached | Tag |
|---|---|---|---|---|
| ST1 | External RAM, kept when the power is off | 125 presets, the edit buffer and the settings | the 80C32's external data space ([A9, A10](https://wiki.jamtronix.com/v-amp-pro/hardware/index.md#A9)) | code; documented (kept) |
| ST2 | The program chip | the 125 factory presets, copied back by the power-on reset ([K1](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#K1)) | CODE | code |

How the RAM is kept without power (a battery or otherwise) is not known.

## Formats

| ID | Record | Layout | Tag |
|---|---|---|---|
| R1 | Preset | **48 bytes on the V-AMP PRO, 56 on the BASS**; the last 16 bytes are the name in ASCII, space-padded; the rest are the amp, cabinet, effect and reverb values, not decoded | code |
| R2 | Factory preset table | the same records, back to back: V-AMP PRO CODE `0x5512`–`0x6C81`; BASS file `0x13C5F`–`0x157B6` (its second bank) | code |
| R3 | All-presets dump | the 125 records in order, after `21 7D` ([X6](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X6)) | code |

A 2006 owner's post on [linux-audio-user](https://lists.linuxaudio.org/hyperkitty/list/linux-audio-user@lists.linuxaudio.org/message/MF3WLTMTO2ZJPIB4OSAUFEQSZHYWJHHN/)
reports a patch of about 58 bytes, most of them known to the writer, without saying which model (reported); the
code has 48 and 56.
