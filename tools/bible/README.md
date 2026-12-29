# Bible reading module (bible/*.json)
Source: Jostein's documents (PDF) with MSV text in capitals, a Norwegian word-for-word line, a fluent Norwegian line and language notes.
- parse.py reads the PDFs (PyMuPDF) -> verses, words, glosses, notes, headings.
- Capital letters were taken from msv.bible (book PDFs, read in Chrome) as a per-word case code and applied to the text.
- English: fluent line = World English Bible (public domain, github.com/TehShrike/world-english-bible);
  word meanings = en1.txt (the 1,100 most frequent Norwegian glosses, translated one by one) + en2.txt (single words, used to build the rest).
- The fluent NORWEGIAN line in the documents is Bibelselskapet's translation and is NOT used. Field "f" is our own Norwegian translation made directly from the MSV text (tools/bible/no/*.txt, added with addno.py).
- Audio: every verse text is in audio/texts-mn.json (hash of audNorm(text)).
