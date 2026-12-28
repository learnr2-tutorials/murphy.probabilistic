#!/usr/bin/env python3
"""Check a tutorial .qmd against its chapter's text under CC BY-NC-ND.

The book has no public source files, only a PDF, so the chapter text comes
from the PDF. Make it once per chapter, outside the package:

  pdftotext book1.pdf book1.txt
  (then cut out the chapter's lines, from its "N Title" heading to the next
  chapter's, as chNN.txt)

Lists each prose sentence in the tutorial as:
- BOOK: an exact run of the chapter's text (whitespace aside)
- NEAR: not exact, but shares an 8+ word run with the chapter. This is
  almost always an accidental adaptation, which the license forbids: copy the
  sentence exactly or rewrite it wholly in our own words.
- OURS: our own prose

PDF extraction breaks lines, drops hyphens at line ends, interleaves page
headers and footers with the text, and mangles math. So copy only sentences
without math that sit on one page, and confirm each one comes back BOOK.

Usage: python3 tools/verbatim.py <tutorial.qmd> <chapter.txt>
Exits non-zero if any sentence is NEAR.
"""
import re
import sys

qmd_path, txt_path = sys.argv[1], sys.argv[2]
qmd = open(qmd_path, encoding="utf-8").read()
norm = lambda s: re.sub(r"\s+", " ", s).strip()
book = norm(open(txt_path, encoding="utf-8").read())

words_of = lambda s: re.findall(r"[a-z0-9]+", s.lower())
book_words = words_of(book)
book_ngrams = {
    tuple(book_words[i : i + 8]) for i in range(max(0, len(book_words) - 7))
}

# Strip the YAML header and fenced blocks (chunks, outputs) from the tutorial.
body = re.sub(r"^---.*?^---", "", qmd, count=1, flags=re.S | re.M)
body = re.sub(r"^(`{3,}).*?^\1\s*$", "", body, flags=re.S | re.M)

n_book = 0
n_near = 0
for para in re.split(r"\n\s*\n", body):
    para = norm(para)
    if not para or para.startswith("#") or para.startswith("{{"):
        continue
    for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z`*\[])", para):
        if sent in book:
            n_book += 1
            print("BOOK  " + sent[:140])
            continue
        # The standard Introduction/Summary link and license sentences.
        if "probml.github.io/pml-book" in sent or "CC BY-NC-ND license" in sent:
            print("OURS  " + sent[:140])
            continue
        sw = words_of(sent)
        near = any(
            tuple(sw[i : i + 8]) in book_ngrams for i in range(max(0, len(sw) - 7))
        )
        if near:
            n_near += 1
            print("NEAR! " + sent[:140])
        else:
            print("OURS  " + sent[:140])

print(f"\n{n_book} verbatim BOOK sentence(s); {n_near} NEAR-MISS adapted sentence(s)")
if n_near > 0:
    sys.exit(1)
