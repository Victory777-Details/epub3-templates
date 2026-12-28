# Customize the templates

[Start here](../README.md) · [File index](../INDEX.md) · [Chapter guide](CHAPTERS.md)

## Make this your book

The title, creator and other fields in `OEBPS/CONTENT.OPF` can appear on a reader’s library shelf. The title page is what readers see inside. Edit both in your working copy.

| Field | What to do |
| --- | --- |
| `dc:title` and `dc:creator` | Replace the title and author’s public name. Match the title page, credits, byline and cover lettering. |
| `dc:identifier` | Give each new book a unique, stable identifier. Keep the identifier’s `id` matched to `unique-identifier` on the package. Replace the element’s text with your own complete URN. |
| `dc:language` | Set the language, for instance `en-CA` or `fr-CA`. Match `lang` and `xml:lang` on XHTML pages and `xml:lang` on the package. |
| `dcterms:modified` | Enter the latest revision time in UTC, for instance `2026-02-20T16:30:00Z`. Update this when saving your release. |
| Publisher, date, subject and description | Optional examples in Expanded. Replace them or remove them. The publication date differs from the revision time. |
| Accessibility details | Check each statement against your own text and art. Rewrite the summary when you change features. |
| Title and closing pages | Update your copyright year, biography and acknowledgments. Remove unused sections and editing notes. |

For a fresh identifier and current time, run the optional command below in the project folder. It prints values for you to copy. Generate the identifier once for your book. On later edits, reuse it and copy only the new time.

```sh
python3 book.py metadata
```

## Borrow one feature at a time

Keep Basic for writing. Open the [example index](../INDEX.md) to locate what you want in Expanded. Copy a complete element and its styles into your book. Links and pictures need destinations. Check each item before adding the next.

### A note and a way back

This example adds a third note to Expanded. Add the note call at the end of a sentence in Chapter Two.

```xml
<a id="call-3" href="NOTES.xhtml#note-3" epub:type="noteref"
   role="doc-noteref" aria-label="Note 3"><sup>3</sup></a>
```

Add this list item inside the ordered list in `NOTES.xhtml`. Its return address takes the reader back to the original sentence.

```xml
<li id="note-3">
  <p>The timetable changes in winter.
    <a href="CHAP-02.xhtml#call-3" role="doc-backlink">Return to the sentence</a>.
  </p>
</li>
```

For the next pair use `call-4` and `note-4` in all four places. When moving a call to another chapter, update the backlink’s filename. Test both directions without using the reader’s Back button.

### Tables for small screens

Start with [the two tables in Chapter Two](../templates/expanded/OEBPS/EPUB/CHAP-02.xhtml). Give each table a short caption. Keep `scope="col"` on the header of each column and `scope="row"` on each row label. Add one `tr` per row. A third header cell needs a third cell in every row.

For a wide table, try two tables with a common row heading. Test long words and amounts at a larger font size. Keep the values as selectable text.

### Cover and illustrations

* **Cover.** Edit [the SVG design](cover-source.svg) in a vector editor. Replace the title and author, then export a portrait JPEG over `OEBPS/IMAGES/cover.jpg`. The sample uses a 2:3 ratio. Check the alternative text in `COVER.xhtml`. The source SVG sits outside the EPUB.
* **Map.** Edit `IMAGES/route.svg` or replace it. Explain the route in `alt`, then use the caption for extra context. Use `alt=""` for a purely decorative image.
* **New photo.** Place `pier.jpg` in the expanded book’s `OEBPS/IMAGES` folder. Put the first line below in the package manifest. Put the figure in the chapter where the picture should appear.

```xml
<item id="pier" href="IMAGES/pier.jpg" media-type="image/jpeg" />
```

```xml
<figure id="landing">
  <img src="../IMAGES/pier.jpg" alt="A ramp joins the pier to a floating dock." />
  <figcaption>Figure 2. The landing at low tide.</figcaption>
</figure>
```

For a cover in Basic, create `OEBPS/IMAGES`. Copy the cover XHTML and JPEG from Expanded, change the visible text and description, and copy both manifest entries. Retain `properties="cover-image"` on the JPEG. Put the cover XHTML itemref first in the spine. Copy the cover styling from the expanded stylesheet.

### Type and spacing

| Change | Edit in `OEBPS/STYLES/book.css` | What to try |
| --- | --- | --- |
| Chapter heading size | `h1` | A value like `1.75em` scales with the reader’s settings. |
| First-line indents | `p + p` in Basic | Indent consecutive paragraphs while keeping the opening paragraph flush. |
| Space between paragraphs | `p` | Try `margin: 0.6em 0` and change the indent to zero. |
| Chapter label | `.label` in Expanded | Change letter spacing or remove the uppercase treatment. |
| Tables | `caption`, `th` and `td` | Check the small-screen rules at the end, too. |
| Quotations and inset text | `blockquote` and `.inset` | Change the border or padding and compare Chapters One and Two. |

Try a dark background and a larger font in your reader. Relative sizes, inherited colours and underlined links help readers use their own settings.

## Finish the sample edition

Search the whole project for the story title, sample names, map, fictional references and author instructions. Remove the preface and editing guide using the [same steps as a chapter](CHAPTERS.md). Review the contents, headings and metadata together. Keep the manuscript in its own private folder and [test your edition](CHECKS.md).
