# Java Network Protocols: Study Notes (Volume 2)

Personal study notes on network protocols in Java, written in LaTeX. This is volume 2; volume 1 is [Java Security](https://github.com/bytemania/java-security-notes). **Status: draft prototype**, with the structure and one example chapter (network foundations in Java). Planned: CMS and S/MIME, OpenPGP, and TLS with post-quantum key exchange.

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
  front/        Cover, introduction, acronyms, contents, lists
  main/         Chapters
  back/         Appendices
  end/          Conclusion and back cover
CLAUDE.md       Conventions for writing with Claude Code
```

## Licence

MIT. See [LICENSE](LICENSE). Please do not sell this content.
