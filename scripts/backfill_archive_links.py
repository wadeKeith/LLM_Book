#!/usr/bin/env python3
"""Add the verified version DOI after Zenodo archives the release tag."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from publish_release_after_zenodo import REPO, TAG

ROOT = Path(__file__).resolve().parents[1]
RELEASE = f"https://github.com/{REPO}/releases/tag/{TAG}"
SERIES = "https://doi.org/10.5281/zenodo.20691215"
FILES = ("CITATION.cff", "README.md", "index.html", "notes/release_notes.md", "notes/publication_handoff.md")


def add_doi(path: str, text: str, doi: str) -> str:
    """Leave older editions and the DOI for the whole series intact."""
    if RELEASE not in text:
        raise ValueError(f"{path} does not identify {TAG}")
    if path == "CITATION.cff":
        existing = re.findall(r'(?m)^ *doi: "([^"]+)"$', text)
        if existing and existing != [doi, doi]:
            raise ValueError("Resolve conflicting or incomplete CFF identifiers before backfilling")
        if not existing:
            text = re.sub(r"(?m)^( *)url: ", rf'\g<1>doi: "{doi}"\n\g<1>url: ', text)
        if text.count(f'doi: "{doi}"') != 2:
            raise ValueError("Expected a top-level DOI and a preferred book citation DOI")
        return text

    link = f"https://doi.org/{doi}"
    if path == "index.html":
        if 'name="citation_doi"' not in text:
            text = text.replace('    <meta name="citation_pdf_url"', f'    <meta name="citation_doi" content="{doi}">\n    <meta name="citation_pdf_url"')
        text = text.replace(f'<meta name="DC.identifier" content="{RELEASE}">', f'<meta name="DC.identifier" content="{link}">')
        text = text.replace(f'<a href="{SERIES}">Zenodo · All versions</a>', f'<a href="{link}">DOI · {doi}</a>')
        if f'name="citation_doi" content="{doi}"' not in text or f'href="{link}"' not in text:
            raise ValueError("Check the version DOI and its visible link on the project page")
    elif link not in text:
        prefix = "[Zenodo · All versions]"
        text = text.replace(prefix, f"[DOI {doi}]({link}) · {prefix}")
        if link not in text:
            raise ValueError(f"Missing archive link position in {path}")

    if path in ("index.html", "README.md"):
        entry = f"  doi       = {{{doi}}},"
        if entry not in text:
            text = text.replace(f"  url       = {{{RELEASE}}}", f"{entry}\n  url       = {{{RELEASE}}}")
        if text.count(entry) != 1:
            raise ValueError(f"Missing BibTeX version DOI in {path}")
    return text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--doi", required=True)
    parser.add_argument("--osf-url")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"10\.5281/zenodo\.\d+", args.doi) or args.doi in {
        SERIES.removeprefix("https://doi.org/"), "10.5281/zenodo.20691216"
    }:
        parser.error("Supply the new Zenodo version DOI, not the series or June identifier")
    if args.osf_url and not re.fullmatch(r"https://osf\.io/[a-z0-9]+/?", args.osf_url):
        parser.error("Expected an OSF project URL")

    changes = {}
    for path in FILES:
        source = ROOT / path
        old = source.read_text(encoding="utf-8")
        new = add_doi(path, old, args.doi)
        if args.osf_url:
            new = new.replace("https://osf.io/m85qj/", args.osf_url.rstrip("/") + "/")
        if old != new:
            changes[source] = new
    for source, new in changes.items():
        print(source.relative_to(ROOT))
        if args.write:
            source.write_text(new, encoding="utf-8")
    if not changes:
        print("Archive links are up to date")


if __name__ == "__main__":
    main()
