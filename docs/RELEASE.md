# Release notes for maintainers

[Start here](../README.md) · [Example index](../INDEX.md) · [Checks](CHECKS.md)

## Version 1.0.1

**EPUB 3 Templates for Authors · v1.0.1**

Choose **Basic** for a three-chapter manuscript with editable placeholder text. Choose **Expanded** to explore an illustrated story with return links, notes, headings, tables, a glossary and an index. Both editions come with editable source, finished EPUB files and instructions for changing the chapter count.

## Downloads

| Download | Who needs it |
| --- | --- |
| `epub3-templates.zip` | Authors who want the complete project, written guides, cover source and optional packer |
| `basic.epub` | Writers who want to start writing in an editor |
| `expanded.epub` | Readers who want to explore the examples before editing |

Keep the ZIP separate from its contents. Attach all three files to the same GitHub release. Place the two books together in the repository so readers can compare them from the README.

## Release routine

1. Keep a pristine copy of both sources. Write personal manuscripts in a different private folder.
2. Include the [license](../LICENSE) and check the credit lines for any outside material added to the release.
3. Run `python3 book.py all`. Check that both books build and run EPUBCheck on both packaged books.
4. Use the [reader checklist](CHECKS.md#before-release). Check the linked note and its return location, the cover, the two tables, the glossary, the index and the sample paragraphs.
5. Review exactly what will be public. Keep the two books, their two source folders, written guides, original sample artwork, builder and project files. Exclude editor preferences, cache files, research downloads, backups and earlier manuscript history.
6. Extract a copy of the release ZIP into a new folder. Open the README, inspect the sources and build both books again. Move the new builds to a reading app.
7. Publish a tag for the reviewed revision. From a signed-out browser, try the three downloads and compare them with your checked copies.

## Future changes

Keep Basic short enough to begin a new book immediately. A new feature belongs in Expanded when a writer can try it inside the book, locate its source from the file index and remove it cleanly. For each change, update the example, the guide and the validation notes together.
