# Example index

[Start here](README.md) · [Chapter changes](docs/CHAPTERS.md) · [Customization](docs/CUSTOMIZE.md) · [Validation](docs/CHECKS.md)

## The Basic starter

| Start with | Where to edit |
| --- | --- |
| Book title, creator, language, identifier, update time | [Package metadata](templates/basic/OEBPS/CONTENT.OPF) |
| Visible title, byline and copyright | [Title page](templates/basic/OEBPS/EPUB/TITLE.xhtml) |
| Contents | [Navigation](templates/basic/OEBPS/EPUB/NAV.xhtml) |
| Replace “Chapter text here.” in each chapter | [Chapter One](templates/basic/OEBPS/EPUB/CHAP-01.xhtml), [Chapter Two](templates/basic/OEBPS/EPUB/CHAP-02.xhtml), [Chapter Three](templates/basic/OEBPS/EPUB/CHAP-03.xhtml) |
| Short biography | [About the author](templates/basic/OEBPS/EPUB/ABOUT.xhtml) |
| Margins, spacing and first-line indents | [Basic stylesheet](templates/basic/OEBPS/STYLES/book.css) |

## The illustrated book

Follow a row across this table to find the working example. For a link with a destination and return, open both files together.

| Feature | File to open | What to look for |
| --- | --- | --- |
| Cover and thumbnail | [Cover page](templates/expanded/OEBPS/EPUB/COVER.xhtml) and [package](templates/expanded/OEBPS/CONTENT.OPF) | The image path, alternative text and `cover-image` property |
| Replaceable artwork | [Editable jacket](docs/cover-source.svg) and [book cover](templates/expanded/OEBPS/IMAGES/cover.jpg) | Edit the source artwork, then export a fresh JPEG |
| Front matter | [Title](templates/expanded/OEBPS/EPUB/TITLE.xhtml), [publication details](templates/expanded/OEBPS/EPUB/RIGHTS.xhtml), [preface](templates/expanded/OEBPS/EPUB/PREFACE.xhtml) | Byline, publisher, rights and a short reader orientation |
| Navigation | [Contents](templates/expanded/OEBPS/EPUB/NAV.xhtml) | Two nested sections in Chapter Two and reading landmarks |
| Chapter and section headings | [The crossing](templates/expanded/OEBPS/EPUB/CHAP-02.xhtml) | Chapter title, section, subsection, label and opening paragraph |
| Quotations and scene breaks | [The ticket](templates/expanded/OEBPS/EPUB/CHAP-01.xhtml) | `blockquote`, italics, `hr` and a raised note link |
| Jump out and return | [The ticket](templates/expanded/OEBPS/EPUB/CHAP-01.xhtml) and [The return](templates/expanded/OEBPS/EPUB/CHAP-03.xhtml) | `punch` and `answer` take the reader back to the exact sentence |
| Endnotes | [Calls](templates/expanded/OEBPS/EPUB/CHAP-01.xhtml) and [notes](templates/expanded/OEBPS/EPUB/NOTES.xhtml) | `call-1` and `note-1` show both directions |
| Picture and caption | [Map](templates/expanded/OEBPS/IMAGES/route.svg) and [figure](templates/expanded/OEBPS/EPUB/CHAP-02.xhtml) | Alternative text, a visible caption and a linked map note |
| Tables, list and inset | [The crossing](templates/expanded/OEBPS/EPUB/CHAP-02.xhtml) | Two and three columns, headers, captions, fares, ordered observations and a margin note |
| Glossary | [Term in the story](templates/expanded/OEBPS/EPUB/CHAP-03.xhtml) and [definition](templates/expanded/OEBPS/EPUB/GLOSSARY.xhtml) | `term-office` and `office` |
| Sources and backlinks | [References](templates/expanded/OEBPS/EPUB/REFS.xhtml) | A fictional archival entry, links back to two chapters and external tools |
| Subject index | [Index](templates/expanded/OEBPS/EPUB/INDEX.xhtml) | Named links in place of fixed print page numbers |
| Final pages | [Author biography](templates/expanded/OEBPS/EPUB/ABOUT.xhtml) and [editing guide](templates/expanded/OEBPS/EPUB/WORKSHOP.xhtml) | Author copy, notes on the markup and a route back to the contents |
| Typography | [Expanded stylesheet](templates/expanded/OEBPS/STYLES/book.css) | Relative sizes, scene breaks, table headers and small-screen rules |

## How the pieces fit together

The [container](templates/basic/META-INF/container.xml) points to the package. The package manifest lists files by ID. The spine orders the pages by those IDs. The contents document gives readers a menu of links. [book.py](book.py) checks these relationships and packages the files into an EPUB.
