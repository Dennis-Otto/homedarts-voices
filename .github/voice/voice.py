"""What the workflow "Share my voice" does with the file from HomeDarts.

`check` takes the voice out of the files of a release and looks at it with the very code with
which HomeDarts loads it. `tell` writes the page of the voice, the readme of this repository.
There is nothing here that you have to change.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import types
import unicodedata
import zipfile
from pathlib import Path, PurePath
from typing import Any, NoReturn

HERE = Path(__file__).parent
CARD, SOUNDS = "voice.json", "voice.zip"
# Between these two lines, the readme has the list of the voices. The rest is yours.
BEGIN, END = "<!-- voices -->", "<!-- end of voices -->"
# The first line of the guide, which makes way for the page of the voice.
GUIDE = "<!-- guide -->"

LANGUAGES = {
    "de": ("German", "Deutsch"),
    "en": ("English", "Englisch"),
    "es": ("Spanish", "Spanisch"),
    "fr": ("French", "Französisch"),
    "nl": ("Dutch", "Niederländisch"),
}
ENGINES = {
    "wyoming": "Piper",
    "elevenlabs": "ElevenLabs",
    "cloud": "Home Assistant Cloud",
    "google_generative_ai_conversation": "Google Gemini",
    "google_translate": "Google Translate",
}
LICENCES = {
    "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC-BY-SA-4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC-BY-NC-4.0": "https://creativecommons.org/licenses/by-nc/4.0/",
}


def homedarts(folder: Path) -> Any:
    """The part of HomeDarts that knows what a voice is, without the rest of it, which only
    runs in Home Assistant."""
    package = types.ModuleType("homedarts")
    package.__path__ = [str(folder)]
    sys.modules["homedarts"] = package
    try:
        from homedarts import voice_package  # type: ignore[import-not-found]
    except ImportError as err:
        stop(f"This version of HomeDarts can't check a voice ({err}). Try again later.")
    return voice_package


def stop(text: str) -> NoReturn:
    """End with what is wrong, for whoever shares the voice."""
    print("::error::" + text.replace("%", "%25").replace("\n", "%0A"))
    summary(f"## The voice isn't shared yet\n\n{text}\n")
    sys.exit(1)


def summary(text: str) -> None:
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(path, "a", encoding="utf-8") as file:
            file.write(text)


# -- check ------------------------------------------------------------------------------


def parts(release: Path, know: Any) -> dict[str, bytes]:
    """The files of a voice in a release: those that HomeDarts has packed into one, or the
    same ones side by side, as a browser may unpack a download by itself."""
    files = {path.name: path for path in sorted(release.iterdir()) if path.is_file()}
    if CARD in files:
        wanted = [name for name in files if is_part(name, know)]
        return {name: files[name].read_bytes() for name in wanted}
    packed = [path for path in files.values() if has_card(path)]
    if not packed:
        stop(
            f"This release has no voice: it needs the file from *Share this voice* in HomeDarts, such as `homedarts-voice-lea.zip`. It has {names(files) or 'no file at all'}."
        )
    if len(packed) > 1:
        stop(
            f"This release has more than one voice: {names(path.name for path in packed)}. Give each a release of its own."
        )
    found = {}
    with zipfile.ZipFile(packed[0]) as package:
        for entry in package.infolist():
            if is_part(entry.filename, know):
                with package.open(entry) as file:
                    found[entry.filename] = file.read(know.MAX_ZIP + 1)
    return found


def is_part(name: str, know: Any) -> bool:
    return name in (CARD, SOUNDS) or know.SAMPLE.fullmatch(name) is not None


def has_card(path: Path) -> bool:
    try:
        with zipfile.ZipFile(path) as package:
            return CARD in package.namelist()
    except (OSError, ValueError, zipfile.BadZipFile):
        return False


def names(files: Any) -> str:
    """Some names for a text: at most ten, and none that writes something else into it."""
    shown = [re.sub(r"[^\w .+()-]", "?", str(name))[:60] for name in files]
    more = f" and {len(shown) - 10} more" if len(shown) > 10 else ""
    return ", ".join(f"`{name}`" for name in shown[:10]) + more


def check(release: Path, target: Path, know: Any) -> Any:
    """Look at a voice as HomeDarts does when somebody loads it, and more strictly in one
    thing: what it would leave out may be the name of a player, so it isn't shared."""
    found = parts(release, know)
    try:
        if len(found[CARD]) > know.MAX_CARD:
            stop(f"`{CARD}` is far too large. {AGAIN}")
        card = know.read_card(found[CARD])
        if card.calls:
            look_at_sounds(card, found, know)
        elif SOUNDS in found:
            stop(
                f"`{CARD}` says that the voice has no sounds, but there are some. {AGAIN}"
            )
    except know.PackageError as err:
        stop(f"{WHAT.get(err.kind, AGAIN)}\n\nWhat HomeDarts says: {err}.")
    target.mkdir(parents=True, exist_ok=True)
    kept = (CARD, SOUNDS, *card.samples) if card.calls else (CARD,)
    for name in kept:
        (target / name).write_bytes(found[name])
    return card


AGAIN = "Make the file with *Share this voice* in HomeDarts once more, and leave it as it is."
WHAT = {
    "engine": "Nobody may pass on what this engine says. Share the recipe of the voice, without its sounds: HomeDarts makes such a file by itself.",
    "slow": "The file takes too long to unpack. " + AGAIN,
}


def look_at_sounds(card: Any, found: dict[str, bytes], know: Any) -> None:
    if missing := [name for name in (SOUNDS, *card.samples) if name not in found]:
        stop(f"{names(missing)} is missing. {AGAIN}")
    with tempfile.TemporaryDirectory() as folder:
        package, inside = Path(folder) / SOUNDS, Path(folder) / "inside"
        package.write_bytes(found[SOUNDS])
        inside.mkdir()
        if left := know.unpack(package, card, inside):
            stop(
                f"These files are no calls of HomeDarts, and may be the names of people: {names(left)}. {AGAIN}"
            )
        # What programs write into a sound unseen, such as a name or a folder.
        written = [
            path.name
            for path in sorted(inside.iterdir())
            if path.suffix in know.AUDIO_TYPES
            and know.clean_sound(path.suffix, path.read_bytes()) != path.read_bytes()
        ]
    if written:
        stop(
            f"In these sounds stands something that isn't heard, such as the name of a computer: {names(written)}. {AGAIN}"
        )
    for name, digest in card.samples.items():
        audio = found[name]
        if (
            len(audio) > know.MAX_SAMPLE
            or hashlib.sha256(audio).hexdigest() != digest
            or not know.is_sound(PurePath(name).suffix, audio)
        ):
            stop(f"`{name}` isn't the sample that `{CARD}` says. {AGAIN}")


# -- tell -------------------------------------------------------------------------------


def slug(name: str, language: str) -> str:
    """The folder of a voice, by its name."""
    text = unicodedata.normalize("NFKD", f"{name} {language}").lower()
    ascii_only = text.encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_only).strip("-")[:60] or "voice"


def plain(text: str) -> str:
    """A text of a card for a table: whatever stands in it is shown, and does nothing."""
    text = re.sub(r"([\\`*_{}\[\]()<>#+!|~&@:.])", r"\\\1", text)
    return text.replace("\\<", "&lt;").replace("\\>", "&gt;").replace("\\&", "&amp;")


def tell(voice: Path, root: Path, page: str) -> None:
    """Keep the card and the samples of a voice in its folder, and write the readmes."""
    card = json.loads((voice / CARD).read_text("utf-8"))
    folder = root / "voices" / slug(card["name"], card["language"])
    folder.mkdir(parents=True, exist_ok=True)
    for path in folder.iterdir():
        path.unlink()
    for path in voice.iterdir():
        if path.name != SOUNDS:
            (folder / path.name).write_bytes(path.read_bytes())
    kept = json.dumps(card | {"page": page}, ensure_ascii=False, indent=1)
    (folder / CARD).write_text(kept + "\n", "utf-8", newline="\n")

    cards = {
        path.parent: json.loads(path.read_text("utf-8"))
        for path in sorted((root / "voices").glob(f"*/{CARD}"))
    }
    for name, german in (("README.md", False), ("README.de.md", True)):
        write_readme(root, name, cards, german)


def write_readme(
    root: Path, name: str, cards: dict[Path, dict[str, Any]], german: bool
) -> None:
    readme = root / name
    text = readme.read_text("utf-8") if readme.is_file() else GUIDE
    if text.startswith(GUIDE):
        text = (HERE / name).read_text("utf-8")
        title = next(iter(cards.values()))["name"] if len(cards) == 1 else ""
        page = next(iter(cards.values()))["page"]
        address = page.split("/releases/")[0]
        text = text.replace("{title}", plain(title)).replace("{address}", address)
    before, begin, rest = text.partition(BEGIN)
    _, end, after = rest.partition(END)
    if not begin or not end:
        # Whoever has written a readme without a list wants none.
        return
    rows = [
        row(folder.relative_to(root), card, german) for folder, card in cards.items()
    ]
    head = (
        "| Stimme | Sprache | Hör sie dir an | Ansagen | Wer spricht | Lizenz |"
        if german
        else "| Voice | Language | Listen | Calls | Who speaks | Licence |"
    )
    table = "\n".join([head, "| --- " * 6 + "|", *rows])
    readme.write_text(f"{before}{BEGIN}\n{table}\n{END}{after}", "utf-8", newline="\n")


def row(folder: Path, card: dict[str, Any], german: bool) -> str:
    """One voice in the list."""
    code = card["language"]
    english, deutsch = LANGUAGES.get(code[:2].lower(), (code, code))
    samples = " · ".join(
        f"[{number}]({folder.as_posix()}/{name})"
        for number, name in enumerate(sorted(card.get("samples") or {}), 1)
    )
    engine = card.get("engine")
    if engine is None:
        speaks = f"{plain(card['author'])}, " + ("ein Mensch" if german else "a person")
    else:
        what = f"{ENGINES.get(engine, engine)}, {card.get('voice') or ''}".rstrip(", ")
        speaks = plain(what) + (", eine KI" if german else ", an AI")
    if credit := card.get("credit"):
        speaks += (
            "<br>Die Stimme dahinter: " if german else "<br>The voice behind it: "
        ) + plain(credit)
    calls = card.get("calls") or 0
    if calls:
        megabytes = f"{max(card['size'] / 1e6, 0.1):.1f}"
        megabytes = megabytes.replace(".", ",") if german else megabytes
        amount = f"{calls} ({megabytes} MB)"
    else:
        amount = (
            "Nur das Rezept: Du nimmst sie mit deinem eigenen Konto auf"
            if german
            else "The recipe alone: you record it with an account of your own"
        )
    licence = card["licence"]
    link = LICENCES.get(licence)
    licence = f"[{licence}]({link})" if link else plain(licence)
    cells = (
        f"[{plain(card['name'])}]({card['page']})",
        deutsch if german else english,
        samples or "–",
        amount,
        speaks,
        licence,
    )
    return "| " + " | ".join(cells) + " |"


def main() -> None:
    say = argparse.ArgumentParser(description=__doc__)
    say.add_argument("what", choices=("check", "tell"))
    say.add_argument(
        "voice", type=Path, help="the files of the release, or of the voice"
    )
    say.add_argument(
        "target", type=Path, help="where the voice goes, or this repository"
    )
    say.add_argument(
        "--homedarts", type=Path, help="the folder with the code of HomeDarts"
    )
    say.add_argument("--page", default="", help="the page of the release")
    asked = say.parse_args()
    if asked.what == "tell":
        tell(asked.voice, asked.target, asked.page)
        return
    card = check(asked.voice, asked.target, homedarts(asked.homedarts))
    print(f"{card.name}: {card.calls} calls, everything is all right")


if __name__ == "__main__":
    main()
