# Rust Syntax & Semantics Atlas

This is a taxonomy and study map. Each concept should ultimately have a definition, grammar/semantic notes, minimal example, failure modes, links to related concepts and compiler-version context.

## 1. Lexical and source structure

- Tokens, identifiers, keywords, literals, comments and doc comments.
- Paths, modules, visibility and crate roots.
- Attributes: inner/outer, conditional compilation, derive and lint controls.
- Statements, expressions, blocks and item declarations.
- Macro token trees and expansion boundaries.

## 2. Bindings and types

- `let`, mutability, shadowing, constants and statics.
- Primitive types: booleans, chars, integers, floats, unit and never.
- Compound types: tuples, arrays, slices, strings and references.
- Structs: named, tuple and unit structs.
- Enums and algebraic data types.
- Type aliases, newtypes, opaque types and inferred types.
- Unsized types and dynamically sized types.
- Coercions, casts, inference and type compatibility.

## 3. Functions and control flow

- Functions, parameters, return types and divergence.
- Methods, associated functions and receivers.
- Closures, capture modes and Fn/FnMut/FnOnce.
- if/else, match, loop, while, for, break, continue and labels.
- Pattern matching, guards, destructuring and irrefutable patterns.
- Expression-oriented programming and block return values.

## 4. Generics and traits

- Generic parameters, bounds and where clauses.
- Trait definitions, implementations, supertraits and associated types.
- Default methods, blanket implementations and coherence/orphan rules.
- Static dispatch, trait objects and dynamic dispatch.
- Sized, ?Sized, impl Trait and dyn Trait.
- Higher-ranked trait bounds and lifetime parameters.
- Const generics and associated constants.
- Specialization remains unstable/limited; do not assume it is available on stable.

## 5. Ownership and borrowing

- Move semantics, Copy and Clone.
- Shared and mutable references.
- Borrowing rules and aliasing constraints.
- Lifetimes, elision, outlives relations and higher-ranked lifetimes.
- Non-lexical lifetimes.
- Drop, RAII and resource management.
- Interior mutability: Cell, RefCell, Mutex, RwLock and atomics.
- Smart pointers: Box, Rc, Arc, Pin and Cow.
- Self-referential structures and pinning constraints.

## 6. Errors and control contracts

- Option<T> for optional values.
- Result<T, E> for recoverable errors.
- ? propagation, map/and_then and conversion via From.
- panic!, unwinding and abort strategies.
- Custom error types and error context.
- Invariants, preconditions, postconditions and validation.

## 7. Concurrency and asynchronous syntax

- Threads, scoped threads and message passing.
- Send and Sync auto traits.
- Mutex, RwLock, Condvar, atomics and memory ordering.
- async fn, async blocks, Future and .await.
- Pinning, wakers, executors and task scheduling.
- Async cancellation and resource cleanup.
- Async is a language-level Future model; an executor/runtime is supplied by an ecosystem library or environment.

## 8. Macros and metaprogramming

- Declarative macros: macro_rules!.
- Procedural macros: derive, attribute and function-like.
- Derive macros and generated API contracts.
- Hygiene, token streams and expansion debugging.
- Build scripts and compile-time environment.
- Macro expansion is not a substitute for clear public APIs.

## 9. Unsafe and foreign interfaces

- Unsafe blocks, functions, traits and impls.
- Raw pointers, pointer provenance and aliasing constraints.
- Union, MaybeUninit, NonNull and manual memory management.
- FFI declarations, repr(C), ABI and ownership transfer.
- Safety invariants and sound abstraction boundaries.
- Undefined behavior, data races and validity requirements.

## 10. Modules, packages and attributes

- mod, use, pub, pub(crate), pub(super), re-exports.
- Crate roots, library/binary targets and module files.
- cfg, cfg_attr, target-specific compilation.
- derive, repr, non_exhaustive, must_use and lint attributes.
- Cargo features are package configuration, not language syntax.

## 11. Syntax learning sequence

1. Expressions, bindings, functions and primitive types.
2. Structs, enums, match and collections.
3. Ownership, borrowing and lifetimes.
4. Traits, generics and iterators.
5. Error handling, modules and tests.
6. Smart pointers and concurrency.
7. Async, macros and FFI.
8. Unsafe abstractions and compiler/toolchain internals.

## 12. Suggested knowledge graph edges

`owns`, `borrows`, `implements`, `constrains`, `expands-to`, `converts-to`, `requires-runtime`, `available-on-target`, `stabilized-in`, `replaced-by`, `unsafe-boundary-of`.
