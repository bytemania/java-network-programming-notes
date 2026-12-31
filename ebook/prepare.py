#!/usr/bin/env python3
"""Turns the LaTeX sources into files that pandoc can make an e-book from.

Run it after build.sh, because it takes all numbers from main.aux and the cover
from main.pdf. It writes to _ebook/:

  book.tex       one file with simple LaTeX: text, tables, numbers and links
  code/N.html    the listings, coloured with Pygments like in the PDF
  img/N.png      the diagrams and the large formulas, drawn by pdflatex
  widths.json    how wide each picture is in the PDF
  metadata.yaml, highlight.css, cover.png

Needs pdflatex, Ghostscript, and Python 3 with Pygments. ebook/filter.lua puts the
listings and the pictures back into the book.
"""
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_ebook"
DPI = 200


def fail(message):
    sys.exit("prepare.py: " + message)


def braces(text, start):
    """The content of the group that opens at text[start], and where it ends."""
    if text[start] != "{":
        fail("expected { at: " + text[start:start + 60])
    depth, i = 0, start
    while i < len(text):
        if text[i] == "\\":
            i += 1
        elif text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
        i += 1
    fail("no closing } for: " + text[start:start + 60])


def replace_command(text, name, arguments, make):
    r"""Replaces each \name{..}{..} by make(..), also when the groups are nested."""
    pattern, out, at = re.compile(r"\\" + name + r"(?![A-Za-z*])\s*(?=\{)"), [], 0
    while m := pattern.search(text, at):
        out.append(text[at:m.start()])
        end, values = m.end(), []
        for _ in range(arguments):
            value, end = braces(text, end)
            values.append(value)
        out.append(make(*values))
        at = end
    return "".join(out) + text[at:]


# ---------------------------------------------------------------- the sources

def read_sources():
    """The files that main.tex imports, in order, without cover and contents."""
    main = re.sub(r"(?m)(?<!\\)%.*$", "", (ROOT / "main.tex").read_text("utf-8"))
    body = main[main.index(r"\begin{document}"):]
    chapters, appendix = [], False
    for m in re.finditer(r"\\appendix\b|\\import\{([^}]*)\}\{([^}]*)\}", body):
        if m[0] == r"\appendix":
            appendix = True
        elif m[2] not in ("cover", "toc", "acronyms", "backcover"):
            path = ROOT / m[1] / (m[2] + ".tex")
            chapters.append((path.name, appendix, path.read_text("utf-8")))
    return chapters


def read_labels():
    """The number of each label, as LaTeX printed it in the PDF."""
    aux = ROOT / "main.aux"
    if not aux.exists():
        fail("main.aux is missing; run ./build.sh first")
    text = aux.read_text("utf-8", "replace")
    return dict(re.findall(r"(?m)^\\newlabel\{([^}]*)\}\{\{([^}]*)\}", text)), text


def read_acronyms():
    text = (ROOT / "preamble/acronyms.tex").read_text("utf-8")
    return {k: (s, l) for k, s, l in re.findall(
        r"(?m)^\\newacronym\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}", text)}


def read_volume_three():
    text = (ROOT / "preamble/series.tex").read_text("utf-8")
    return (dict(re.findall(r"(?m)^\\defvthree\{(\w+)\}\{(\w+)\}", text)),
            dict(re.findall(r"(?m)^\\defvthreepart\{(\w+)\}\{(\w+)\}", text)))


# ---------------------------------------------------------- listings, pictures

FORMATTER = HtmlFormatter(nowrap=True, style="tango")


def listing_html(options, language, code):
    lexer = get_lexer_by_name(language, stripnl=False, ensurenl=False)
    lines = highlight(code.strip("\n"), lexer, FORMATTER).rstrip("\n").split("\n")
    if "linenos=false" not in options:
        width = len(str(len(lines)))
        lines = [f'<span class="ln">{str(n).rjust(width)}  </span>{line}'
                 for n, line in enumerate(lines, 1)]
    return '<pre class="code"><code>' + "\n".join(lines) + "\n</code></pre>\n"


class Pictures:
    """Collects the diagrams, and draws them all with one run of pdflatex."""

    def __init__(self):
        self.pages, self.styles = [], ""

    def add(self, latex):
        latex = re.sub(r"\\ref(?=\{)", r"\\ref*", latex)      # no blue links
        self.pages.append("{" + self.styles + "\n\\begin{preview}%\n" + latex
                          + "\\end{preview}}\n")
        return len(self.pages)

    def draw(self, aux):
        (OUT / "img").mkdir()
        # The pictures see the same labels as the book
        labels = "\n".join(re.findall(r"(?m)^\\newlabel\{.*$", aux))
        (OUT / "pictures.aux").write_text("\\relax\n" + labels + "\n", "utf-8")
        (OUT / "pictures.tex").write_text(
            "\\documentclass{book}\n\\usepackage{import}\n"
            "\\subimport{preamble}{preamble.tex}\n\\subimport{preamble}{series.tex}\n"
            "\\usepackage[active,tightpage]{preview}\n"
            "\\setlength{\\PreviewBorder}{2pt}\n\\begin{document}\n"
            + "\n".join(self.pages).replace("../../img/", "img/")
            + "\\end{document}\n", "utf-8")
        run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             "-output-directory=" + str(OUT), str(OUT / "pictures.tex")])
        log = (OUT / "pictures.log").read_text("utf-8", "replace")
        if re.search(r"Reference .* undefined", log):
            fail("a picture has an undefined reference, see _ebook/pictures.log")
        # Ghostscript draws the pages in several parts at the same time
        count, parts = len(self.pages), min(4, os.cpu_count() or 1)
        size = -(-count // parts)

        def draw_part(first):
            last = min(first + size - 1, count)
            run(["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=png16m",
                 f"-r{DPI}", "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4",
                 f"-dFirstPage={first}", f"-dLastPage={last}",
                 f"-sOutputFile={OUT}/img/part{first}-%d.png",
                 str(OUT / "pictures.pdf")])
            for n in range(first, last + 1):
                (OUT / f"img/part{first}-{n - first + 1}.png").rename(
                    OUT / f"img/{n}.png")

        with ThreadPoolExecutor(parts) as pool:
            list(pool.map(draw_part, range(1, count + 1, size)))
        widths = {}
        for n in range(1, count + 1):
            data = (OUT / f"img/{n}.png").read_bytes()
            pixels = int.from_bytes(data[16:20], "big")
            widths[f"{n}.png"] = round(pixels * 72.27 / DPI / 11, 1)     # in em
        (OUT / "widths.json").write_text(json.dumps(widths))


def run(command):
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                            errors="replace")
    if result.returncode:
        fail(" ".join(command[:3]) + " failed:\n" + result.stdout[-3000:]
             + result.stderr[-1000:])


# ------------------------------------------------------------------- the text

class Converter:
    KINDS = {"figure": "Figure", "table": "Table", "listing": "Listing"}

    def __init__(self, labels, acronyms, volume_three):
        self.labels, self.acronyms = labels, acronyms
        self.chapters, self.parts = volume_three
        self.pictures, self.listings, self.used = Pictures(), 0, set()
        self.chapter_number = 0
        self.appendix_number = 0

    def chapter(self, name, appendix, text):
        # 1. What must not be touched by the rest: listings and pictures
        text = re.sub(r"\\begin\{minted\}(?:\[([^\]]*)\])?\{(\w+)\}\n(.*?)"
                      r"\\end\{minted\}", self.listing, text, flags=re.S)
        text = re.sub(r"(?m)(?<!\\)%.*\n[ \t]*", "", self.keep_pictures(text))
        text = re.sub(r"\\\[(.*?)\\\]", lambda m: self.picture(
            r"$\displaystyle " + m[1].strip() + "$\n"), text, flags=re.S)
        # 2. Commands that only matter on paper
        text = re.sub(r"\\Needspace\{[^}]*\}|\\needspace\{[^}]*\}|\\(clearpage|newpage|"
                      r"cleardoublepage|begingroup|endgroup|phantomsection|allowbreak|"
                      r"raggedright|centering)(?![A-Za-z])", "", text)
        text = replace_command(text, "addcontentsline", 3, lambda *a: "")
        text = replace_command(text, "markboth", 2, lambda *a: "")
        text = replace_command(text, "mbox", 1, lambda a: a)
        text = text.replace(r"\LaTeX{}", "LaTeX").replace(r"\,\%", "\u202f\\%")
        # 3. Our own macros
        text = replace_command(text, "vthreenum", 1, lambda k: self.chapters[k])
        text = replace_command(text, "vthreepart", 1,
                               lambda k: f"Part~{self.parts[k]} of Volume~3")
        text = replace_command(text, "vthree", 1,
                               lambda k: f"Volume~3, Chapter~{self.chapters[k]}")
        text = re.sub(r"\\gls(pl)?\{([^}]*)\}", self.acronym, text)
        # 4. Tables, captions, headings, links
        text = re.sub(r"\\begin\{tabular\}(?=\{)", "\\\\begin{tabular}", text)
        text = self.tables(text)
        text = self.floats(text)
        text = self.headings(text, name, appendix)
        text = re.sub(r"(?:\b(Chapter|Section|Figure|Table|Listing|Appendix)~)?"
                      r"\\ref\{([^}]*)\}", self.reference, text)
        return text

    def listing(self, m):
        self.listings += 1
        (OUT / f"code/{self.listings}.html").write_text(
            listing_html(m[1] or "", m[2], m[3]), "utf-8")
        return ("\n\\begin{verbatim}\n@@LISTING " + str(self.listings)
                + "@@\n\\end{verbatim}\n")

    def keep_pictures(self, text):
        self.pictures.styles = "".join(
            "\\tikzset{" + braces(text, m.end())[0] + "}"
            for m in re.finditer(r"\\tikzset(?=\{)", text))
        text = replace_command(text, "tikzset", 1, lambda a: "")
        return re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}\n?",
                      lambda m: self.picture(m[0]), text, flags=re.S)

    def picture(self, latex):
        n = self.pictures.add(latex)
        return f"\n\n\\includegraphics{{img/{n}.png}}\n\n"

    def acronym(self, m):
        short, long = self.acronyms[m[2]]
        end = "s" if m[1] else ""
        if m[2] in self.used:
            return short + end
        self.used.add(m[2])
        return f"{long}{end} ({short}{end})"

    @staticmethod
    def tables(text):
        """Plain columns, and one line under the header instead of two."""
        out, at = [], 0
        for m in re.finditer(r"\\begin\{tabular\}(?=\{)", text):
            spec, end = braces(text, m.end())
            spec = re.sub(r">\{[^{}]*\}", lambda a: "R" if "raggedleft" in a[0]
                          else "C" if "centering" in a[0] else "", spec)
            spec = re.sub(r"p\{[^}]*\}", "l", spec)
            spec = spec.replace("Rl", "r").replace("Cl", "c").replace("|", "")
            if not re.fullmatch(r"[lrc]+", spec):
                fail("a table has columns that are not known: " + spec)
            out += [text[at:m.start()], r"\begin{tabular}{" + spec + "}"]
            at = end
        text = "".join(out) + text[at:]
        return re.sub(r"\\hline\s*\\hline", r"\\hline", text)

    def floats(self, text):
        """A box with the caption on top, as in the PDF."""
        def caption(kind, title, label):
            number = self.labels.get(label) or fail("unknown label " + label)
            return (f"\\label{{{label}}}\\textbf{{{self.KINDS[kind]}~{number}:}} "
                    f"{title.strip()}\n\n")

        def box(m):
            kind, body = m[1], m[2]
            start = body.index(r"\caption") + len(r"\caption")
            title, end = braces(body, start)
            label = re.search(r"\\label\{([^}]*)\}", body[end:])
            rest = body[end:].replace(label[0], "", 1)
            return (f"\n\\begin{{{kind}box}}\n" + caption(kind, title, label[1])
                    + rest.strip() + f"\n\\end{{{kind}box}}\n")

        text = re.sub(r"\\begin\{(figure|table|listing)\}(?:\[H\])?(.*?)"
                      r"\\end\{\1\}", box, text, flags=re.S)
        out, at = [], 0
        for m in re.finditer(r"\\captionof\{listing\}(?=\{)", text):
            title, end = braces(text, m.end())
            rest = re.compile(r"\s*\\label\{([^}]*)\}\s*(\\begin\{verbatim\}.*?"
                              r"\\end\{verbatim\})", re.S).match(text, end)
            if not rest:
                fail("a long listing without label or code: " + title)
            out += [text[at:m.start()], "\n\\begin{listingbox}\n",
                    caption("listing", title, rest[1]), rest[2],
                    "\n\\end{listingbox}\n"]
            at = rest.end()
        return "".join(out) + text[at:]

    def headings(self, text, name, appendix):
        """Writes the number into each heading, and compares it with the PDF."""
        counters, chapter = [0, 0], None

        def heading(m):
            nonlocal chapter
            level, star = m[1], m[2]
            title, end = braces(m.string, m.end())
            label = re.compile(r"\s*\\label\{([^}]*)\}").match(m.string, end)
            if level == "chapter" and not star:
                if appendix:
                    self.appendix_number += 1
                    chapter = chr(64 + self.appendix_number)
                    prefix = f"Appendix {chapter}. "
                else:
                    self.chapter_number += 1
                    chapter = str(self.chapter_number)
                    prefix = f"{chapter}. "
                number = chapter
            elif star or level == "paragraph":
                number = prefix = ""
            else:
                if level == "section":
                    counters[:] = [counters[0] + 1, 0]
                    number = f"{chapter}.{counters[0]}"
                else:
                    counters[1] += 1
                    number = f"{chapter}.{counters[0]}.{counters[1]}"
                prefix = number + " "
            if label and self.labels.get(label[1]) != number:
                fail(f"{name}: {label[1]} is {self.labels.get(label[1])} in the PDF, "
                     f"but {number} here")
            tail = label[0].strip() if label else ""
            return f"\\{level}{{{prefix}{title}}}{tail}", label.end() if label else end

        out, at = [], 0
        for m in re.finditer(r"\\(chapter|section|subsection|paragraph)(\*?)(?=\{)",
                             text):
            new, end = heading(m)
            out += [text[at:m.start()], new, "\n\n" if m[1] == "paragraph" else ""]
            at = end
        return "".join(out) + text[at:]

    def reference(self, m):
        number = self.labels.get(m[2]) or fail("unknown label " + m[2])
        word = m[1] + "~" if m[1] else ""
        return f"\\hyperref[{m[2]}]{{{word}{number}}}"

    def acronym_list(self):
        rows = sorted((self.acronyms[k] for k in self.used), key=lambda r: r[0].lower())
        return "\\chapter{Acronyms}\n\n\\begin{description}\n" + "\n".join(
            f"\\item[{short}] {long}" for short, long in rows) + "\n\\end{description}\n"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "code").mkdir(parents=True)
    labels, aux = read_labels()
    book = Converter(labels, read_acronyms(), read_volume_three())
    chapters = [book.chapter(*c) for c in read_sources()]
    text = book.acronym_list() + "\n" + "\n\n".join(chapters)
    (OUT / "book.tex").write_text(text, "utf-8")

    book.pictures.draw(aux)
    run(["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=png16m", "-r180",
         "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4", "-dFirstPage=1", "-dLastPage=1",
         f"-sOutputFile={OUT}/cover.png", "main.pdf"])
    (OUT / "highlight.css").write_text(FORMATTER.get_style_defs("pre.code"), "utf-8")

    title = (ROOT / "preamble/title.tex").read_text("utf-8")
    author = re.search(r"\\author\{(\w+), ([^\\\n]*(?:\\'\w[^\\\n]*)?)", title)
    first = re.sub(r"\\'(\w)", lambda m: m[1] + "\u0301", author[2])
    version = os.environ.get("BOOK_VERSION", "")
    meta = {
        "title": "Java Network Programming",
        "subtitle": "Study Notes, Volume 2",
        "author": f"{first} {author[1]}",
        "date": datetime.date.today().isoformat(),
        "lang": "en-GB",
        "rights": "CC BY-NC 4.0. " + ("Version " + version if version else "Draft"),
        "identifier": "https://github.com/bytemania/java-network-programming-notes",
        "toc-title": "Contents",
    }
    (OUT / "metadata.yaml").write_text(json.dumps(meta, ensure_ascii=False), "utf-8")
    print(f"_ebook: {len(chapters)} chapters, {book.listings} listings, "
          f"{len(book.pictures.pages)} pictures, {len(book.used)} acronyms")


if __name__ == "__main__":
    main()
