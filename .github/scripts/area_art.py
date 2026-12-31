"""Build a heading at four sizes, once for each language, from local static artwork."""
import json
from functools import cache
from xml.etree import ElementTree

import areas
import plates

@cache
def typebook():
    return json.loads((plates.ROOT / "area-words.json").read_text(encoding="utf-8"))


def bundle(field, key, profile):
    if key not in areas.CUSTOM:
        return plates.render(field, key)[1]
    en, zh, study = areas.CUSTOM[key]
    if study in {"geometry", "puzzles", "light", "orbits"}:
        source = profile / "art" / f"{study}-en.svg"
        if source.is_symlink() or source.parent.is_symlink():
            raise ValueError("Expected regular art")
        text = source.read_text(encoding="utf-8").strip()
        # Keep the approved 300 by 96 drawing apart from the previous heading.
        prefix = '<g transform="translate(535.38 0.50) scale(0.80208)">'
        tail = "</g></g></g></svg>"
        if text.count(prefix) != 1 or not text.endswith(tail):
            raise ValueError("Unexpected artwork layout")
        shape = text.split(prefix)[-1][:-len(tail)]
    else:
        index = plates.preferred(field, study) if study else len(plates.SUBJECTS[field])
        shape = plates.drawing(field, index)
        book = json.loads((plates.ROOT / "edition.json").read_text(encoding="utf-8"))
        if plates.fingerprint(shape) != book[field]["approved"][index]:
            raise ValueError("Unexpected drawing")
    return {f"{key}-{lang}{suffix}.svg":
            plates.compose(field, key, lang, suffix, shape, typebook(), display_title=title)
            for lang, title in (("en", en), ("zh", zh)) for suffix in plates.SIZES}


def directory(profile, field, active):
    assets = {}
    paths = {}
    for key in active:
        if key in areas.FIXED:
            paths[key] = key
            continue
        try:
            files = bundle(field, key, profile)
            expected = {f"{key}-{lang}{suffix}.svg" for lang in ("en", "zh") for suffix in plates.SIZES}
            if set(files) != expected:
                raise ValueError("Incomplete heading set")
            for image in files.values():
                ElementTree.fromstring(image)
        except (ValueError, KeyError, OSError, IndexError, TypeError, ArithmeticError,
                ImportError, ElementTree.ParseError) as exc:
            # A bad optional illustration must never lose an area or its links.
            print(f"Using a text heading for {key} ({type(exc).__name__}).")
            continue
        assets.update(files)
        paths[key] = "auto/" + key
    return paths, assets
