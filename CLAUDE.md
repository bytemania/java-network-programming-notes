# CLAUDE.md

LaTeX study notes: **Java Network Protocols**, volume 2 of the series. Volume 1 is `../java_security` (Java Security: cryptography with the JCA, JCE and Bouncy Castle). This volume is about the protocols that use those building blocks. It is currently a **draft**: the full structure, with chapters 1 and 2 written.

## Commands

- `./build.sh` builds `main.pdf`; `./build.sh --clean` rebuilds from scratch.
- `./clean.sh` removes generated files; `./clean.sh --all` also removes the PDF.
- `.latexmkrc` runs `makeglossaries` for the acronym list.

## Layout

- `main.tex`: entry point; document class `book` (`twoside,openright`), so a chapter is `\chapter`, a part is `\part`, and headings go `\chapter` > `\section` > `\subsection`. This differs from volume 1 (`article`, chapter = `\section`): shift the levels by one when importing text from volume 1 or from `../book2_protocols_drafts`. Appendices are `\chapter`s after `\appendix` and `\appendixmatter` (pages A-1, B-1, ...). Introduction and Conclusion use `\chapter*`. Do not use `\backmatter` (it removes the appendix letters), and do not remove the `titlepage` redefinition in `preamble/preamble.tex`.
- `main.tex` (cont.): Chapters are switched on and off with `\import` lines. The DRAFT watermark (`preamble/draft.tex`) and the DRAFT tag on the front cover are **on** while the book is a draft. To remove them, comment out the `draft.tex` line in `main.tex` and the DRAFT node in `sections/front/cover.tex`.
- `preamble/`: packages, styles, title and watermark. `covers.tex` holds what the two covers share (colours, Fira fonts, background, lattice, padlock). Copied from volume 1: keep the two in step when one changes.
- `sections/front/`: cover, introduction, acronyms, table of contents and the lists of figures, tables and listings (in that order).
- `sections/main/`: chapters (see Chapter order).
- `sections/back/`: appendices (`installation.tex`, `app:installation`: Java, the Bouncy Castle modules with Gradle, Maven and the class path, and the tools).
- `sections/end/`: `conclusion.tex` and `backcover.tex`.
- `examples/`: files printed in the notes.

## Chapter order (approved)

Chapters 1 and 2 are written; the other chapters are empty files with only `\chapter` and `\label`. Fill them in this order. Each depends only on earlier ones.

| Part | Ch | Title | File | Label |
|---|---|---|---|---|
| I Foundations | 1 | Getting Started with Network Programming | `network.tex` | `sec:ch1-net` |
| | 2 | Network Addressing | `addressing.tex` | `sec:ch2-addr` |
| | 3 | TCP Sockets in Depth | `tcp.tex` | `sec:ch3-tcp` |
| | 4 | Buffers, Streams and Framing | `buffers.tex` | `sec:ch4-buffers` |
| | 5 | NIO Support for Networking | `nio.tex` | `sec:ch5-nio` |
| | 6 | Client/Server Development and Pools | `clientserver.tex` | `sec:ch6-cs` |
| | 7 | Network Scalability | `scalability.tex` | `sec:ch7-scale` |
| | 8 | Debugging and Observing Network Programs | `netdebug.tex` | `sec:ch8-debug` |
| | 9 | Network Interoperability | `interop.tex` | `sec:ch9-interop` |
| | 10 | Network Security with Bouncy Castle | `netsecurity.tex` | `sec:ch10-sec` |
| II Message-Level Security | 11 | CMS and S/MIME | `smime.tex` | `sec:ch11-smime` |
| | 12 | OpenPGP (v4 and v6) | `openpgp.tex` | `sec:ch12-openpgp` |
| III Transport Security | 13 | TLS 1.3 | `tls13.tex` | `sec:ch13-tls` |
| | 14 | Mutual TLS (mTLS) | `mtls.tex` | `sec:ch14-mtls` |
| IV HTTP | 15 | HTTP | `http.tex` | `sec:ch15-http` |
| | 16 | HTTPS | `https.tex` | `sec:ch16-https` |
| | 17 | REST over HTTPS | `rest.tex` | `sec:ch17-rest` |
| V Mail and Business Messaging | 18 | SMTP | `smtp.tex` | `sec:ch18-smtp` |
| | 19 | AS2 (HTTP(S) + S/MIME + MDN) | `as2.tex` | `sec:ch19-as2` |
| VI File Transfer | 20 | FTP | `ftp.tex` | `sec:ch20-ftp` |
| | 21 | FTPS (explicit and implicit) | `ftps.tex` | `sec:ch21-ftps` |
| | 22 | SFTP | `sftp.tex` | `sec:ch22-sftp` |
| VII Cloud Storage | 23 | Amazon S3 (SigV4) | `s3.tex` | `sec:ch23-s3` |
| | 24 | Google Cloud Storage | `gcs.tex` | `sec:ch24-gcs` |
| | 25 | Google Drive | `drive.tex` | `sec:ch25-drive` |

- Chapter 11 has a finished draft, with programs and outputs, in `../book2_protocols_drafts/cms/` (see its integration patches; shift its headings down one level).
- Volume 1 has a Spring Boot appendix on TLS 1.3 with post-quantum key exchange (`app:pqtls`); decide whether to move it to chapter 13.
- The back cover lists all 25 chapters in two columns (1-13, 14-25); update it if a title changes.

## Part I: Foundations (deep, with security from Bouncy Castle)

The user wants Part I to be a deep course in network programming with Java: sockets, `java.net`, debugging, buffers, keep-alive, file descriptors and pools, with the security side done with Bouncy Castle. The outline was inspired by a network-programming course outline the user shared (Getting Started, Network Addressing, NIO, Client/Server Development, Peer-to-Peer, UDP and Multicasting, Network Scalability, Network Security, Network Interoperability). If a source is credited, do it only in the Introduction, after checking its exact title and author.

**Relevance rule.** Part I covers only what the protocols of Parts II-VII need. All of them run over TCP, so UDP, multicast, peer-to-peer networking and Unix-domain sockets were removed by the user's choice; do not add them back.

**Exclusion rule.** Anything that belongs to a protocol of Parts II-VII stays out of Part I: HTTP (keep-alive, `HttpClient`, `URLConnection`), TLS (`SSLSocket`, `SSLEngine`, `javax.net.debug`), DNS protocol internals (only Java name resolution and caching), FTP/SFTP, SSH, SMTP, STUN/TURN internals. At most name them once with a forward `\ref`.

Planned content (chapters 1 and 2 are written; refine each next chapter with the user):

1. **Getting Started**: layers and encapsulation, map of `java.net` and `java.nio.channels`, first TCP echo, how Part I is organised.
2. **Network Addressing**: IPv4/IPv6, CIDR, `InetAddress`, `Inet6Address` scopes, `NetworkInterface`, loopback/wildcard/link-local, `java.net.preferIPv4Stack`/`preferIPv6Addresses`, name resolution and the JVM cache (`networkaddress.cache.ttl`, `InetAddressResolver` SPI, JEP 418), ports and the ephemeral range, NAT.
3. **TCP Sockets in Depth**: header field by field, handshake, sequence and acknowledgement numbers, the state machine and TIME_WAIT (TikZ), FIN vs RST, half-close, `Socket`/`ServerSocket` lifecycle, backlog, connect vs read timeouts, options (`TCP_NODELAY` and Nagle measured, `SO_RCVBUF`/`SO_SNDBUF`, `SO_LINGER`, `SO_REUSEADDR`/`SO_REUSEPORT`, `IP_TOS`), **keep-alive** (`SO_KEEPALIVE`, `jdk.net.ExtendedSocketOptions.TCP_KEEPIDLE/INTERVAL/COUNT`, NAT idle timeouts, application heartbeats), **file descriptors** (`ulimit -n`, `lsof`, leaks, `UnixOperatingSystemMXBean`).
4. **Buffers, Streams and Framing**: kernel buffers, flow-control window, back-pressure, stream stack and `flush`, partial reads, framing (delimiter, length prefix, maximum size), `ByteBuffer` heap/direct and flip/compact, zero-copy `FileChannel.transferTo` measured.
5. **NIO**: `SocketChannel`, the `Selector` loop, `OP_WRITE` and partial writes, `AsynchronousSocketChannel`.
6. **Client/Server and Pools**: server designs (iterative, thread per connection), **thread pools** (`ThreadPoolExecutor`, bounded queues, rejection policies, sizing; virtual threads and why they are not pooled), **connection pools** (borrow/return, validation, idle eviction, maximum lifetime, interplay with keep-alive and NAT), **buffer pools** (direct-buffer reuse, `BufferPoolMXBean`), graceful shutdown, a small request/response protocol.
7. **Scalability**: C10K and beyond, virtual threads vs selectors measured, accept queue, ephemeral-port exhaustion, TIME_WAIT, descriptor limits, a load generator, latency percentiles.
8. **Debugging and Observing**: exceptions reproduced (refused, connect/read timeouts, reset, broken pipe, bind, unknown host), `jdk.includeInExceptions`, `netstat`/`lsof`/`nc`/`tcpdump`/`tshark` (macOS and Linux table; captures that need root are run by the user), a Java wiretap hexdump proxy (reused in chapter 10), a fault-injection proxy, JFR `jdk.SocketRead`/`jdk.SocketWrite`, `jcmd` thread dumps.
9. **Interoperability**: byte order, binary vs text encodings, charsets, versioning a wire format, Java talking to `nc` and to a Python peer, Java serialization dangers and `ObjectInputFilter`.
10. **Network Security with Bouncy Castle** (user's choices): traffic analysis with the wiretap (what encryption hides and what still leaks: endpoints, lengths, timing); socket hardening (timeouts, maximum frame size, slowloris, connection limits, BC DRBG); a hand-built secure channel (X25519 + ML-KEM-768 hybrid, HKDF, ChaCha20-Poly1305 or AES-GCM frames, counter nonces, length in the AAD, replay and truncation protection, key confirmation, pinned Ed25519/ML-DSA keys; JDK first, then BC); secure file transfer through it (chunked AEAD, final-chunk flag, SHA3-256 with BC); why it is still not TLS (forward reference to chapter 13); the `Post-Quantum` subsection `sec:ch10-pq`.

Code for Part I: package `com.net.ch<N>`, loopback only, no external hosts.

## Scope and depth (user requirement)

- **Detailed, not introductory.** Every chapter is written in detail. Each protocol is studied from its primary specification (RFCs, standards, vendor documentation), not from summaries: the message formats down to the bytes, the state machine or handshake step by step, the options and extensions, the error cases, the security considerations and the known attacks. Show real traffic or real wire output (hex dumps, captured handshakes, headers, command and reply sequences) from programs that were run, and explain it field by field. Cite the exact RFC sections.
- **Implement it, do not only call it.** Where it helps understanding, build the protocol (or its core) by hand in Java next to the library version, and compare the two. Test against the official test vectors or a reference implementation (OpenSSL, GnuPG, OpenSSH, curl, a real server) where possible.
- **Focus on security with Bouncy Castle.** This is a book about secure protocols with the Bouncy Castle libraries, as volume 1 is about the primitives. For each protocol, use the Bouncy Castle module that fits (`bcprov`, `bcutil`, `bcpkix` for CMS, S/MIME, TSP, CMP and certificates, `bcmail` for S/MIME mail, `bcpg` for OpenPGP, `bctls` for the BCJSSE provider and the low-level TLS API, and others as needed), and show the JDK way first, then Bouncy Castle where it adds something (more algorithms, post-quantum, OpenPGP v6, control over the handshake). Say which module and version each example needs, and say plainly where Bouncy Castle has no support. Protocols without a Bouncy Castle module (HTTP, FTP, cloud APIs) still cover their security side: TLS and mTLS configuration, authentication, request signing, key and certificate handling, with Bouncy Castle used for the cryptography where it fits.
- **Security first in every chapter.** Threat model, what the protocol protects and what it does not, secure defaults, deprecated versions and options (mark them), common misconfigurations, and the `Post-Quantum` subsection described below.

## Conventions

This book follows the conventions of volume 1. Read `../java_security/CLAUDE.md` for the full text; the essentials are below.

- **Chapters and appendices** are `\chapter`s (they start on a new right page by themselves; no `\clearpage`). The `\tikzset` block of shared diagram styles (`dbox`, `ddata`, `dkey`, `dfn`, `dout`, `dgray`) comes after it. Use `\chapter*` for Introduction and Conclusion.
- **Listings**: every `minted` block goes in a `listing` with caption first, then label (`lst:chN-name`). Output listings are captioned `Output of <ClassName> (Java 25.0.5.1, ...)` and use `linenos=false`. Code longer than a page uses `\captionof{listing}{...}` plus `\label`, with `\Needspace` before it so the caption stays with the code.
- **Labels** carry the chapter number: `fig:ch1-...`, `tab:ch1-...`, `lst:ch1-...`, `sec:ch1-...`. Output labels add `-output`.
- **Tables**: no vertical lines, `\hline` under every row, `\hline\hline` after the header, caption and label first. Do not use `\gls` inside `tabularx`.
- **Floats and page bottoms**: this volume uses `\raggedbottom` (in `preamble/preamble.tex`), so a float that does not fit leaves space at the bottom of the page instead of stretching the lines; there are no stretched pages to fix, unlike volume 1. Use `[H]` for figures, tables and short listings so they stay where they are written. A large gap at the bottom of a page is still a defect: fix it by moving the paragraph that introduces the float before it, by making a code listing breakable (`\Needspace` + `\captionof`, used for any listing over about 30 lines), or by making a figure more compact. Never put a figure or table inside a long listing or between a program and its output. No `\FloatBarrier`. Check the rendered pages (`pdftoppm`), not only the log.
- **Page breaks**: no orphan headings, no stretched lines; use `\needspace`, never `\newpage`.
- **Acronyms**: define each in `preamble/acronyms.tex` and use `\gls{key}`; plain text in headings, captions, code and diagrams.
- **Code**: package `com.net.ch<N>`, one class per listing, no shared helpers; `javac -Xlint:all` without warnings; lines of at most 86 characters; `\u` escapes for non-ASCII; short labelled output. Print code inline with `minted`; the user publishes the programs in a separate GitHub project, so add no example source folders here. Compile and test in a temporary folder (the scratchpad). Output only from a real run.
- **Diagrams** in TikZ; render each page with a figure and look at it.
- **Facts**: check versions, RFC numbers and sizes against the primary source or by running code. Prefer current standards, and mark what is deprecated.
- **Post-quantum**: protocol chapters (CMS, OpenPGP, TLS) get a `Post-Quantum ...` subsection (`sec:chN-pq`) before "Choosing", as in volume 1. Background lives in volume 1 (Overview chapter); refer to it instead of repeating it. In Part I only chapter 12 needs one (`sec:ch10-pq`).
- **Chapter endings**, in this order: Choosing, Summary, Further Reading, then Books, Videos, Online Courses (and Practice if useful). Check every link; never invent a title, author or URL; say which links could not be checked. Videos and courses are not yet in chapter 1.
- The reference PDF of volume 1 is copyrighted and ignored by git. Summarise sources in your own words. Do not name a reference book in chapters; the Introduction credits sources.

## Gotchas

- Chapters are loaded with `\import`, so paths in `\inputminted` are relative to the chapter folder.
- Never commit local comments that switch chapters off in `main.tex`.
- Do not name a TikZ style `in`, `cap` or `step`.
- Cover text with `\coverspaced` must be plain letters and spaces.
- Shell heredocs: end them with a bare `EOF` on its own line (a stray `\EOF` swallows the rest of the script).

## Git

Remote: `origin` (public GitHub repository `bytemania/java-network-protocols-notes`), branch `main`. Commit or push only when asked.
