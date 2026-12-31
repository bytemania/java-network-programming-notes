# Java Network Programming: Study Notes (Volume 2)

Personal study notes on network programming in Java, written in LaTeX: sockets, TCP in depth, buffers and framing, NIO, servers and pools, scalability, fairness, debugging, interoperability, reliable requests, and a secure channel built by hand with Bouncy Castle. **Status: draft**: all 12 chapters and the four appendices are written, and the volume has not been reviewed as a whole.

This is volume 2 of three:

1. [Java Security](https://github.com/bytemania/java-security-notes): the cryptographic primitives with the JCA, the JCE and Bouncy Castle.
2. **Java Network Programming** (this repository): the networking foundation.
3. [Java Network Protocols](https://github.com/bytemania/java-network-protocols-notes): CMS, OpenPGP, TLS, HTTP, mail, file transfer and cloud storage.

## Download

The newest version: [**PDF**](https://github.com/bytemania/java-network-programming-notes/releases/latest/download/java-network-programming.pdf), [**EPUB**](https://github.com/bytemania/java-network-programming-notes/releases/latest/download/java-network-programming.epub), [**MOBI**](https://github.com/bytemania/java-network-programming-notes/releases/latest/download/java-network-programming.mobi). Older versions are on the [releases page](https://github.com/bytemania/java-network-programming-notes/releases).

The PDF has the best layout. The EPUB is the right file for phones, tablets and e-readers. The MOBI is only for old Kindles.

## Code

The programs printed in the notes are in a separate project, [java_network_programming](https://github.com/bytemania/java_network_programming): one Gradle module for each chapter, under the MIT licence.

## Requirements

- A recent TeX distribution ([TeX Live](https://tug.org/texlive/) or [MacTeX](https://tug.org/mactex/)), with `latexmk`, `makeglossaries` and `latexminted`.
- Python 3 (used by `minted`), Perl and Bash.
- For the e-books also: Ghostscript, Pygments for Python, [pandoc](https://pandoc.org/) 3.8 or later, [calibre](https://calibre-ebook.com/), and [EPUBCheck](https://www.w3.org/publishing/epubcheck/) if you want to check the result.

## Build

```sh
./build.sh           # builds main.pdf
./build.sh --clean   # rebuilds from scratch
./build-ebooks.sh    # builds main.epub and main.mobi, after build.sh
./clean.sh [--all]   # removes generated files (and the books with --all)
```

GitHub builds the book too ([book.yml](.github/workflows/book.yml)). Each push to `main` that changes the book publishes the three files as a new release, named after the date and the build number, for example `2026-12-31b122`. A pull request only checks that the book still builds.

Every commit adds an entry to [CHANGELOG.md](CHANGELOG.md), and the new entries become the notes of the release. A git hook looks for the entry; switch it on once with `git config core.hooksPath .githooks`.

## Layout

```
main.tex        Entry point: selects which sections are included
preamble/       Packages, acronyms, title, covers, DRAFT watermark
sections/
  front/        Cover, introduction, acronyms, contents
  main/         Chapters
  back/         Appendices
  end/          Conclusion and back cover
CLAUDE.md       Conventions for writing with Claude Code
ebook/          Scripts and style of the EPUB and MOBI versions
.github/        Workflows that build and publish the book and check the changelog
.githooks/      The changelog check before a commit
CHANGELOG.md    What changed, one entry for each commit
```

## Licence

[Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) (CC BY-NC 4.0). You may copy and change these notes with credit, but not use them for commercial purposes. See [LICENSE](LICENSE).
