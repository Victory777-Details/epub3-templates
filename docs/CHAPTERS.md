# Add, remove or rearrange chapters

[Start here](../README.md) · [Examples](../INDEX.md) · [Check the result](CHECKS.md)

Try this on **a copy of Basic** first. The filenames below describe the supplied source folders. If your EPUB editor renamed them, match the filenames and paths in the editor. Keep a backup outside the template.

A chapter has **four places to check**. The file holds your words. The manifest tells the reader where to find them. The spine puts them in reading order. The navigation document supplies the contents menu.

| Part | Location in Basic | What readers see |
| --- | --- | --- |
| Chapter | [CHAP-03.xhtml](../templates/basic/OEBPS/EPUB/CHAP-03.xhtml) | Heading and prose |
| Manifest | [CONTENT.OPF](../templates/basic/OEBPS/CONTENT.OPF) under `manifest` | A file the reading app can locate |
| Spine | The same package under `spine` | The next chapter when swiping forwards |
| Contents | [NAV.xhtml](../templates/basic/OEBPS/EPUB/NAV.xhtml) inside the numbered list | A link in the menu |

## Add Chapter Four

**1. Make a new file.** Inside `OEBPS/EPUB`, duplicate `CHAP-03.xhtml`. Name the copy `CHAP-04.xhtml`. Change the text between the `title` tags to **The letter**. Replace the section in the body with this one. Keep the surrounding HTML, head and body tags.

```xml
<section epub:type="chapter">
  <h1>The letter</h1>
  <p>At last the letter arrived.</p>
</section>
```

**2. Register the new file.** Open `OEBPS/CONTENT.OPF`. In the manifest, keep the Chapter Three entry and add this line after it. Its ID must be unique. The path starts from the folder containing the package file.

```xml
<item id="chap04" href="EPUB/CHAP-04.xhtml" media-type="application/xhtml+xml" />
```

**3. Set its position.** In the spine of the same file, insert this immediately after Chapter Three and before the author page. The `idref` matches the ID from step 2 exactly.

```xml
<itemref idref="chap04" />
```

**4. Let readers find it.** In `OEBPS/EPUB/NAV.xhtml` add this line after the closing `</li>` for Chapter Three. Here the file lives beside the contents, so the link is shorter.

```xml
<li><a href="CHAP-04.xhtml">The letter</a></li>
```

**5. Prove both routes.** Save the book. From the contents choose **The letter**. You should see the new paragraph. Go back to Chapter Three and swipe forwards. You should reach the same paragraph, followed by About the author. If editing source folders, run `python3 book.py basic` from the project folder and open the resulting EPUB. [Testing instructions](CHECKS.md)

Some EPUB editors register a new file and add it to the spine automatically. Look for those entries before typing them a second time. Keep the file names and capital letters consistent.

## Remove Chapter Four

1. Save the chapter outside the book as a backup. Search the whole project for `CHAP-04.xhtml` and `chap04`. Remove or redirect incoming links, including notes, references, captions, glossary, index and preface links.
2. Remove its list item from `NAV.xhtml`. Include any nested list owned by that item.
3. Remove `<itemref idref="chap04" />` from the spine and the entire `<item id="chap04" … />` entry from the manifest.
4. Remove `CHAP-04.xhtml` from the source folder. Remove images and their manifest entries only after checking whether another chapter uses them.
5. Build again. The contents should show three chapters. Swipe from Chapter Three to About the author. Validate the EPUB and reopen it in a reader.

When removing the first chapter in Expanded, change the `bodymatter` landmark in `NAV.xhtml` to point to the new opening chapter. Keep at least one chapter and a valid table of contents.

## Reorder chapters or rename a heading

To move Chapter Three ahead of Chapter Two, move its spine entry and its contents list item. Move the nested list with the chapter. Keep the manifest ID and filename. Update any chapter numbers visible to the reader and any links whose wording describes the old order.

To give a chapter a new title, edit `title` and `h1` inside the file and update the visible text of its link in the contents. To link to a particular section give the heading an ID such as `id="harbour"` and link to `CHAP-02.xhtml#harbour`.

## Where to look when something goes wrong

| Symptom | Check first |
| --- | --- |
| Swiping works but the menu skips a chapter | The link in `NAV.xhtml` |
| The menu works but swiping skips the chapter | The spine entry and its matching manifest ID |
| A note opens at the top of the chapter | The characters after `#` and the target’s `id` |
| The builder finds an unlisted file | Move your backup outside the book or register the intended file |
| An ampersand breaks a title | Write `Maps &amp; Letters` in XHTML and OPF to display “Maps & Letters” |
