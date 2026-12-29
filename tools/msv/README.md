# Fetching MSV (Стандарт монгол орчуулга) text
Source: https://msv.bible – each book is a PDF: /wp-content/uploads/2026/06/MSV_Hyanalt2024_[BOOK]_ptxp.pdf
(BOOK = GEN, PSA, PRO, ISA, 1SA, JON, MAT, MRK, LUK, JHN, ACT, ROM, 1CO, GAL, EPH, PHP, 1TH, HEB, 1PE, 1JN ...; list via /wp-json/wp/v2/media?search=MSV_Hyanalt)
Fetched through Chrome (page msv.bible/books/) with pdf.js 4.0.379 from cdnjs:
- body text: height 14.8, main font = most used font; verse numbers: height 11.1 digits (letters = footnote callers);
  chapter numbers: height >= 40; footnotes 11.9; section headings: non-main font alone on a line and not at x 31/46/60/75/90.
- strip " * " glossary marks, the page header line (top y), "(נ - …)" acrostic labels in Ps 119, and the trailing
  "Mongolian Union Bible Society Mongolian Standard Version" on the last verse of a book.
NLM has a cooperation agreement with MUBS (confirmed by Jostein 2026-12-29). NT books are drafts on the site.
Done: all six verse modules (ch-v-*), MSV wording added to ch-prayer. To do: Bible-language modules (ch-biblegram, ch-bg-*), 20 Bible stories (bs01-bs20), devotions quoting verses.
