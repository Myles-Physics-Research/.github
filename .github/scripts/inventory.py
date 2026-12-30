"""Periodically compare the published directory with the public repository list."""

from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from xml.etree import ElementTree

import projects


REPORT = Path(".github/project-inventory.json")
PERIOD = timedelta(days=28)


def due(report, org, today):
    if report.is_symlink():
        raise ValueError("Refusing to replace a linked inventory")
    try:
        record = json.loads(report.read_text(encoding="utf8"))
        last = date.fromisoformat(record["checked_on"])
        return (record["owner"] != org or record["version"] != 1 or
                last > today or today >= last + PERIOD)
    except (FileNotFoundError, ValueError, KeyError, TypeError):
        return True


def artwork(org, text, folder):
    prefix = f"https://raw.githubusercontent.com/{org}/.github/main/profile/"
    found, errors = set(), set()
    for url in re.findall(r'\b(?:srcset|src)="([^"]+)"', text):
        if not url.startswith(prefix):
            continue
        name, _, fragment = url[len(prefix):].partition("#")
        if not re.fullmatch(r'(?:header|art/(?:auto/)?[a-zA-Z0-9_-]+)\.svg', name):
            errors.add("unexpected image path")
            continue
        found.add(name)
        path = folder / name
        if (not path.resolve().is_relative_to(folder.resolve()) or
                path.is_symlink() or not path.is_file()):
            errors.add(name)
            continue
        try:
            svg = ElementTree.parse(path).getroot()
            if (svg.tag != "{http://www.w3.org/2000/svg}svg" or
                    fragment and not any(e.get("id") == fragment for e in svg.iter())):
                errors.add(name)
        except (ElementTree.ParseError, OSError):
            errors.add(name)
    if "header.svg" not in found:
        errors.add("missing banner reference")
    return found, errors


def review(org, folder, rows, today):
    eligible = {r["name"].lower(): r["name"] for r in rows}
    pages, indexed, images, invalid = {}, {}, set(), set()
    for filename, lang in projects.PROFILES.items():
        data = (folder / filename).read_bytes()
        text = data.decode("utf8")
        curated = projects.parse(text, org).covered
        names = set()
        for url in projects.links(text):
            match = re.match(rf"https://github\.com/{re.escape(org)}/([\w.-]+)(?:[/#?]|$)", url, re.I)
            if match and match[1].lower() != ".github":
                names.add(match[1].lower().removesuffix(".git"))
        indexed[lang] = names
        refs, errors = artwork(org, text, folder)
        images.update(refs)
        invalid.update(errors)
        pages[lang] = {
            "sha256": sha256(data).hexdigest(),
            "listed_projects": len(names),
            "automatically_listed": len(names - curated),
            "missing_public_projects": sorted(eligible[n] for n in eligible.keys() - names),
            "links_outside_current_listing": len(names - eligible.keys()),
            "referenced_svg_files": len(refs),
        }
    mismatches = len(indexed["en"] ^ indexed["zh"])
    ok = not invalid and all(names == eligible.keys() for names in indexed.values())
    return {
        "version": 1,
        "owner": org,
        "checked_on": today.isoformat(),
        "next_review_from": (today + PERIOD).isoformat(),
        "status": "ok" if ok else "review",
        "eligible_public_projects": len(eligible),
        "language_mismatches": mismatches,
        "profiles": pages,
        "distinct_svg_files": len(images),
        "invalid_or_missing_images": sorted(invalid),
    }


def refresh(org, folder, report, today, get=projects.get_json):
    if not due(report, org, today):
        return False
    rows = projects.public_projects(org, set(), get)
    result = review(org, folder, rows, today)
    encoded = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    report.write_bytes(encoded.encode("utf8"))
    if result["status"] != "ok":
        print("::warning::See the directory inventory for coverage or artwork differences.")
    print("Directory checked:", len(rows), "public projects,", result["distinct_svg_files"],
          "referenced images,", result["status"])
    return True


if __name__ == "__main__":
    owner, _, repository = os.environ["GITHUB_REPOSITORY"].partition("/")
    if owner not in projects.OWNERS or repository != ".github" or os.environ["GITHUB_REF"] != "refs/heads/main":
        raise SystemExit("Run only in a supported organization profile on main")
    refresh(owner, projects.PROFILE, REPORT, datetime.now(timezone.utc).date())
