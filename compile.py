#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
import json
import argparse
from pathlib import Path
ROOT=Path(__file__).parent
METADATA=ROOT/"book.json"
def read_text(path):
    text=path.read_text(encoding="utf-8").strip()
    return text+"\n" if text else ""
metadata=json.loads(METADATA.read_text(encoding="utf-8"))
parser=argparse.ArgumentParser(description="Compile the manuscript.")
parser.add_argument("--show-lore", action="store_true", help="Append lore.md to the compiled manuscript.")
args=parser.parse_args()
OUTPUT=ROOT/metadata["output_file"]
parts=[f"# {metadata['title']}\n"]
cover_image=metadata.get("cover_image")
if cover_image:
    parts.append(f"\n![{metadata['cover_caption']}]({cover_image})\n")
for book in metadata["books"]:
    parts.append(f"\n## {book['title']}\n")
    for chapter in book["chapters"]:
        chapter_path=ROOT/book["folder"]/chapter["file"]
        if not chapter_path.is_file():
            raise FileNotFoundError(f"Missing chapter file: {chapter_path}")
        parts.append(f"\n### {chapter['title']}\n\n")
        parts.append(read_text(chapter_path))
if args.show_lore:
    lore=metadata["lore"]
    lore_path=ROOT/lore["location"]
    if not lore_path.is_file():
        raise FileNotFoundError(f"Missing lore file: {lore_path}")
    parts.append(f"\n## {lore['title']}\n\n")
    parts.append(read_text(lore_path))
OUTPUT.write_text("".join(parts).rstrip()+"\n",encoding="utf-8")
