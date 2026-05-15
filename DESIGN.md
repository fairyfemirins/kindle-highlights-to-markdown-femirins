# Design Document: Kindle Highlights to Markdown

## Problem
Kindle users lack a simple way to export highlights to structured formats like Markdown. The default "My Clippings.txt" file is poorly structured and difficult to integrate with note-taking systems.

## Solution
A Python CLI tool that:
1. Parses "My Clippings.txt" into a structured dictionary.
2. Generates Markdown with book titles, authors, and highlights.
3. Supports Obsidian-style wikilinks for cross-referencing.

## Architecture
1. **Parser**:
   - Splits entries by Kindle's `==========` separator.
   - Uses regex to extract book title, author, location, and timestamp.
   - Handles edge cases (empty files, malformed entries).

2. **Markdown Generator**:
   - Writes book titles as headers (`# [[Book Title]]`).
   - Formats highlights as blockquotes.
   - Preserves metadata (location, timestamp).

## Edge Cases
- Books without authors (fallback to "Unknown Author").
- Malformed entries (skipped gracefully).
- Unicode characters (handled via `utf-8-sig`).

## Future Extensions
- JSON output for programmatic use.
- Notion API integration.
- Anki deck generation.

## License
MIT