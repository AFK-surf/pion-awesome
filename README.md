# Awesome Pion [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of resources, libraries, UI frameworks, applications, and tooling for the [Pion](https://github.com/AFK-surf/pion) programming language.

[Pion](https://github.com/AFK-surf/pion) is an agent-friendly, zero-LLVM, natively multithreaded systems programming language with bit-for-bit self-hosting, biased reference counting, a `<64 KB` C11 runtime, a global content-addressed build cache, Wasm32 output, and built-in Aeneas-style Lean 4 formal verification (`#verify`).

## Contents

- [Core Language & Compiler](#core-language--compiler)
- [Documentation & Specifications](#documentation--specifications)
- [UI Frameworks & Component Libraries](#ui-frameworks--component-libraries)
- [Applications & Real-World Software](#applications--real-world-software)
- [Editor Support & Tooling](#editor-support--tooling)
- [Formal Verification & Benchmarks](#formal-verification--benchmarks)
- [Examples](#examples)
- [Official Package Ecosystem](#official-package-ecosystem)
- [Quick Start](#quick-start)
- [Contributing](#contributing)

## Core Language & Compiler

- [pion](https://github.com/AFK-surf/pion) - Self-hosting Pion compiler (`pionc`), embedded QBE/PIR backend, `<64 KB` C11 runtime, global CAS, biased reference counting, `World` capabilities, built-in profiler, and Lean 4 `#verify` extractor.
- [pion Releases](https://github.com/AFK-surf/pion/releases) - Official prebuilt toolchains and release artifacts.
- [pion-packages](https://github.com/AFK-surf/pion-packages) - Official pure-Pion standard package repository and git-index registry (`pionc search` / `pionc add`).

## Documentation & Specifications

- [Language & Compiler Specification (`SPEC.md`)](https://github.com/AFK-surf/pion/blob/main/SPEC.md) - Authoritative grammar, type system, runtime ABI, agent JSON protocols, CAS/`pion.toml` contract, and Lean 4 extraction specification.
- [Best Practices (`BEST_PRACTICES.md`)](https://github.com/AFK-surf/pion/blob/main/BEST_PRACTICES.md) - Engineering guidelines for `#render_thread`, `World` capabilities, zero-allocation hot paths, `#verify` formal verification, and profiling loops.
- [Compiler Diagnostics (`docs/diagnostics.md`)](https://github.com/AFK-surf/pion/blob/main/docs/diagnostics.md) - Structured JSON diagnostic codes, fix-its, and machine-applicable span edits.
- [CLI & Documentation Guide (`docs/pionc-docs.md`)](https://github.com/AFK-surf/pion/blob/main/docs/pionc-docs.md) - Reference for `pionc` commands (`check`, `test`, `query`, `doc`, `fmt`, `bench`, `run --profile`, `search`, `add`, `extract-lean`).
- [CI Template & Policy (`docs/ci-template.md`)](https://github.com/AFK-surf/pion/blob/main/docs/ci-template.md) - Single-job 3-minute CI workflow template and caching discipline for Pion repositories.

## UI Frameworks & Component Libraries

- [Invar](https://github.com/AFK-surf/invar) - Pure-Pion fine-grained Signals and retained-mode cross-platform GPU UI framework supporting macOS/iOS (Metal), Linux (EGL/GLES3 + GTK4), Windows (Direct3D 11), Android (GLES3), and Web (Wasm32 + WebGL2), with Pion-JSX, Apple Liquid Glass (`packages/lg`), headless `ui::Tester`, native offscreen GPU `film`, and the `invar` CLI.
- [Invar Arc](https://github.com/AFK-surf/invar-arc) - Motion-rich pure-Pion UI component library for Invar implementing 259 components across 7 categories (Actions, Inputs, Disclosure, Feedback, Data & Charts, Text, Special/AI/3D/Shaders) with 888 unit tests and an AI-native catalog.

## Applications & Real-World Software

- [Farview](https://github.com/AFK-surf/farview) - Pure-Pion remote-rendering browser engine combining a V8 + `curl-impersonate` host, portable core, and native Invar UI client.
- [monoid / still.fail](https://github.com/AFK-surf/monoid) - Team coding-agent platform ([still.fail](https://still.fail)) featuring a cross-platform Pion + Invar client (`pion/app`), terminal UI (`pion/tui`), Station runtime (`pion/station`), and sandboxed Wasm VM.
- [PinShot](https://github.com/AFK-surf/pinshot) - Fast PixPin-style screenshot, annotation, screen pinning, offline OCR/translation, and up to 120fps screen recording app for Windows and macOS built in Pion + Invar ([download](https://pin-shot.pages.dev)).
- [ScreenReplay](https://github.com/AFK-surf/screenreplay) - Always-on hardware-encoded background screen recorder and instant replay viewer for Windows 11 and macOS with a native Pion + Invar replay viewer ([website](https://screenreplay.pages.dev)).
- [Shelf](https://shelf.monoid.build) - Native software store and sandboxed WebAssembly mini-app runner built in pure Pion.

## Editor Support & Tooling

- [pion-textmate](https://github.com/AFK-surf/pion-textmate) - TextMate grammar (`source.pion`) for Pion syntax highlighting in editors and GitHub Linguist.

## Formal Verification & Benchmarks

- [PionLean (`lean/`)](https://github.com/AFK-surf/pion/tree/main/lean) - Lean 4 verification runtime and proofs for `#verify`-annotated Pion modules extracted via `pionc extract-lean`.
- [QBE Translation Validator (`tools/qbe_tv`)](https://github.com/AFK-surf/pion/tree/main/tools/qbe_tv) - Translation validation tooling for verifying compiler backend lowering correctness.
- [Agent Eval Benchmarks (`benchmarks/agent_eval`)](https://github.com/AFK-surf/pion/tree/main/benchmarks/agent_eval) - Benchmark suite evaluating structured JSON diagnostics and machine-applicable fix-its for AI coding agents.

## Examples

- [Official Examples (`examples/`)](https://github.com/AFK-surf/pion/tree/main/examples) - End-to-end pure-Pion reference programs including `http_event_server`, `http_kv_service`, `http_loopback`, `https_server`, `pion_station`, `sqlite_indexer`, `text_stats`, and `wasm_plugin`.

## Official Package Ecosystem

<!-- BEGIN:PION-PACKAGES -->
<!-- Generated by scripts/sync_packages.py from AFK-surf/pion-packages catalog.json (117 packages). Do not edit by hand. -->

All **117** official packages in [`AFK-surf/pion-packages`](https://github.com/AFK-surf/pion-packages) (pure Pion portable paths, `World`-free, and Wasm32-compatible unless noted; packages with optional hardware SIMD kernels ship a portable Pion fallback). Search with `pionc search <query>` and install with `pionc add <name>`.

### Data Formats & Serialization (15)

- [`asn1`](https://github.com/AFK-surf/pion-packages/tree/main/packages/asn1) - Strict X.690 DER, PEM, X.509 v1/v3 certificates, hostname checks and PKCS#8 key encoding.
- [`avro`](https://github.com/AFK-surf/pion-packages/tree/main/packages/avro) - Apache Avro 1.11 schemas, canonical form + Rabin fingerprint, binary/JSON codec and object container files.
- [`bson`](https://github.com/AFK-surf/pion-packages/tree/main/packages/bson) - BSON 1.1 codec with ObjectId, Decimal128 and MongoDB Extended JSON v2.
- [`cbor`](https://github.com/AFK-surf/pion-packages/tree/main/packages/cbor) - RFC 8949 CBOR codec with deterministic/CTAP2 canonical encoding, float16 and diagnostic notation.
- [`csv`](https://github.com/AFK-surf/pion-packages/tree/main/packages/csv) - Streaming RFC 4180 CSV reader/writer with flexible dialects and DoS limits.
- [`encoding`](https://github.com/AFK-surf/pion-packages/tree/main/packages/encoding) - WHATWG Encoding Standard codec (all 40 encodings: UTF-8/16, GB18030, Shift_JIS, Big5, EUC-KR, streaming).
- [`hcl`](https://github.com/AFK-surf/pion-packages/tree/main/packages/hcl) - HashiCorp HCL2 parser, evaluator with built-in functions and hclwrite-style formatter.
- [`json`](https://github.com/AFK-surf/pion-packages/tree/main/packages/json) - Strict RFC 8259 JSON parser with lossless numbers, JSON Pointer and RFC 8785 canonical output.
- [`json5`](https://github.com/AFK-surf/pion-packages/tree/main/packages/json5) - JSON5, JSONC and strict JSON parse/serialize with JSON Pointer and JSON Patch.
- [`kdl`](https://github.com/AFK-surf/pion-packages/tree/main/packages/kdl) - KDL v2.0 (and v1 compat) document parser and canonical/compact serializer.
- [`msgpack`](https://github.com/AFK-surf/pion-packages/tree/main/packages/msgpack) - MessagePack codec with timestamp ext, canonical encoding and streaming decode.
- [`protobuf`](https://github.com/AFK-surf/pion-packages/tree/main/packages/protobuf) - Protocol Buffers wire codec, .proto schema parser and dynamic messages with JSON mapping.
- [`toml`](https://github.com/AFK-surf/pion-packages/tree/main/packages/toml) - TOML v1.0.0 parser and order-preserving serializer with toml-test JSON encoding.
- [`xml`](https://github.com/AFK-surf/pion-packages/tree/main/packages/xml) - XML 1.0 + Namespaces streaming pull parser, read-only DOM and strict writer (XXE-safe).
- [`yaml`](https://github.com/AFK-surf/pion-packages/tree/main/packages/yaml) - YAML 1.2 Core Schema multi-document parser, anchors/merge keys, emitter and JSON output.

### Compression & Archive (7)

- [`brotli`](https://github.com/AFK-surf/pion-packages/tree/main/packages/brotli) - RFC 7932 Brotli decompressor with static dictionary and decompression-bomb limits.
- [`bzip2`](https://github.com/AFK-surf/pion-packages/tree/main/packages/bzip2) - Pure-Pion bzip2 (BZh1-BZh9) compressor and decompressor with libbz2-rs-sys parity and output limits.
- [`flate`](https://github.com/AFK-surf/pion-packages/tree/main/packages/flate) - DEFLATE, zlib and gzip compress/decompress with CRC-32/Adler-32 and zip-bomb limits.
- [`preflate`](https://github.com/AFK-surf/pion-packages/tree/main/packages/preflate) - Bit-exact RFC 1951 DEFLATE stream analyzer and reconstructor with compact PF corrections and bomb limits.
- [`tar`](https://github.com/AFK-surf/pion-packages/tree/main/packages/tar) - USTAR/PAX/GNU tar streaming reader/writer with sparse files and path-traversal guards.
- [`zip`](https://github.com/AFK-surf/pion-packages/tree/main/packages/zip) - ZIP read/write (store/deflate) with ZIP64, data descriptors and SFX offsets.
- [`zstd`](https://github.com/AFK-surf/pion-packages/tree/main/packages/zstd) - RFC 8878 Zstandard decompressor, compressor and xxHash64 with strict Zip Bomb DoS limits.

### Cryptography & Authentication (12)

- [`base64`](https://github.com/AFK-surf/pion-packages/tree/main/packages/base64) - RFC 4648 Base64, Base64URL, Base32, Base32hex and hex codecs with strict decoding.
- [`crypto`](https://github.com/AFK-surf/pion-packages/tree/main/packages/crypto) - SHA-1/2, BLAKE2s/2b/3, HMAC/HKDF, PBKDF2, scrypt, AES-GCM, XChaCha20-Poly1305, NaCl, Ed/X25519, P-256/384, RSA.
- [`crypto_accel`](https://github.com/AFK-surf/pion-packages/tree/main/packages/crypto_accel) - AES-NI/PCLMUL and ARM AES/PMULL AES-GCM with a portable Pion fallback.
- [`jwt`](https://github.com/AFK-surf/pion-packages/tree/main/packages/jwt) - JWS/JWT/JWK with HS256/384/512, strict claim validation and alg:none rejection.
- [`mldsa87`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mldsa87) - FIPS 204 ML-DSA-87 key generation, deterministic and hedged signing, and strict verification.
- [`mlkem1024`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mlkem1024) - FIPS 203 ML-KEM-1024 key encapsulation with constant-time implicit rejection.
- [`mlkem768`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mlkem768) - FIPS 203 ML-KEM-768 key encapsulation and X25519MLKEM768 hybrid key agreement.
- [`mlkem_core`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mlkem_core) - Shared FIPS 203 ML-KEM-768 and ML-KEM-1024 arithmetic and key encapsulation core.
- [`noise`](https://github.com/AFK-surf/pion-packages/tree/main/packages/noise) - Sans-IO Noise IK, IKpsk2 and hybrid post-quantum IKhfs+psk2 (X25519 + ML-KEM-768), ChaChaPoly, BLAKE2s.
- [`sha3`](https://github.com/AFK-surf/pion-packages/tree/main/packages/sha3) - FIPS 202 SHA3-224/256/384/512, SHAKE128/256 XOFs and the Keccak-f[1600] permutation.
- [`ssh`](https://github.com/AFK-surf/pion-packages/tree/main/packages/ssh) - OpenSSH wire format, keys, fingerprints, certificates, SSHSIG and authorized_keys.
- [`uuid`](https://github.com/AFK-surf/pion-packages/tree/main/packages/uuid) - RFC 9562 UUID v1-v8 and ULID generation/parsing as zero-allocation 128-bit values.

### Web, Networking & Protocols (28)

- [`cookie`](https://github.com/AFK-surf/pion-packages/tree/main/packages/cookie) - RFC 6265bis HTTP cookie parser/jar, CHIPS partitioned cookies & embedded Mozilla Public Suffix List.
- [`csp`](https://github.com/AFK-surf/pion-packages/tree/main/packages/csp) - W3C CSP Level 3 policy parsing/enforcement and WHATWG Fetch CORS checks.
- [`disco`](https://github.com/AFK-surf/pion-packages/tree/main/packages/disco) - Sans-IO Tailscale Disco envelope/message codec and verified NAT-traversal path selection.
- [`dns`](https://github.com/AFK-surf/pion-packages/tree/main/packages/dns) - Sans-IO DNS wire codec with name compression and 18 structured record types.
- [`email`](https://github.com/AFK-surf/pion-packages/tree/main/packages/email) - RFC 5322 email headers, MIME tree build/extract, DKIM sign/verify and mbox.
- [`http1`](https://github.com/AFK-surf/pion-packages/tree/main/packages/http1) - Sans-IO HTTP/1.1 request/response parser and encoder with chunked coding and smuggling guards.
- [`http2`](https://github.com/AFK-surf/pion-packages/tree/main/packages/http2) - Sans-IO HTTP/2 frame codec, HPACK compression and stream/flow-control state machine.
- [`http3`](https://github.com/AFK-surf/pion-packages/tree/main/packages/http3) - Sans-IO HTTP/3 client, static QPACK, Extended CONNECT and RFC 9297 Capsule core (RFC 9114/9204/9220/9297).
- [`http_cache`](https://github.com/AFK-surf/pion-packages/tree/main/packages/http_cache) - RFC 9111 HTTP cache policy engine, conditional requests and bounded LRU store.
- [`huffman`](https://github.com/AFK-surf/pion-packages/tree/main/packages/huffman) - RFC 7541 static Huffman codec (#verify pure static table, 0 externals) shared by http2 and http3.
- [`idna`](https://github.com/AFK-surf/pion-packages/tree/main/packages/idna) - Unicode 16.0 UTS #46 / IDNA2008 / Punycode & UTS #39 confusable / omnibox anti-spoofing.
- [`masque`](https://github.com/AFK-surf/pion-packages/tree/main/packages/masque) - Sans-IO RFC 9297/9298/9484 HTTP Datagrams, CONNECT-UDP and CONNECT-IP codecs.
- [`mime`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mime) - MIME types, Content-Disposition, Accept negotiation, multipart and quoted-printable codecs.
- [`mqtt`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mqtt) - Sans-IO MQTT 3.1.1/5.0 packet codec, streaming decoder and topic matching.
- [`netaddr`](https://github.com/AFK-surf/pion-packages/tree/main/packages/netaddr) - IPv4/IPv6 addresses, normalized CIDR, numeric endpoints and longest-prefix routing.
- [`netstack`](https://github.com/AFK-surf/pion-packages/tree/main/packages/netstack) - Sans-IO IPv4/IPv6 TCP and UDP stack for transparent capture and virtual endpoints.
- [`proxy`](https://github.com/AFK-surf/pion-packages/tree/main/packages/proxy) - Sans-IO SOCKS5 and HTTP CONNECT/forward proxy codecs with proxy URL parsing.
- [`quic`](https://github.com/AFK-surf/pion-packages/tree/main/packages/quic) - Sans-IO QUIC v1 client: packet protection, streams, DATAGRAM, loss recovery, NewReno (RFC 9000/9001/9002/9221).
- [`resp`](https://github.com/AFK-surf/pion-packages/tree/main/packages/resp) - Sans-IO Redis RESP2/RESP3 codec, streaming decoder, pipelines and cluster slot hashing.
- [`rtp`](https://github.com/AFK-surf/pion-packages/tree/main/packages/rtp) - RTP/RTCP, header extensions, feedback and SRTP/SRTCP (AES-CM, AES-GCM) for WebRTC.
- [`sdp`](https://github.com/AFK-surf/pion-packages/tree/main/packages/sdp) - WebRTC SDP/JSEP parser and lossless serializer with BUNDLE, ICE and simulcast.
- [`sse`](https://github.com/AFK-surf/pion-packages/tree/main/packages/sse) - WHATWG Server-Sent Events (EventSource) streaming parser and encoder.
- [`structured_fields`](https://github.com/AFK-surf/pion-packages/tree/main/packages/structured_fields) - RFC 9651 (ex-8941) HTTP Structured Field Values parser, serializer & browser header helpers.
- [`stun`](https://github.com/AFK-surf/pion-packages/tree/main/packages/stun) - RFC 8489 STUN codec with integrity/fingerprint and Sans-IO ICE state machine.
- [`tls13`](https://github.com/AFK-surf/pion-packages/tree/main/packages/tls13) - Sans-IO TLS 1.3 client for TCP records (RFC 8446) and QUIC v1 CRYPTO streams (RFC 9001).
- [`url`](https://github.com/AFK-surf/pion-packages/tree/main/packages/url) - WHATWG URL parser with IDNA/Punycode, IPv4/IPv6, percent-encoding, query params and data: URIs.
- [`websocket`](https://github.com/AFK-surf/pion-packages/tree/main/packages/websocket) - Sans-IO RFC 6455 WebSocket handshake, frame codec, fragmentation and close handling.
- [`wireguard`](https://github.com/AFK-surf/pion-packages/tree/main/packages/wireguard) - Sans-IO WireGuard: optional hybrid post-quantum handshake, cookies, in-place transport, timers, AllowedIPs.

### Markup, Documents & Text Layout (15)

- [`css`](https://github.com/AFK-surf/pion-packages/tree/main/packages/css) - CSS Syntax 3 tokenizer/parser, Selectors 4 specificity, Media Queries 4 and CSS Color 4.
- [`highlight`](https://github.com/AFK-surf/pion-packages/tree/main/packages/highlight) - Incremental line-state syntax highlighter for 24 languages with HTML output.
- [`html`](https://github.com/AFK-surf/pion-packages/tree/main/packages/html) - WHATWG HTML5 parser, CSS selector queries, XSS sanitizer and srcset/picture selection.
- [`hyphenation`](https://github.com/AFK-surf/pion-packages/tree/main/packages/hyphenation) - Knuth-Liang hyphenation engine with en-US patterns and pluggable TeX dictionaries.
- [`ical`](https://github.com/AFK-surf/pion-packages/tree/main/packages/ical) - RFC 5545 iCalendar/iTIP parser and serializer with VTIMEZONE and RRULE expansion.
- [`markdown`](https://github.com/AFK-surf/pion-packages/tree/main/packages/markdown) - CommonMark + GFM Markdown parser and HTML renderer with AST and plain-text preview.
- [`mermaid`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mermaid) - Mermaid flowchart/sequence/state/class/ER parser, layout and themed SVG renderer with UML/ER markers.
- [`pdf`](https://github.com/AFK-surf/pion-packages/tree/main/packages/pdf) - PDF 1.4 document builder and structural validator with fonts, vector drawing and images.
- [`svg`](https://github.com/AFK-surf/pion-packages/tree/main/packages/svg) - SVG path parsing, transforms, exact geometry, DOM, shape-to-path and SVGO-style optimizer.
- [`template`](https://github.com/AFK-surf/pion-packages/tree/main/packages/template) - Jinja2/MiniJinja-compatible template engine with inheritance, macros and auto-escaping.
- [`texmath`](https://github.com/AFK-surf/pion-packages/tree/main/packages/texmath) - TeX math parser, KaTeX-compatible MathML serializer and box layout IR.
- [`unicode_bidi`](https://github.com/AFK-surf/pion-packages/tree/main/packages/unicode_bidi) - Unicode 16 UAX #9 bidirectional algorithm: levels, reordering and mirroring.
- [`unicode_linebreak`](https://github.com/AFK-surf/pion-packages/tree/main/packages/unicode_linebreak) - Unicode 16.0 UAX #14 line breaking with O(n) LineBreakIter and backward-anchored cursor.
- [`unicode_segment`](https://github.com/AFK-surf/pion-packages/tree/main/packages/unicode_segment) - Unicode 16.0 UAX #29 extended grapheme, word and sentence segmentation with O(n) cursors.
- [`webvtt`](https://github.com/AFK-surf/pion-packages/tree/main/packages/webvtt) - W3C WebVTT subtitle parser, cue rich-text payloads and timeline queries.

### Media, Graphics, Fonts & GPU (15)

- [`css_color`](https://github.com/AFK-surf/pion-packages/tree/main/packages/css_color) - W3C CSS Color 4 & 5 parser, 15 spaces (oklch/display-p3), color-mix(), relative from & gamut mapping.
- [`dash`](https://github.com/AFK-surf/pion-packages/tree/main/packages/dash) - ISO/IEC 23009-1 MPEG-DASH (.mpd) manifest parser, BaseURL/SegmentTemplate expander, ABR selector & serializer.
- [`exif`](https://github.com/AFK-surf/pion-packages/tree/main/packages/exif) - TIFF/EXIF 2.32 metadata and orientation parser for JPEG, WebP, PNG and raw TIFF.
- [`gif`](https://github.com/AFK-surf/pion-packages/tree/main/packages/gif) - GIF87a/GIF89a animated image decoder with LZW, disposal, transparency and loop count.
- [`glsl`](https://github.com/AFK-surf/pion-packages/tree/main/packages/glsl) - GLSL ES 1.00/3.00 lexer, validator, reflection and OpenGL 4.10 Core translator.
- [`hls`](https://github.com/AFK-surf/pion-packages/tree/main/packages/hls) - RFC 8216 / 8216bis LL-HLS (.m3u8) Master/Media playlist parser, validator, ABR selector and serializer.
- [`icc`](https://github.com/AFK-surf/pion-packages/tree/main/packages/icc) - ICC v2/v4 color profile parser, JPEG/WebP profile extraction and ICC to sRGB transforms.
- [`lepton`](https://github.com/AFK-surf/pion-packages/tree/main/packages/lepton) - Lossless JPEG recompression for 8-bit sequential (SOF0/SOF1) and progressive (SOF2) with exact restoration.
- [`mp4`](https://github.com/AFK-surf/pion-packages/tree/main/packages/mp4) - ISO BMFF / MP4 / fMP4 zero-copy demuxer with MSE segment parsing and codec strings.
- [`opentype`](https://github.com/AFK-surf/pion-packages/tree/main/packages/opentype) - OpenType/TrueType (SFNT + TTC) binary font parser: cmap, hmtx/vmtx, kern, fvar/avar & glyf outlines.
- [`qrcode`](https://github.com/AFK-surf/pion-packages/tree/main/packages/qrcode) - ISO/IEC 18004 QR code encoder, Reed-Solomon decoder and SVG/RGBA/PGM/ASCII renderers.
- [`webm`](https://github.com/AFK-surf/pion-packages/tree/main/packages/webm) - EBML/Matroska/WebM zero-copy demuxer with lacing, cues and MSE byte stream support.
- [`webp`](https://github.com/AFK-surf/pion-packages/tree/main/packages/webp) - WebP static image codec: VP8L lossless encode/decode, VP8 lossy and VP8X alpha.
- [`wgsl`](https://github.com/AFK-surf/pion-packages/tree/main/packages/wgsl) - WGSL frontend (parse, validate, reflect) and WGSL to MSL/GLSL transpiler.
- [`woff2`](https://github.com/AFK-surf/pion-packages/tree/main/packages/woff2) - WOFF 2.0 and WOFF 1.0 web font decoders to TrueType/OpenType SFNT.

### Query, Regex, Scripting & Expressions (13)

- [`cel`](https://github.com/AFK-surf/pion-packages/tree/main/packages/cel) - Google Common Expression Language: parser, macros, type checker and compiled program evaluator.
- [`fts`](https://github.com/AFK-surf/pion-packages/tree/main/packages/fts) - Multilingual code-aware full-text search with CJK bigrams and FTS5-compatible BM25 ranking.
- [`glob`](https://github.com/AFK-surf/pion-packages/tree/main/packages/glob) - Glob patterns, multi-pattern GlobSet DFA and full .gitignore semantics.
- [`graphql`](https://github.com/AFK-surf/pion-packages/tree/main/packages/graphql) - GraphQL lexer, AST parser (queries + SDL), formatter, minifier and validation rules.
- [`jq`](https://github.com/AFK-surf/pion-packages/tree/main/packages/jq) - jq 1.7 / gojq JSON query and transformation language engine.
- [`jsonpath`](https://github.com/AFK-surf/pion-packages/tree/main/packages/jsonpath) - RFC 9535 JSONPath with JSON Pointer, JSON Patch and JSON Merge Patch.
- [`jsonschema`](https://github.com/AFK-surf/pion-packages/tree/main/packages/jsonschema) - JSON Schema 2020-12/2019-09/07/04 compiler and validator with format checks.
- [`lua`](https://github.com/AFK-surf/pion-packages/tree/main/packages/lua) - Lua 5.4 bytecode compiler and sandboxed register VM with GC and resource limits.
- [`promql`](https://github.com/AFK-surf/pion-packages/tree/main/packages/promql) - Prometheus PromQL parser, formatter and in-memory instant/range evaluator.
- [`regex`](https://github.com/AFK-surf/pion-packages/tree/main/packages/regex) - Linear-time regex engine (RE2/Rust syntax) with Unicode, captures and RegexSet.
- [`sql`](https://github.com/AFK-surf/pion-packages/tree/main/packages/sql) - SQLite/PostgreSQL SQL lexer, AST parser, canonical formatter and static analyzer.
- [`wasm`](https://github.com/AFK-surf/pion-packages/tree/main/packages/wasm) - WebAssembly 1.0/2.0 binary decoder, streaming parser, validator and WAT disassembler.
- [`xpath`](https://github.com/AFK-surf/pion-packages/tree/main/packages/xpath) - W3C XPath 1.0 query engine with all axes and core functions over xml documents.

### Core Algorithms, Time, Versions & Tooling (12)

- [`bigint`](https://github.com/AFK-surf/pion-packages/tree/main/packages/bigint) - Arbitrary-precision signed integers (Knuth Alg D, bitwise, gcd, pow, radix 2..36, BigIntBuf).
- [`cli`](https://github.com/AFK-surf/pion-packages/tree/main/packages/cli) - Declarative clap-style CLI args and subcommand parser with env fallback, help and completions.
- [`crdt`](https://github.com/AFK-surf/pion-packages/tree/main/packages/crdt) - Yjs/YATA CRDT engine (YText, YArray, YMap) with Yjs Update v1 wire compatibility.
- [`cron`](https://github.com/AFK-surf/pion-packages/tree/main/packages/cron) - Cron expression parser and calendar scheduler with Quartz L/W/# extensions and macros.
- [`decimal`](https://github.com/AFK-surf/pion-packages/tree/main/packages/decimal) - 128-bit exact decimal arithmetic with 7 rounding modes, rust_decimal compatible serialization.
- [`diff`](https://github.com/AFK-surf/pion-packages/tree/main/packages/diff) - Myers/Histogram line diff, unified patch create/parse/apply and three-way merge.
- [`effect`](https://github.com/AFK-surf/pion-packages/tree/main/packages/effect) - Deterministic structured-concurrency runtime: fibers, scopes, queues, semaphores, virtual clock.
- [`git`](https://github.com/AFK-surf/pion-packages/tree/main/packages/git) - Git plumbing: SHA-1/SHA-256 objects, trees, commits, packfiles, index and ref handling.
- [`graph`](https://github.com/AFK-surf/pion-packages/tree/main/packages/graph) - Directed/undirected/CSR graphs with traversal, SCC, dominators, shortest paths and flows.
- [`openapi`](https://github.com/AFK-surf/pion-packages/tree/main/packages/openapi) - OpenAPI 3.0/3.1 JSON+YAML loader, $ref resolution, validation and request routing.
- [`semver`](https://github.com/AFK-surf/pion-packages/tree/main/packages/semver) - SemVer 2.0.0 parsing, precedence comparison and Cargo-style version requirements.
- [`time`](https://github.com/AFK-surf/pion-packages/tree/main/packages/time) - Civil date/time/timestamp/duration types with RFC 3339, RFC 2822, HTTP-date and ISO 8601.

<!-- END:PION-PACKAGES -->

## Quick Start

```sh
# Create a new project or GUI app
pionc init my_app
pionc init --template invar-app my_gui_app

# Search and add official pure-Pion packages
pionc search --json crypto
pionc add json5

# Machine-friendly edit-verify loop
pionc check --json .
pionc test --json .
pionc fmt --check --json .
```

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines and validation commands.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](LICENSE)

To the extent possible under law, the contributors have waived all copyright and related or neighboring rights to this work under [CC0 1.0 Universal](LICENSE).
