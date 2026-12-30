# CLAUDE.md

LaTeX study notes: **Java Network Programming**, volume 2 of a series of three. Volume 1 is `../java_security` (Java Security: cryptography with the JCA, JCE and Bouncy Castle). Volume 3 is `../java_network_protocols` (Java Network Protocols: CMS, OpenPGP, TLS, HTTP, mail, file transfer and cloud storage). This volume is the foundation between them: a deep course in network programming with Java, with the security side done with Bouncy Castle. It is currently a **draft**: the full structure, with chapters 1 to 9 written. It was split from the protocols book in December 2026; the history of chapters 1-3 is in this repository.

## Commands

- `./build.sh` builds `main.pdf`; `./build.sh --clean` rebuilds from scratch.
- `./clean.sh` removes generated files; `./clean.sh --all` also removes the PDF.
- `.latexmkrc` runs `makeglossaries` for the acronym list.

## Layout

- `main.tex`: entry point; document class `book` (`twoside,openright`), so a chapter is `\chapter` (this volume has no parts), and headings go `\chapter` > `\section` > `\subsection`. This differs from volume 1 (`article`, chapter = `\section`): shift the levels by one when importing text from volume 1 or from `../book2_protocols_drafts`. Appendices are `\chapter`s after `\appendix` and `\appendixmatter` (pages A-1, B-1, ...). Introduction and Conclusion use `\chapter*`. Do not use `\backmatter` (it removes the appendix letters), and do not remove the `titlepage` redefinition in `preamble/preamble.tex`.
- `main.tex` (cont.): Chapters are switched on and off with `\import` lines. The DRAFT watermark (`preamble/draft.tex`) and the DRAFT tag on the front cover are **on** while the book is a draft. To remove them, comment out the `draft.tex` line in `main.tex` and the DRAFT node in `sections/front/cover.tex`.
- `preamble/`: packages, styles, title and watermark. `covers.tex` holds what the two covers share (colours, Fira fonts, background, lattice, padlock). Copied from volume 1: keep the three volumes in step when one changes. `series.tex` maps the chapters and parts of volume 3 for cross-references (see Cross-references).
- `sections/front/`: cover, introduction, acronyms, table of contents and the lists of figures, tables and listings (in that order).
- `sections/main/`: chapters (see Chapter order).
- `sections/back/`: appendices (`installation.tex`, `app:installation`: Java, the Bouncy Castle modules with Gradle, Maven and the class path, and the tools; `httpserver.tex`, `app:http`: a small HTTP/1.1 server built twice, with `Socket` and virtual threads and with a `Selector`, package `com.net.appb`; `threaddumps.tex`, `app:tda`: reading thread dumps with TDA (Thread Dump Analyzer) 3.2, its window and its MCP server, and with Claude Code, at the user's request; `flightrecorder.tex`, `app:jfr`: Java Flight Recorder for applications that hang, package `com.net.appd`, at the user's request).
- `sections/end/`: `conclusion.tex` and `backcover.tex`.
- `examples/`: files printed in the notes.
- `img/`: screenshots, included as `../../img/<name>.png`; labels are drawn over them with TikZ.

## Chapter order (approved)

Chapters 1 to 9 are written; the other chapters are empty files with only `\chapter` and `\label`. Fill them in this order. Each depends only on earlier ones.

| Ch | Title | File | Label |
|---|---|---|---|
| 1 | Getting Started with Network Programming | `network.tex` | `sec:ch1-net` |
| 2 | Network Addressing | `addressing.tex` | `sec:ch2-addr` |
| 3 | TCP Sockets in Depth | `tcp.tex` | `sec:ch3-tcp` |
| 4 | Buffers, Streams and Framing | `buffers.tex` | `sec:ch4-buffers` |
| 5 | NIO Support for Networking | `nio.tex` | `sec:ch5-nio` |
| 6 | Client/Server Development and Pools | `clientserver.tex` | `sec:ch6-cs` |
| 7 | Network Scalability | `scalability.tex` | `sec:ch7-scale` |
| 8 | Fairness | `fairness.tex` | `sec:ch8-fair` |
| 9 | Debugging and Observing Network Programs | `netdebug.tex` | `sec:ch9-debug` |
| 10 | Network Interoperability | `interop.tex` | `sec:ch10-interop` |
| 11 | Network Security with Bouncy Castle | `netsecurity.tex` | `sec:ch11-sec` |

- The back cover lists the 11 chapters in two columns (1-6, 7-11); update it if a title changes.

## Cross-references to volume 3

Volume 3 is a separate document, so `\ref` cannot reach it. Use the macros of `preamble/series.tex`: `\vthree{tls}` prints "Volume~3, Chapter~3", `\vthreenum{tls}` prints the number alone (for table cells, written as `Vol.~3, ch.~\vthreenum{tls}`), and `\vthreepart{transport}` prints "Part~II of Volume~3". Keys: `smime openpgp tls mtls http https rest smtp as2 ftp ftps sftp s3 gcs drive`; parts: `message transport http mail files cloud`. An unknown key stops the build. When volume 3 renumbers a chapter, change only `series.tex`.

## Content (deep, with security from Bouncy Castle)

The user wants this volume to be a deep course in network programming with Java: sockets, `java.net`, debugging, buffers, keep-alive, file descriptors and pools, with the security side done with Bouncy Castle. The outline was inspired by a network-programming course outline the user shared (Getting Started, Network Addressing, NIO, Client/Server Development, Peer-to-Peer, UDP and Multicasting, Network Scalability, Network Security, Network Interoperability). If a source is credited, do it only in the Introduction, after checking its exact title and author.

**Relevance rule.** This volume covers only what the protocols of volume 3 need. All of them run over TCP, so UDP, multicast, peer-to-peer networking and Unix-domain sockets were removed by the user's choice; do not add them back.

**Exclusion rule.** Anything that belongs to a protocol of volume 3 stays out of this volume: HTTP (keep-alive, `HttpClient`, `URLConnection`), TLS (`SSLSocket`, `SSLEngine`, `javax.net.debug`), DNS protocol internals (only Java name resolution and caching), FTP/SFTP, SSH, SMTP, STUN/TURN internals. At most name them once with a `\vthree` reference. One exception, asked for by the user: the appendix `app:http`, which explains only as much HTTP as its server needs.

Planned content (chapters 1 to 9 are written; refine each next chapter with the user):

1. **Getting Started**: layers and encapsulation, map of `java.net` and `java.nio.channels`, first TCP echo, how the volume is organised.
2. **Network Addressing**: IPv4/IPv6, CIDR, `InetAddress`, `Inet6Address` scopes, `NetworkInterface`, loopback/wildcard/link-local, `java.net.preferIPv4Stack`/`preferIPv6Addresses`, name resolution and the JVM cache (`networkaddress.cache.ttl`, `InetAddressResolver` SPI, JEP 418), ports and the ephemeral range, NAT.
3. **TCP Sockets in Depth**: header field by field, handshake, sequence and acknowledgement numbers, the state machine and TIME_WAIT (TikZ), FIN vs RST, half-close, `Socket`/`ServerSocket` lifecycle, backlog, connect vs read timeouts, options (`TCP_NODELAY` and Nagle measured, `SO_RCVBUF`/`SO_SNDBUF`, `SO_LINGER`, `SO_REUSEADDR`/`SO_REUSEPORT`, `IP_TOS`), **keep-alive** (`SO_KEEPALIVE`, `jdk.net.ExtendedSocketOptions.TCP_KEEPIDLE/INTERVAL/COUNT`, NAT idle timeouts, application heartbeats), **file descriptors** (`ulimit -n`, `lsof`, leaks, `UnixOperatingSystemMXBean`), attacks on TCP (SYN cookies with BC SipHash, blind resets, SACK Panic).
4. **Buffers, Streams and Framing**: kernel buffers, flow-control window, back-pressure, stream stack and `flush`, partial reads, framing (delimiter, length prefix, maximum size), `ByteBuffer` heap/direct and flip/compact, zero-copy `FileChannel.transferTo` measured. The window is shown with Java and `netstat`, without a capture (user's choice). BC role (user's choice): `Streams.readFully`/`pipeAllLimited`/`readAllLimited`, `Pack` for big-endian integers, and DER length framing with `ASN1InputStream` and its limit.
5. **NIO**: `SocketChannel`, the `Selector` loop, `OP_WRITE` and partial writes, `AsynchronousSocketChannel`; also non-blocking connect, a framed server with water marks and deadlines, scatter/gather. BC role (user's choice): Argon2id (`Argon2BytesGenerator`) on the loop against a worker pool with `wakeup`. The kernel side is shown with `lsof` and the JDK source, without a system call trace (user's choice). Added at the user's request: a gathering/scattering diagram, a section on big-endian and little-endian (`sec:ch5-order`, with BC `Pack`), and a section comparing selectors with sockets on virtual threads (`sec:ch5-versus`: `VirtualFrameServer`, the same protocol and attack clients as `FrameServer`, pros and cons). Their performance is measured in chapter 7, not here.
6. **Client/Server and Pools**: server designs (iterative, thread per connection), **thread pools** (`ThreadPoolExecutor`, bounded queues, rejection policies, sizing; virtual threads and why they are not pooled), **connection pools** (borrow/return, validation, idle eviction, maximum lifetime, interplay with keep-alive and NAT), **buffer pools** (direct-buffer reuse, `BufferPoolMXBean`), graceful shutdown, a small request/response protocol. Every pool is built twice, blocking (`SyncServer`, `SyncPool`) and asynchronous (`EventLoop`, `AsyncServer`, `AsyncPool` with futures), at the user's request; also multiplexing on one connection, load shedding and Little's law. BC role (chosen by Claude, not yet confirmed by the user): the Ed25519ctx challenge login that makes opening a connection expensive. Pools of 1000 and more connections are left to chapter 7.
7. **Scalability**: C10K and beyond, virtual threads vs selectors measured, accept queue, ephemeral-port exhaustion, TIME_WAIT, descriptor limits, a load generator, latency percentiles. Written with seventeen short programs and twenty-one figures; also coordinated omission, the knee of the load curve, scaling event loops (Amdahl, `SO_REUSEPORT`), a TCP load balancer, autoscaling, pools of many server copies, and retries with jitter. BC role (chosen by Claude, not yet confirmed by the user): SipHash as the keyed hash of a consistent-hash ring. The charts are drawn from the recorded outputs, so a new run needs new figures and new numbers in the text. Never use up the real ephemeral ports in a test: `PortsUsedUp` binds 100 ports of its own, and clients close with `SO_LINGER` 0.
8. **Fairness** (added at the user's request, after Scalability): max-min fairness and Jain's index, a line per client (round robin), deficit round robin, weights against strict priority, a fair event loop, token bucket, slowing a client down through back-pressure, fair locks, what TCP shares (AIMD, simulated, with the congestion window and why add and divide), a fair server (per connection or per client), shuffle sharding, identity. Written with sixteen short programs and twenty-three figures. BC role (chosen by Claude, not yet confirmed by the user): KMAC for the stateless question of a client puzzle (RFC 8019). `FairQueue` is used by several programs.
9. **Debugging and Observing**: exceptions reproduced (refused, connect/read timeouts, reset, broken pipe, bind, unknown host), `jdk.includeInExceptions`, `netstat`/`lsof`/`nc`/`tcpdump`/`tshark` (macOS and Linux table; captures that need root are run by the user), a Java wiretap hexdump proxy (reused in chapter 11), a fault-injection proxy, JFR `jdk.SocketRead`/`jdk.SocketWrite`, `jcmd` thread dumps. Written with twenty-one short programs and thirty-one figures; Section 9.3.3 runs every command of its table against `LazyShop` (macOS, and Linux in a container, at the user's request); also what to retry, `Recv-Q`/`Send-Q` and `CLOSE_WAIT` as symptoms, one log line per connection, a complete case (`SickServer`, `Investigation`), log injection. The mistake in `WiretapDemo` (`writeInt` against `readUTF`) is on purpose. BC role (chosen by Claude, not yet confirmed by the user): `ASN1Dump` to print a DER message, and HPKE (RFC 9180) for a capture that only the investigator can read. Section 9.4.4 reads real captures (a healthy session, refused, no answer, lost packets, slow reader), recorded with `tcpdump` in a Linux container, because a capture on macOS needs root; the filters were tried with `tcpdump` and `tshark`, and `img/wireshark-filter.png` is a real Wireshark window (4.6.4, run in a container). Section 9.7 (`sec:ch9-dump`, at the user's request) reads a real `jcmd Thread.print` file line by line: `HungShop` (lock chain, deadlock, busy loop, idle thread, virtual thread) and `DumpReader`; all its excerpts come from one run, so a new run needs new excerpts, addresses and numbers. The appendix `app:tda` uses the same dumps; its answers of Claude Code are real sessions (bold type removed, lines broken again), its screenshots `img/tda-overview.png` and `img/tda-monitor.png` were made in a container, and its table of traps holds for TDA 3.2 only: check it again with a newer version. The appendix `app:jfr` separates hangs that end (`MoodyShop`, `HangReport`) from hangs that never end, which write no event (`HungShop` again, `Watchdog`, `Rescue`); its two bar figures are drawn from the recorded outputs, and `img/jmc-analysis.png` and `img/jmc-threads.png` show the same recording in JDK Mission Control 9.1.2, run in a container. Its section `sec:appjfr-claude` (at the user's request) connects Claude Code to a recording: `JfrServer`, a small MCP server that uses `HangReport`, was run with real sessions; the servers for Mission Control (`jmc-jev-mcp` 0.1.1 and the open proposal JMC-8617, openjdk/jmc pull request 727) are described from their documentation and marked as not tried. When JMC-8617 is released, try it and rewrite `sec:appjfr-claude`.
10. **Interoperability**: byte order, binary vs text encodings, charsets, versioning a wire format, Java talking to `nc` and to a Python peer, Java serialization dangers and `ObjectInputFilter`.
11. **Network Security with Bouncy Castle** (user's choices): traffic analysis with the wiretap (what encryption hides and what still leaks: endpoints, lengths, timing); socket hardening (timeouts, maximum frame size, slowloris, connection limits, BC DRBG); a hand-built secure channel (X25519 + ML-KEM-768 hybrid, HKDF, ChaCha20-Poly1305 or AES-GCM frames, counter nonces, length in the AAD, replay and truncation protection, key confirmation, pinned Ed25519/ML-DSA keys; JDK first, then BC); secure file transfer through it (chunked AEAD, final-chunk flag, SHA3-256 with BC); why it is still not TLS (reference to `\vthree{tls}`); the `Post-Quantum` subsection `sec:ch11-pq`.

Code: package `com.net.ch<N>`, loopback only, no external hosts.

## Scope and depth (user requirement)

- **Detailed, not introductory.** Every chapter is written in detail. Each subject (TCP, sockets, the JDK APIs) is studied from its primary specification (RFCs, standards, vendor documentation), not from summaries: the message formats down to the bytes, the state machine or handshake step by step, the options and extensions, the error cases, the security considerations and the known attacks. Show real traffic or real wire output (hex dumps, captured handshakes, headers, command and reply sequences) from programs that were run, and explain it field by field. Cite the exact RFC sections.
- **Implement it, do not only call it.** Where it helps understanding, build the protocol (or its core) by hand in Java next to the library version, and compare the two. Test against the official test vectors or a reference implementation (OpenSSL, GnuPG, OpenSSH, curl, a real server) where possible.
- **Focus on security with Bouncy Castle.** Use Bouncy Castle where the JDK has no support or where it adds something (SipHash, DRBGs, ML-KEM, ML-DSA, SHA-3 utilities), mostly from `bcprov` (with `bcutil` and `bctls` for the provider check). Show the JDK way first. Say which module and version each example needs, and say plainly where Bouncy Castle has no support.
- **Security first in every chapter.** Threat model, what the mechanism protects and what it does not, secure defaults, deprecated options (mark them), common misconfigurations and known attacks.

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
- **Visual explanation is an important part of this book** (user requirement). Plan the diagrams of a chapter together with its text, not afterwards. Draw every protocol (the message layout byte by byte, and a sequence diagram of a whole session), every state machine or life cycle, the designs that are compared (side by side), and everything that happens over time (who waits, timeouts, overlapping calls, shutdown). Chapter 6 is the model, with sixteen figures.
- **Simple code, well explained** (user requirement). Prefer several short programs to one long one: about 60 lines each, one idea per program, no clever tricks, and no feature that the text does not need. After a listing, explain how it works in a few short steps, in the order in which the program runs. If an existing class of the book does the job, use it.
- **Simple text** (user requirement). Say first what the reader will see and why it matters, then the details. Short sentences, common words, one new idea at a time, and an everyday comparison where it helps. Explain with a picture first, then with words, then with code. Keep the exact facts and numbers: simple does not mean less precise. Chapter 7 is the model.
- **Diagrams** are in TikZ. Take bytes and message orders from a real run, introduce each figure in the text before it, and render each page with a figure and look at it: no label may touch a line or another label. The `fit` library is not loaded.
- **Facts**: check versions, RFC numbers and sizes against the primary source or by running code. Prefer current standards, and mark what is deprecated.
- **Post-quantum**: only chapter 11 gets a `Post-Quantum ...` subsection (`sec:ch11-pq`), before "Choosing", as in volume 1. Background lives in volume 1 (Overview chapter); refer to it instead of repeating it.
- **Chapter endings**, in this order: Choosing, Summary, Further Reading, then Books, Videos, Online Courses (and Practice if useful). Check every link; never invent a title, author or URL; say which links could not be checked. Videos and courses are not yet in chapter 1.
- The reference PDF of volume 1 is copyrighted and ignored by git. Summarise sources in your own words. Do not name a reference book in chapters; the Introduction credits sources.

## Gotchas

- Chapters are loaded with `\import`, so paths in `\inputminted` are relative to the chapter folder.
- Never commit local comments that switch chapters off in `main.tex`.
- Do not name a TikZ style `in`, `cap` or `step`.
- Cover text with `\coverspaced` must be plain letters and spaces.
- Shell heredocs: end them with a bare `EOF` on its own line (a stray `\EOF` swallows the rest of the script).

## Git

Remote: `origin` (public GitHub repository `bytemania/java-network-programming-notes`), branch `main`. Commit or push only when asked.
