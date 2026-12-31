# Java Network Programming: Study Notes (Volume 2)

Personal study notes on network programming in Java, written in LaTeX: sockets, TCP in depth, buffers and framing, NIO, servers and pools, scalability, fairness, debugging, interoperability, reliable requests, and a secure channel built by hand with Bouncy Castle. **Status: draft**: all 12 chapters and the four appendices are written, and the volume has not been reviewed as a whole.

This is volume 2 of three:

1. [Java Security](https://github.com/bytemania/java-security-notes): the cryptographic primitives with the JCA, the JCE and Bouncy Castle.
2. **Java Network Programming** (this repository): the networking foundation.
3. [Java Network Protocols](https://github.com/bytemania/java-network-protocols-notes): CMS, OpenPGP, TLS, HTTP, mail, file transfer and cloud storage.

## Requirements

- A recent TeX distribution ([TeX Live](https://tug.org/texlive/) or [MacTeX](https://tug.org/mactex/)), with `latexmk`, `makeglossaries` and `latexminted`.
- Python 3 (used by `minted`), Perl and Bash.

## Build

```sh
./build.sh           # builds main.pdf
./build.sh --clean   # rebuilds from scratch
./clean.sh [--all]   # removes generated files (and the PDF with --all)
```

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
```

## Licence

[Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) (CC BY-NC 4.0). You may copy and change these notes with credit, but not use them for commercial purposes. See [LICENSE](LICENSE).
