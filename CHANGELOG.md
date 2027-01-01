# Changelog

Every commit adds one entry here, newest first: a heading with the subject of the commit, and what changed for the reader, in a few words. Several commits of one day share a date. The notes of each release are taken from this file.

## 2027-01-01

### Follow the new SSH chapter of volume 3

- Volume 3 now has a chapter on SSH, before SFTP. The references to SSH point to it, and the numbers of SFTP and the cloud chapters are one higher.

## 2026-12-31

### Link to the code of the programs in the Introduction

- The Introduction and the README now say where the programs of the notes are, and how they are arranged.

### Give two-digit numbers room in the table of contents

- In the PDF, the numbers of chapters 10-12 and of sections such as 10.10 no longer touch their titles.

### Publish the book as PDF, EPUB and MOBI, and start this changelog

- GitHub builds the book on each push to `main` and publishes the three files as a release. The version is the date and the build number, such as `2026-12-31b122`.
- New e-book versions with the same numbers, links, drawings and coloured code as the PDF: `build-ebooks.sh` and the folder `ebook/`.
- Every commit needs an entry in this file. A git hook and a check on GitHub look for it.

### Apply the audit of the appendices and repair the servers (`90313d4`)

- Appendices A and B rewritten in the voice of the later chapters. All tools that the examples need are listed.
- New program `ThreeReads`: a read that ends with a timeout leaves no read event in a Flight Recorder file. Recordings are now cleaned of all command lines.
- The HTTP servers, `FrameServer`, `VirtualFrameServer`, `SyncServer` and `AsyncServer` survive a lack of file descriptors.

### Apply the audit of chapters 10-12 and repair eleven programs (`26caa66`)

- Chapter 11: `Download`, `FileDesk`, `Outbox`, `Journal`, `JournalDesk`, `Breaker` and `Storm` handle resets, damaged files and late failures.
- Chapter 12: `GuardedServer` keeps its listener, and `FileReceiver` refuses empty pieces and wrong sizes.
- Chapter 10: strict UTF-8 in `Fields`, and a complete description of the text protocol.

### Apply the audit of chapters 7-9 and repair eight programs (`fc9704d`)

- Servers survive clients that reset at once. `Balancer` and `FaultProxy` close both sides when one breaks.
- Chapter 12 gets `Places`, a limit of connections for each client.

### Apply the audit of chapters 4-6 and restore the paragraph spacing (`1be70b6`)

- The space between paragraphs is back after long listings.
- `AsyncServer` limits its connections, and `FrameServer` no longer cuts off fast clients. New measurements in `ZeroCopy`.

### Apply the editorial audit, change the licence and tidy the front matter (`74eb397`)

- The licence changes from MIT to CC BY-NC 4.0.
- Corrections in the Introduction, chapters 1-3 and the Conclusion.
- The lists of figures, tables and listings are gone. Empty pages stay only where the next section needs them.

### Bring six listings in line with the tested code (`f46a8bf`)

- `Journal`, `JournalDesk`, `FileDesk`, `RetryBudget`, `Fields` and `BufferPoolDemo`.

### Write chapter 12, Network Security with Bouncy Castle, and the conclusion (`0f49ba4`)

- A secure channel built step by step, attacked, and compared with TLS. All twelve chapters are now written.

## 2026-12-30

### Write chapter 11, Reliable Requests, and move security to chapter 12 (`1250be0`)

- Request numbers, a journal, an outbox, deadlines, retry budgets and a resumable download.

### Write chapter 10, Network Interoperability (`db2662b`)

- Numbers, character sets, text and binary protocols, a Python peer, Protocol Buffers and signed orders.

### Write chapter 9, Debugging and Observing Network Programs, and two appendices (`c9105a4`)

- Common failures, captures, thread dumps, a wiretap and a fault proxy.
- Appendix C reads thread dumps with TDA and Claude Code. Appendix D finds hangs with Flight Recorder.

## 2026-12-28

### Write chapter 8, Fairness, and fix weak points in the listings of chapters 7 and 8 (`556c5ef`)

- Debugging, interoperability and security move to later chapters.

### Write chapter 7, Network Scalability (`eec9fda`)

- 10,000 connections, percentiles, threads and event loops compared, load balancing and autoscaling.

### Write chapter 6, Client/Server Development and Pools (`84fc7de`)

- Thread, connection and buffer pools, each blocking and asynchronous.

## 2026-12-26

### Write chapter 5, NIO Support for Networking, and an HTTP server appendix (`8575b94`)

- Channels, selectors and a framed server. Appendix B builds a small HTTP/1.1 server twice.

## 2026-12-24

### Write chapter 4, Buffers, Streams and Framing (`efb8585`)

- Kernel buffers, back-pressure, framing, `ByteBuffer` and zero-copy.

## 2026-12-23

### Chapter 3: heartbeat client and server, and a SYN cookie sequence diagram (`6e828b4`)

- `HeartbeatServer` and `HeartbeatClient` with three runs, and a figure of a SYN flood.

## 2026-12-22

### Split: this repository becomes volume 2, Java Network Programming (`76c66b3`)

- The ten foundation chapters stay here. The protocol chapters move to volume 3.

### Write chapter 3, TCP Sockets in Depth (`3c62c6a`)

- The TCP header, the handshake, the states, socket options, keep-alive, file descriptors and attacks on TCP.

### Write chapter 2, Network Addressing (`6707ddc`)

- IPv4 and IPv6, name resolution and its cache, ports, NAT and server-side request forgery.

### Write chapter 1, Getting Started with Network Programming (`aacb819`)

- Layers, the socket abstraction, the first echo server, and the setup appendix.

## 2026-12-21

### CLAUDE.md: the repository is now public (`5228f3d`)

- A note for writing with Claude Code.

### Switch to book class and lay out 25 empty chapters in 7 parts (`ef71c30`)

- Chapters, appendices with their own page numbers, and an outline.

### Add prototype of Java Network Protocols study notes (volume 2) (`0501c29`)

- The structure, copied from the Java Security notes, with one example chapter.
