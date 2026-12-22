# A saved Quick redact pattern misses a host name that Tesseract misreads

Part of a page with made-up text after Quick redact with Tesseract and Save a copy, put.gd 26.1222.9658 on Kubuntu,
2026-12-22, enlarged two times. The saved pattern `\bnode[0-9]+\.corp\.invalid\b` covers node17.corp.invalid when the
name is read right. Tesseract read it as nodel17.corp.invalid. The ticket number above it was covered by another
saved pattern. The red outline was added.
