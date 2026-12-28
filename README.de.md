# Freie Stimmen für den Caller von HomeDarts

[English](README.md)

Der Caller von [HomeDarts for Autodarts](https://github.com/Dennis-Otto/homedarts-for-autodarts) sagt deine Darts in Home Assistant an. Diese Stimmen sind für alle, die keine Sprachausgabe haben oder eine andere wollen: Du brauchst kein Konto und keinen Schlüssel, sie kosten nichts, und einmal geladen, gehen sie ohne Internet.

<!-- voices -->
| Stimme | Sprache | Hör sie dir an | Ansagen | Wer spricht | Lizenz |
| --- | --- | --- | --- | --- | --- |
| [Cori](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/cori-1) | Englisch | [1](voices/cori-en-gb/sample-1.mp3) · [2](voices/cori-en-gb/sample-2.mp3) · [3](voices/cori-en-gb/sample-3.mp3) | 1565 (30,1 MB) | Piper, en\_GB-cori-high, eine KI<br>Die Stimme dahinter: LibriVox | Public domain |
| [davefx](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/davefx-1) | Spanisch | [1](voices/davefx-es-es/sample-1.mp3) · [2](voices/davefx-es-es/sample-2.mp3) · [3](voices/davefx-es-es/sample-3.mp3) | 1419 (28,5 MB) | Piper, es\_ES-davefx-medium, eine KI<br>Die Stimme dahinter: davefx, OHF-Voice | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [LJ Speech](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/ljspeech-1) | Englisch | [1](voices/lj-speech-en-us/sample-1.mp3) · [2](voices/lj-speech-en-us/sample-2.mp3) · [3](voices/lj-speech-en-us/sample-3.mp3) | 1565 (31,1 MB) | Piper, en\_US-ljspeech-high, eine KI<br>Die Stimme dahinter: The LJ Speech Dataset | Public domain |
| [Pim](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/pim-1) | Niederländisch | [1](voices/pim-nl-nl/sample-1.mp3) · [2](voices/pim-nl-nl/sample-2.mp3) · [3](voices/pim-nl-nl/sample-3.mp3) | 1417 (36,4 MB) | Piper, nl\_NL-pim-medium, eine KI<br>Die Stimme dahinter: Pim, OHF-Voice | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [SIWIS](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/siwis-1) | Französisch | [1](voices/siwis-fr-fr/sample-1.mp3) · [2](voices/siwis-fr-fr/sample-2.mp3) · [3](voices/siwis-fr-fr/sample-3.mp3) | 1414 (25,7 MB) | Piper, fr\_FR-siwis-medium, eine KI<br>Die Stimme dahinter: The SIWIS French Speech Synthesis Database, and the Hi-Fi TTS dataset of NVIDIA | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| [Thorsten](https://github.com/Dennis-Otto/homedarts-voices/releases/tag/thorsten-1) | Deutsch | [1](voices/thorsten-de-de/sample-1.mp3) · [2](voices/thorsten-de-de/sample-2.mp3) · [3](voices/thorsten-de-de/sample-3.mp3) | 1647 (29,0 MB) | Piper, de\_DE-thorsten\_emotional-medium, eine KI<br>Die Stimme dahinter: Thorsten Müller, Thorsten-Voice | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
<!-- end of voices -->

Jede spricht alle Ansagen, die HomeDarts in ihrer Sprache hat, dazu die Sprüche der Stufen *Nett* und *Frech*, die Sätze des Moderators, von der Begrüßung bis zur guten Nacht, die für einen Geburtstag und das, was der Caller noch von früheren Abenden weiß. Die Sprüche für Erwachsene, *Ohne Filter*, sind in keiner. Auch die Dialoge der beiden Kommentatoren sind mit drin.

## So lädst du eine Stimme

Du brauchst HomeDarts 2.31.0 oder neuer. Aktualisiere es zuerst: 2.30 lässt die Geburtstage weg, und sie kommen nicht von selbst nach.

1. Tippe oben auf den Namen einer Stimme und kopiere die Adresse der Seite, die sich öffnet.
2. Öffne in Home Assistant die Einstellungen des Callers und tippe unter **Stimme** auf **Stimmen von anderen**. Das sehen nur Administratoren.
3. Füge die Adresse ein und tippe auf **Ansehen**, dann auf **Anhören**.
4. Gefällt sie dir, tippe auf **Diese Stimme laden** und speichere.

**Du hast schon eine davon?** Tippe in den Einstellungen des Callers neben der Stimme auf **Mehr**, dann auf **Nach neuer Version sehen** und auf **Neue Version laden**. Du bekommst, was darin neu ist. Deine eigenen Dateien und die Namen deiner Spieler bleiben.

**Die Namen deiner Spieler** sind nicht dabei, denn die kennst nur du. Willst du sie hören, richte in Home Assistant [Piper](https://www.home-assistant.io/integrations/piper/) mit derselben Stimme ein. Es ist kostenlos und läuft bei dir zu Hause, und HomeDarts bietet dann an, sie zu ergänzen.

## Wer hinter den Stimmen steht

Hier spricht ein Computer. Gelernt hat er es von Menschen, die stundenlang Bücher vorgelesen und ihre Aufnahmen allen geschenkt haben. **Keiner von ihnen hat diese Sätze gesagt,** die frechen schon gar nicht. Danke an sie alle.

| Stimme | Wer gelesen hat | Wer eine Stimme daraus gemacht hat | Lizenz |
| --- | --- | --- | --- |
| **Thorsten,** Deutsch | Thorsten Müller für sein Projekt [Thorsten-Voice](https://github.com/thorstenMueller/Thorsten-Voice), in mehreren Stimmungen | Das Projekt Piper, aus seiner flämischen Stimme [rdh](https://github.com/r-dh/dutch-vl-tts) | CC0 |
| **Cori,** britisches Englisch | Cori Samuel für [LibriVox](https://librivox.org) | [Bryce Beattie](https://brycebeattie.com/files/tts/) | Gemeinfrei |
| **LJ Speech,** amerikanisches Englisch | Linda Johnson für LibriVox. Keith Ito hat daraus den [LJ Speech Dataset](https://keithito.com/LJ-Speech-Dataset/) gemacht | [Bryce Beattie](https://brycebeattie.com/files/tts/) | Gemeinfrei |
| **davefx,** Spanisch | Dave für die [Stimmdaten](https://github.com/OHF-Voice/voice-datasets) der Open Home Foundation | Das Projekt Piper, aus seiner flämischen Stimme [rdh](https://github.com/r-dh/dutch-vl-tts) | CC0 |
| **SIWIS,** Französisch | Eine professionelle französische Stimme, für die [SIWIS French Speech Synthesis Database](https://datashare.ed.ac.uk/handle/10283/2353) von Junichi Yamagishi, Pierre-Edouard Honnet, Philip Garner und Alexandros Lazaridis | Das Projekt Piper, aus einer Stimme des [Hi-Fi TTS dataset](https://www.openslr.org/109/) von Evelina Bakhturina, Vitaly Lavrukhin, Boris Ginsburg und Yang Zhang von NVIDIA | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de) |
| **Pim,** Niederländisch | Pim für die [Stimmdaten](https://github.com/OHF-Voice/voice-datasets) der Open Home Foundation | Das Projekt Piper, aus seiner flämischen Stimme [rdh](https://github.com/r-dh/dutch-vl-tts) | CC0 |

[Piper](https://github.com/OHF-Voice/piper1-gpl) spricht sie alle, mit den Stimmen aus [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices). Du bist einer dieser Menschen, und hier ist etwas nicht in deinem Sinn? [Sag es uns](https://github.com/Dennis-Otto/homedarts-voices/issues).

## Was darf ich damit machen?

Was du willst: in einer Kneipe abspielen, in einem Video verwenden, etwas Neues daraus machen. Bei fünf von ihnen musst du nichts dazusagen. Bei **SIWIS** gehört eine Zeile dazu:

`Stimme: HomeDarts, mit Piper, aus der SIWIS French Speech Synthesis Database und dem Hi-Fi TTS dataset (CC BY 4.0)`

## Etwas klingt falsch?

Ein Programm hat die Zahlen und die kurzen Ansagen angehört, aber noch niemand hat die niederländische, die französische und die spanische Stimme mit dem Ohr eines Muttersprachlers geprüft: Ist das deine Sprache, sag uns bitte Bescheid, wenn eine Ansage falsch klingt. [Öffne ein Issue](https://github.com/Dennis-Otto/homedarts-voices/issues) mit der Stimme, ihrer Nummer und den Worten, etwa „Thorsten 1, 180“, gern auf Deutsch. Eine bessere Version bekommt ein eigenes Release mit der nächsten Nummer.

## Teile eine eigene Stimme

[Diese Vorlage](https://github.com/Dennis-Otto/homedarts-voice-template) führt dich in zehn Minuten hindurch. GitHub musst du dafür nicht kennen.

## Lizenz

Jede Stimme hat die Lizenz, die in der Tabelle steht. Die anderen Dateien hier stehen unter [MIT-0](LICENSE).
