# Free voices for the caller of HomeDarts

[Deutsch](README.de.md)

The caller of [HomeDarts for Autodarts](https://github.com/Dennis-Otto/homedarts-for-autodarts) calls your darts in Home Assistant. These voices are for everybody who has no speech engine, or wants another one: you need no account and no key, they cost nothing, and once they are loaded, they work without the internet.

<!-- voices -->
| Voice | Language | Listen | Calls | Who speaks | Licence |
| --- | --- | --- | --- | --- | --- |
| [Cori](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/cori-1) | English | [1](voices/cori-en-gb/sample-1.mp3) · [2](voices/cori-en-gb/sample-2.mp3) · [3](voices/cori-en-gb/sample-3.mp3) | 1565 (30.1 MB) | Piper, en\_GB-cori-high, an AI<br>The voice behind it: LibriVox | Public domain |
| [davefx](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/davefx-1) | Spanish | [1](voices/davefx-es-es/sample-1.mp3) · [2](voices/davefx-es-es/sample-2.mp3) · [3](voices/davefx-es-es/sample-3.mp3) | 1419 (28.5 MB) | Piper, es\_ES-davefx-medium, an AI<br>The voice behind it: davefx, OHF-Voice | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [LJ Speech](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/ljspeech-1) | English | [1](voices/lj-speech-en-us/sample-1.mp3) · [2](voices/lj-speech-en-us/sample-2.mp3) · [3](voices/lj-speech-en-us/sample-3.mp3) | 1565 (31.1 MB) | Piper, en\_US-ljspeech-high, an AI<br>The voice behind it: The LJ Speech Dataset | Public domain |
| [Pim](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/pim-1) | Dutch | [1](voices/pim-nl-nl/sample-1.mp3) · [2](voices/pim-nl-nl/sample-2.mp3) · [3](voices/pim-nl-nl/sample-3.mp3) | 1417 (36.4 MB) | Piper, nl\_NL-pim-medium, an AI<br>The voice behind it: Pim, OHF-Voice | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [SIWIS](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/siwis-1) | French | [1](voices/siwis-fr-fr/sample-1.mp3) · [2](voices/siwis-fr-fr/sample-2.mp3) · [3](voices/siwis-fr-fr/sample-3.mp3) | 1414 (25.7 MB) | Piper, fr\_FR-siwis-medium, an AI<br>The voice behind it: The SIWIS French Speech Synthesis Database, and the Hi-Fi TTS dataset of NVIDIA | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| [Thorsten](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/thorsten-1) | German | [1](voices/thorsten-de-de/sample-1.mp3) · [2](voices/thorsten-de-de/sample-2.mp3) · [3](voices/thorsten-de-de/sample-3.mp3) | 1647 (29.0 MB) | Piper, de\_DE-thorsten\_emotional-medium, an AI<br>The voice behind it: Thorsten Müller, Thorsten-Voice | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
<!-- end of voices -->

Each says every call that HomeDarts has in its language, the *nice* and *cheeky* sayings, the sentences of the host, from the welcome to the good night, those for a birthday, and what the caller remembers of earlier evenings. The sayings for adults, *no filter*, are in none of them. The dialogues of the two commentators are in there as well.

## Load a voice

You need HomeDarts 2.31.0 or newer. Update it first: 2.30 leaves the birthdays out, and they don't follow by themselves.

1. Tap the name of a voice above, and copy the address of the page that opens.
2. In Home Assistant, open the settings of the caller and, under **Voice**, tap **Voices from others**. Only administrators see it.
3. Paste the address, and tap **Look at it**, then **Listen**.
4. If you like it, tap **Load this voice**, and save.

**You have one of them already?** In the settings of the caller, tap **More** beside the voice, then **Look for a newer version** and **Load the new version**. You get what is new in it. Your own files and the names of your players stay.

**The names of your players** aren't in it, as nobody but you knows them. If you want to hear them, set up [Piper](https://www.home-assistant.io/integrations/piper/) in Home Assistant with the same voice. It is free and works at home, and HomeDarts then offers to add them.

## Who is behind the voices

A computer speaks here. It has learned that from people who have read books aloud for hours, and have given their recordings to everybody. **Not one of them has said these sentences,** the cheeky ones least of all. Thank you to all of them.

| Voice | Who has read | Who has made a voice of it | Licence |
| --- | --- | --- | --- |
| **Thorsten,** German | Thorsten Müller, for his project [Thorsten-Voice](https://github.com/thorstenMueller/Thorsten-Voice), in several moods | The Piper project, from its Flemish voice [rdh](https://github.com/r-dh/dutch-vl-tts) | CC0 |
| **Cori,** British English | Cori Samuel, for [LibriVox](https://librivox.org) | [Bryce Beattie](https://brycebeattie.com/files/tts/) | Public domain |
| **LJ Speech,** American English | Linda Johnson, for LibriVox. Keith Ito has made the [LJ Speech Dataset](https://keithito.com/LJ-Speech-Dataset/) of it | [Bryce Beattie](https://brycebeattie.com/files/tts/) | Public domain |
| **davefx,** Spanish | Dave, for the [voice datasets](https://github.com/OHF-Voice/voice-datasets) of the Open Home Foundation | The Piper project, from its Flemish voice [rdh](https://github.com/r-dh/dutch-vl-tts) | CC0 |
| **SIWIS,** French | A professional French speaker, for the [SIWIS French Speech Synthesis Database](https://datashare.ed.ac.uk/handle/10283/2353) by Junichi Yamagishi, Pierre-Edouard Honnet, Philip Garner and Alexandros Lazaridis | The Piper project, from a voice of the [Hi-Fi TTS dataset](https://www.openslr.org/109/) by Evelina Bakhturina, Vitaly Lavrukhin, Boris Ginsburg and Yang Zhang of NVIDIA | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Pim,** Dutch | Pim, for the [voice datasets](https://github.com/OHF-Voice/voice-datasets) of the Open Home Foundation | The Piper project, from its Flemish voice [rdh](https://github.com/r-dh/dutch-vl-tts) | CC0 |

[Piper](https://github.com/OHF-Voice/piper1-gpl) speaks them all, with the voices from [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices). Are you one of these people, and something here isn't right for you? [Tell us](https://github.com/Dennis-Otto/homedarts-voices/issues).

## What may I do with them?

Whatever you like: play them in a bar, use them in a video, make something new of them. For five of them, you have to say nothing. For **SIWIS,** add one line:

`Voice: HomeDarts, with Piper, from the SIWIS French Speech Synthesis Database and the Hi-Fi TTS dataset (CC BY 4.0)`

## Something sounds wrong?

A program has listened to the numbers and the short calls, but no native speaker has checked the Dutch, French and Spanish voices yet: if you are one, please tell us about every call that sounds wrong. [Open an issue](https://github.com/Dennis-Otto/homedarts-voices/issues) with the voice, its number and the words, such as "Cori 1, 180". A better version gets a release of its own, with the next number.

## Share a voice of your own

[This template](https://github.com/Dennis-Otto/homedarts-voice-template) leads you through it in ten minutes. You don't have to know GitHub.

## Licence

Each voice has the licence that is in the table. The other files here are [MIT-0](LICENSE).
