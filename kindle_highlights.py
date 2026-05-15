#!/usr/bin/env python3
"""
Kindle Highlights to Markdown

Parses Kindle's "My Clippings.txt" file and converts highlights to structured Markdown.
Usage:
    python3 kindle_highlights.py /path/to/My Clippings.txt output.md
"""

import re
import sys
from collections import defaultdict
from datetime import datetime


def parse_clippings(file_path):
    """Parse Kindle's "My Clippings.txt" file into a structured dictionary."""
    with open(file_path, 'r', encoding='utf-8-sig') as file:
        content = file.read()

    # Split entries by the separator Kindle uses
    entries = content.split('==========')
    books = defaultdict(list)

    for entry in entries:
        entry = entry.strip()
        if not entry:
            continue

        # Extract book title, author, and highlight
        lines = entry.split('\n')
        if len(lines) < 4:
            continue

        # Book title and author (first line)
        title_author = lines[0].strip()
        match = re.match(r'^(.*?)(?: \((.*?)\))?$', title_author)
        if not match:
            continue
        title, author = match.groups()
        author = author if author else "Unknown Author"

        # Metadata (location, timestamp)
        metadata = lines[1].strip()
        location_match = re.search(r'Location (\d+)-?(\d+)?', metadata)
        location = location_match.group(1) if location_match else "Unknown Location"
        timestamp = re.search(r'Added on (.+)', metadata)
        timestamp = timestamp.group(1) if timestamp else "Unknown Date"

        # Highlight text (skip first two lines)
        highlight = '\n'.join(lines[3:]).strip()

        books[(title, author)].append({
            'highlight': highlight,
            'location': location,
            'timestamp': timestamp
        })

    return books


def generate_markdown(books, output_path):
    """Generate Markdown from parsed highlights."""
    with open(output_path, 'w', encoding='utf-8') as file:
        for (title, author), highlights in books.items():
            # Write book header
            file.write(f"# [[{title}]]\n")
            file.write(f"**Author:** {author}\n\n")

            # Write highlights
            for highlight in highlights:
                file.write(f"> {highlight['highlight']}\n")
                file.write(f"\n*Location: {highlight['location']} | Added on: {highlight['timestamp']}*\n\n")


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 kindle_highlights.py /path/to/My Clippings.txt output.md")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    books = parse_clippings(input_path)
    generate_markdown(books, output_path)
    print(f"Successfully converted highlights to {output_path}")


if __name__ == "__main__":
    main()