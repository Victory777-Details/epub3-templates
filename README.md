# EPUB 3 templates for authors

Write a book in **Basic**. Open **Expanded** beside it when you want to see how a table, map, note or index works. Both editions have three chapters, editable source files and a ready-to-open EPUB.

**[Download the complete ZIP](https://github.com/Victory777-Details/epub3-templates/releases/latest/download/epub3-templates.zip)** · [Basic EPUB](https://github.com/Victory777-Details/epub3-templates/releases/latest/download/basic.epub) · [Illustrated EPUB](https://github.com/Victory777-Details/epub3-templates/releases/latest/download/expanded.epub)

**Free for commercial use.** You can customize either template, publish books under your own name and sell them. You can also adapt the example story, cover, map and styles. You can keep the proceeds and publish without attribution or a license notice. [Reuse terms](LICENSE)

[Start writing](#your-first-paragraph) · [Add or remove chapters](docs/CHAPTERS.md) · [Browse examples](INDEX.md) · [Change the design](docs/CUSTOMIZE.md) · [Build and test](docs/CHECKS.md)

| | Basic · writing starter | Expanded · The Last Ferry |
| --- | --- | --- |
| Best for | Starting a book today | Learning by following working examples |
| Opening pages | Title, byline, copyright line, contents | Illustrated cover, title, publication details, contents and a short guide |
| Body | Three chapters, each with an editable “Chapter text here.” paragraph | Three chapters of original fiction, a map, two tables, cross-references and notes |
| Closing pages | An empty author page | Notes, glossary, references, linked index, author page and editing guide |
| [Open or download](books/) | [Basic EPUB](books/basic.epub?raw=true) | [Expanded EPUB](books/expanded.epub?raw=true) |
| [Edit the files](templates/) | [Basic source](templates/basic/) | [Expanded source](templates/expanded/) |

Prefer a completely blank book? [Download the original blank edition](https://github.com/Victory777-Details/epub3-templates/releases/download/v1.0.0/basic.epub).

## Your first paragraph

1. Download the project ZIP and extract it in a private folder. Save a separate working copy for each new book.
2. Open `books/basic.epub` in an EPUB editor such as [Sigil](https://sigil-ebook.com/sigil/). Use **Save As** to give your copy a new name. A reading app is useful for checking the result.
3. Find **Chapter One**. Replace **Chapter text here.** with your opening paragraph. If you edit the markup, keep the opening `<p>` and closing `</p>` tags. Start a new pair of tags for each paragraph.
4. Replace the sample title and author in both the title page and book metadata. See [Set up your own edition](docs/CUSTOMIZE.md#make-this-your-book) for the identifier and language.
5. Save, reopen and use the reader’s contents menu to enter the first chapter. Enlarge the text and read the first page.

**Choose one working copy.** An EPUB editor may reorganize filenames when you save. If you edit the EPUB in Sigil, keep that saved copy as your manuscript. If you edit the source folders, rebuild with [book.py](book.py). The builder replaces the corresponding file in `books/`. Save your manuscript elsewhere first.

## Try a round trip

<img align="right" src="templates/expanded/OEBPS/IMAGES/cover.jpg" width="190" alt="The Last Ferry, the fictional example book" />

Open **The Last Ferry** and follow **punched twice** in Chapter One. Chapter Three gives the explanation. Select **two holes in my ticket** to return to the phrase that raised the question. The small raised 1 beside it takes a second route, to a note and back.

Chapter Two puts a map, caption, schedule and fare table into the story. Change the font size to see how a reader handles them. The linked index points to the actual entries in the text, so it works when the page count changes.

The [example index](INDEX.md) identifies the source file for each technique. The [chapter guide](docs/CHAPTERS.md) includes a complete fourth-chapter exercise.

<br clear="right" />

## What you need

For the simplest route, use an EPUB editor and a reading app. Allow about ten minutes to try a first paragraph. Editing the example text requires basic familiarity with paragraph tags. The optional source route uses a plain-text editor and Python 3.9 or newer with its standard library.

## Check your work

Both files passed EPUBCheck and were opened in **Apple Books** and **Thorium Reader** on Mac. The [reader test results](docs/CHECKS.md#reader-tests-on-mac) include the chapter menu, table reflow and round trips between examples and their notes.

Open the new book at a large text size, follow links in both directions and run [EPUBCheck](https://www.w3.org/publishing/epubcheck/). The [test notes](docs/CHECKS.md) describe what has been checked and what you should test on your own device. Both books are reflowable. Your reader controls type size and page breaks.

[Release checklist for maintainers](docs/RELEASE.md)

## Use and share

The [Zero-Clause BSD license](LICENSE) covers the templates, example book and original artwork, guides, stylesheets, and builder. You may copy, change, redistribute and sell these materials. You choose how to license your own manuscript. When you add third-party material, check the terms for that material separately.
