# Kindle Highlights to Markdown

Convert Kindle's "My Clippings.txt" file into structured Markdown for Obsidian, Notion, or any note-taking system.

## Features
- Parses Kindle highlights into clean Markdown.
- Groups highlights by book and author.
- Supports Obsidian-style wikilinks (`[[Book Title]]`).
- Preserves location and timestamp metadata.

## Installation
```bash
pip install --user .
```

## Usage
```bash
python3 kindle_highlights.py /path/to/My\ Clippings.txt output.md
```

## Example Output
```markdown
# [[The Pragmatic Programmer]]
**Author:** Andrew Hunt, David Thomas

> Debugging is twice as hard as writing the code in the first place.

*Location: 123 | Added on: Tuesday, May 14, 2026 12:34:56 PM*
```

## License
MIT