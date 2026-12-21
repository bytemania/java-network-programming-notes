# CLAUDE.md

LaTeX study notes: **Java Network Protocols**, volume 2 of the series. Volume 1 is `../java_security` (Java Security: cryptography with the JCA, JCE and Bouncy Castle). This volume is about the protocols that use those building blocks. It is currently a **prototype**: the full structure and one example chapter.

## Commands

- `./build.sh` builds `main.pdf`; `./build.sh --clean` rebuilds from scratch.
- `./clean.sh` removes generated files; `./clean.sh --all` also removes the PDF.
- `.latexmkrc` runs `makeglossaries` for the acronym list.

## Layout

- `main.tex`: entry point. Chapters are switched on and off with `\import` lines. The DRAFT watermark (`preamble/draft.tex`) and the DRAFT tag on the front cover are **on** while the book is a draft. To remove them, comment out the `draft.tex` line in `main.tex` and the DRAFT node in `sections/front/cover.tex`.
- `preamble/`: packages, styles, title and watermark. `covers.tex` holds what the two covers share (colours, Fira fonts, background, lattice, padlock). Copied from volume 1: keep the two in step when one changes.
- `sections/front/`: cover, introduction, acronyms, table of contents and the lists of figures, tables and listings (in that order).
- `sections/main/`: chapters. Written: `network.tex` (Network Foundations in Java, `sec:ch1-net`).
- `sections/back/`: appendices (`installation.tex`, a placeholder that points to volume 1).
- `sections/end/`: `conclusion.tex` and `backcover.tex`.
- `examples/`: files printed in the notes.

## Planned chapters (proposal, to be confirmed by the user)

1. Network foundations in Java (written).
2. CMS, S/MIME and the Time-Stamp Protocol. A finished draft, with programs and outputs, is in `../book2_protocols_drafts/cms/` (see its integration patches).
3. OpenPGP, with post-quantum keys.
4. TLS and DTLS with JSSE and the Bouncy Castle provider, including hybrid key exchange and ML-DSA certificates. Volume 1 has a Spring Boot appendix on this (`app:pqtls`); decide whether to move it here.

When a chapter is added: add its `\import` to `main.tex`, a line to the numbered list on the back cover (`sections/end/backcover.tex`, move the prototype box down or remove it), and update the Introduction and the Conclusion.

## Conventions

This book follows the conventions of volume 1. Read `../java_security/CLAUDE.md` for the full text; the essentials are below.

- **Chapters and appendices** start with `\clearpage`. The `\tikzset` block of shared diagram styles (`dbox`, `ddata`, `dkey`, `dfn`, `dout`, `dgray`) comes after it. Use `\section*` for Introduction and Conclusion.
- **Listings**: every `minted` block goes in a `listing` with caption first, then label (`lst:chN-name`). Output listings are captioned `Output of <ClassName> (Java 25.0.5.1, ...)` and use `linenos=false`. Code longer than a page uses `\captionof{listing}{...}` plus `\label`, with `\Needspace` before it so the caption stays with the code.
- **Labels** carry the chapter number: `fig:ch1-...`, `tab:ch1-...`, `lst:ch1-...`, `sec:ch1-...`. Output labels add `-output`.
- **Tables**: no vertical lines, `\hline` under every row, `\hline\hline` after the header, caption and label first. Do not use `\gls` inside `tabularx`.
- **Floats**: start with `[H]`; use `[htbp]` when `[H]` stretches the page before it. Never put a figure or table inside a long listing or between a program and its output. No `\FloatBarrier`. Check the rendered pages (`pdftoppm`), not only the log.
- **Page breaks**: no orphan headings, no stretched lines; use `\needspace`, never `\newpage`.
- **Acronyms**: define each in `preamble/acronyms.tex` and use `\gls{key}`; plain text in headings, captions, code and diagrams.
- **Code**: package `com.net.ch<N>`, one class per listing, no shared helpers; `javac -Xlint:all` without warnings; lines of at most 86 characters; `\u` escapes for non-ASCII; short labelled output. Print code inline with `minted`; the user publishes the programs in a separate GitHub project, so add no example source folders here. Compile and test in a temporary folder (the scratchpad). Output only from a real run.
- **Diagrams** in TikZ; render each page with a figure and look at it.
- **Facts**: check versions, RFC numbers and sizes against the primary source or by running code. Prefer current standards, and mark what is deprecated.
- **Post-quantum**: protocol chapters (CMS, OpenPGP, TLS) get a `Post-Quantum ...` subsection (`sec:chN-pq`) before "Choosing", as in volume 1. Background lives in volume 1 (Overview chapter); refer to it instead of repeating it. The foundations chapter does not need one.
- **Chapter endings**, in this order: Choosing, Summary, Further Reading, then Books, Videos, Online Courses (and Practice if useful). Check every link; never invent a title, author or URL; say which links could not be checked. Videos and courses are not yet in chapter 1.
- The reference PDF of volume 1 is copyrighted and ignored by git. Summarise sources in your own words. Do not name a reference book in chapters; the Introduction credits sources.

## Gotchas

- Chapters are loaded with `\import`, so paths in `\inputminted` are relative to the chapter folder.
- Never commit local comments that switch chapters off in `main.tex`.
- Do not name a TikZ style `in`, `cap` or `step`.
- Cover text with `\coverspaced` must be plain letters and spaces.
- Shell heredocs: end them with a bare `EOF` on its own line (a stray `\EOF` swallows the rest of the script).

## Git

Remote: `origin` (private GitHub repository `bytemania/java-network-protocols-notes`), branch `main`. Commit or push only when asked.
