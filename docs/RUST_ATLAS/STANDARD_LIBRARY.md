# Rust Standard Library Atlas

## 1. Library layers

| Layer | Role | Typical environment |
|---|---|---|
| `core` | Fundamental language-adjacent APIs; no OS or heap requirement | All Rust targets |
| `alloc` | Heap-backed collections and allocation APIs | Targets with an allocator |
| `std` | OS integration, I/O, threads, networking and common utilities | Hosted environments |

`no_std` removes the automatic standard-library linkage; it does not mean “no libraries” or automatically mean “no allocation”. A program may use `core`, optionally `alloc`, and target-specific crates.

## 2. Core API families

- Primitive and marker traits: Copy, Clone, Send, Sync, Sized, Unpin.
- Option, Result, Ordering and conversion traits.
- Iterator, IntoIterator, FromIterator and collection abstractions.
- Numeric operations, ranges and formatting.
- Memory layout, MaybeUninit, ManuallyDrop and pointer primitives.
- Atomic types where supported by target.

## 3. Allocation layer

- Vec, String, Box, Rc, Arc, Cow.
- BTreeMap, BTreeSet, BinaryHeap.
- LinkedList (available, but not a default choice for most workloads).
- allocators and allocation APIs subject to platform/toolchain support.

## 4. Hosted standard library

| Module family | Capabilities |
|---|---|
| collections | HashMap, HashSet, BTreeMap, VecDeque and related collections |
| fs / path | Files, directories, paths and metadata |
| io | Read, Write, BufRead, Cursor and streams |
| net | TCP/UDP networking primitives |
| thread / sync | Threads, channels, locks and synchronization |
| process | Child processes and command execution |
| env | Environment, arguments and current directory |
| time | Duration, Instant and system time |
| ffi | C-compatible types and interoperability |
| fmt | Formatting and display/debug traits |
| hash | Hashing abstractions |
| panic | Panic hooks and panic handling |
| future / task | Core async abstractions and task context |
| os | Platform-specific extensions |

## 5. Choosing std vs external crates

Use the standard library for stable foundational primitives. Add crates when they provide a well-defined capability beyond std, such as async runtimes, serialization formats, HTTP clients, cryptography, database drivers, CLI parsing or advanced math.

Avoid assuming std includes a full HTTP stack, async executor, database engine, GUI toolkit, cryptographic protocol suite or scientific array framework.

## 6. Documentation workflow

- Browse the [standard library API documentation](https://doc.rust-lang.org/std/).
- Use `rustup doc` for local/offline documentation.
- Generate crate documentation using `cargo doc --open`.
- Use `cargo doc --no-deps` when dependency documentation is not required.
- Record the compiler/toolchain version with generated API snapshots.

## 7. EKTA mapping

Map standard-library modules to canonical EKTA concepts rather than duplicating their docs. Each API record should include: module, item path, purpose, stability, target availability, ownership behavior, error behavior, examples, and official documentation URL.
