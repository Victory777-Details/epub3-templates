# Build and check a book

[Start here](../README.md) · [Chapter changes](CHAPTERS.md) · [Customization](CUSTOMIZE.md)

## If you work in an EPUB editor

Open one file in `books` and immediately save a copy under a new name in your writing folder. Edit the copy in [Sigil](https://sigil-ebook.com/sigil/) or another EPUB editor. Save it directly as an EPUB. You can skip the Python steps. Always validate the file you actually plan to distribute.

## If you work in the source folders

Use a private working copy of the **whole project**. Open Terminal, type `cd ` followed by a space, drag the extracted project folder into the window and press Return. Run the first line. If you see Python 3.9 or a later version, choose the command for your edition.

```sh
python3 --version
python3 book.py basic
python3 book.py expanded
```

Use `python3 book.py all` to rebuild both. On Windows try `py -3 book.py basic`. The builder has no package dependencies. It reads `templates/basic` or `templates/expanded` and writes to `books/basic.epub` or `books/expanded.epub`, replacing a previous build. Keep separate backups of EPUBs you edited directly.

The check reads XML, checks file names, anchors, local links, manifest entries, spine order and chapter coverage in the contents. External websites are skipped. The packer puts the exact `mimetype` entry first, without compression, then includes the container, package and registered files. Ordinary folder compression can put an extra directory at the top or compress that first entry.

If you see “Manifest cannot find”, check the registration against the file and capitalization. A broken link means a filename or an ID after `#` is missing. Keep drafts and spare copies outside the template folder. If the build stops, your previous output can still be on disk. Verify the success message before opening the book.

## Formal validation

Use the [W3C EPUBCheck distribution](https://www.w3.org/publishing/epubcheck/). If your editor supplies EPUBCheck, run it on your saved copy. For the command line, follow the [installation instructions](https://www.w3.org/publishing/epubcheck/docs/installation/) for Java and the validator. Replace the quoted path below with your local path.

```sh
java -jar "/path/to/epubcheck.jar" --failonwarnings books/basic.epub
java -jar "/path/to/epubcheck.jar" --failonwarnings books/expanded.epub
```

EPUB uses `version="3.0"` in the package for EPUB 3 books. Use the supplied value. [W3C EPUB specification](https://www.w3.org/TR/epub-33/)

## Before release

| Test | What a reader should experience |
| --- | --- |
| Library view | Correct title and author. Expanded also has its own cover thumbnail. Give each new manuscript its own identifier. |
| Navigation | Every chapter opens from the contents. Swiping forwards follows the intended order. Nested entries lead to the right headings. |
| Two-way links | Try each note, glossary entry and cross-reference. Tap the return link and check that you land on the original phrase. A reader may open a note in a pop-up. |
| Small display | On a phone, make the type much larger. The route labels and table columns should remain readable without horizontal scrolling. |
| Appearance | Change the reading theme and font. Check captions, headings, quotations, links and the cover. |
| Nonvisual reading | Use a screen reader to check document titles, heading levels, note labels, table headers, descriptions and reading order. |
| Published files | Compare each OPF with its visible title page. Remove sample credits, leftover instructions and private files. |
| Final copy | Try the saved EPUB in at least two readers, such as Apple Books and Thorium, and recheck it after conversion for a store. |

## Checks on the supplied copies

Both EPUBs passed EPUBCheck 5.4.0 with zero errors and warnings. A separate link check covered the manifest, spine, local destinations and anchors. Sixty offline browser layouts covered 20 XHTML documents at widths of 320 and 768 pixels, including a 150% text check at 320 pixels. A trial chapter was added to a spare Basic copy, saved and removed again. Both trial books passed validation. A deliberately missing chapter stopped the build before it replaced the previous EPUB.

### Reader tests on Mac

The reader tests below used version 1.0.0. Version 1.0.1 adds the visible sentence “Chapter text here.” under all three Basic headings and gives that starter its own identifier. The illustrated book is unchanged. The revised Basic file passed EPUBCheck, a contents and reading order check, and a text check on the packaged chapters.

For version 1.0.0 we imported both EPUBs into Apple Books and Thorium Reader 3.5.1 on macOS. You can repeat these checks without editing the files.

| Reader | Basic | Expanded · The Last Ferry |
| --- | --- | --- |
| Apple Books | Opened the title page, checked the three contents entries, selected Chapter Three and turned to the author page. | Checked the illustrated cover, nested contents, map and caption. Enlarged the type and checked the timetable and fare data, then restored the size. Followed the link from the references back to Chapter Three. |
| Thorium Reader | Opened the title page, selected Chapter Two in the contents and advanced through Chapter Three to the author page. | Followed both notes and their returns, the Chapter One and Three cross-references, glossary and source backlinks, and the index link to the map. Checked the route description, table row and column headings and fare values. |

The screen-reader checklist above still needs an independent pass. Recheck the files after adding your own material, especially when replacing an image, changing table widths or editing the wording of a link.

[EPUB accessibility guidance](https://www.w3.org/TR/epub-a11y-11/) · [Return to the file index](../INDEX.md)
