#!/usr/bin/env python3
"""Check local book links and create an EPUB. Requires Python 3.9+ only."""
import argparse
import datetime
import os
from pathlib import Path
import posixpath
import re
import tempfile
from urllib.parse import unquote, urlsplit
import uuid
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
OPF = "OEBPS/CONTENT.OPF"
MIME = b"application/epub+zip"
NS = {"p": "http://www.idpf.org/2007/opf", "h": "http://www.w3.org/1999/xhtml",
      "e": "http://www.idpf.org/2007/ops", "dc": "http://purl.org/dc/elements/1.1/"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def target(source, link):
    parts = urlsplit(link)
    require(not parts.scheme and not parts.netloc and not parts.path.startswith("/"),
            f"{source} needs a local file for {link}")
    name = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(parts.path))) if parts.path else source
    require(not name.startswith("../") and "\\" not in name, f"Invalid path {name}")
    return name, unquote(parts.fragment)


def review(source):
    """Only include declared files from the author's source tree."""
    entries = {}
    for path in source.rglob("*"):
        name = path.relative_to(source).as_posix()
        require(not path.is_symlink(), f"Remove symbolic link {name}")
        if path.is_file() and not any(s.startswith(".") for s in Path(name).parts):
            entries[name] = path
    require(entries["mimetype"].read_bytes() == MIME, "Unexpected mimetype bytes")
    container = ET.parse(entries["META-INF/container.xml"])
    require(container.find(".//{*}rootfile").get("full-path") == OPF, "Check the OPF path")
    package = ET.parse(entries[OPF])
    items = {}
    nav = []
    for item in package.findall("p:manifest/p:item", NS):
        key = item.attrib["id"]
        name, frag = target(OPF, item.attrib["href"])
        require(name in entries and not frag, f"Manifest cannot find {name}")
        require(key not in items and name not in items.values(), f"Duplicate manifest entry {key}")
        items[key] = name
        if "nav" in item.get("properties", "").split():
            nav.append(name)
    require(len(nav) == 1, "Expected one navigation document")
    allowed = set(items.values()) | {"mimetype", "META-INF/container.xml", OPF}
    require(not (entries.keys() - allowed), f"Unlisted files: {sorted(entries.keys() - allowed)}")
    spine = [items[node.attrib["idref"]] for node in package.findall("p:spine/p:itemref", NS)]
    require(len(spine) == len(set(spine)), "A file appears twice in the spine")
    documents = {n: ET.parse(entries[n]) for n in items.values() if n.endswith((".xhtml", ".svg"))}
    ids = {}
    for name, doc in documents.items():
        found = [n.get("id") for n in doc.iter() if "id" in n.attrib]
        require(len(found) == len(set(found)), f"Duplicate anchor in {name}")
        ids[name] = set(found)
        if name.endswith(".xhtml"):
            require(name in spine, f"Missing spine entry for {name}")
    anchors = 0
    for name, doc in documents.items():
        for node in doc.iter():
            for field in ("href", "src"):
                link = node.get(field)
                if link is None or link.startswith(("https://", "http://", "mailto:", "tel:")):
                    continue
                filename, fragment = target(name, link)
                require(filename in entries, f"{name} cannot find {link}")
                require(not fragment or fragment in ids.get(filename, set()), f"{name} has a broken link to {link}")
                anchors += int(field == "href" and node.tag == "{" + NS["h"] + "}a")
    toc = documents[nav[0]].find(".//h:nav[@e:type='toc']", NS)
    require(toc is not None, "No table of contents")
    toc_files = [target(nav[0], a.attrib["href"])[0] for a in toc.findall(".//h:a", NS)]
    reading = list(dict.fromkeys(toc_files))
    require(reading == [n for n in spine if n in reading], "Contents and spine have different orders")
    for name, doc in documents.items():
        if doc.find(".//h:section[@e:type='chapter']", NS) is not None:
            require(name in reading, f"Chapter absent from contents: {name}")
    print(f"{source.name}: {len(spine)} reading pages, {anchors} internal links checked")
    return entries


def build(name):
    source = ROOT / "templates" / name
    files = review(source)
    dest = ROOT / "books" / f"{name}.epub"
    dest.parent.mkdir(exist_ok=True)
    # Use a temporary file so a failed build preserves the last good copy.
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
        draft = Path(tmp.name)
    try:
        with ZipFile(draft, "w") as out:
            out.writestr("mimetype", MIME, compress_type=ZIP_STORED)
            for path in sorted(files.keys() - {"mimetype"}):
                out.write(files[path], path, compress_type=ZIP_DEFLATED)
        with ZipFile(draft) as check:
            require(check.testzip() is None, "Could not read the new EPUB")
        os.replace(draft, dest)
    finally:
        draft.unlink(missing_ok=True)
    print(f"Saved books/{name}.epub")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", choices=["basic", "expanded", "all", "metadata"])
    arg = parser.parse_args().edition
    if arg == "metadata":
        print("New book identifier:", uuid.uuid4().urn)
        print("Modified time:", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        return
    for edition in (["basic", "expanded"] if arg == "all" else [arg]):
        build(edition)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ET.ParseError, KeyError, AttributeError, ValueError) as exc:
        raise SystemExit(f"Stopped. Check your source files. {exc}") from None
