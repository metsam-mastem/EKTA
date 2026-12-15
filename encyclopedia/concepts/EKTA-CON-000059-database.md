---
id: EKTA-CON-000059
canonical_name: Database and Database Management System
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [data-engineering, software-engineering, systems-engineering]
layers: [service-data, platform-runtime]
knowledge_types: [concept, architecture, component]
aliases: [database, DB, DBMS, database management system]
confidence: medium
sources:
  - id: POSTGRES-ARCH
    url: "https://www.postgresql.org/docs/current/tutorial-arch.html"
    title: "PostgreSQL Documentation: Architectural Fundamentals"
    source_type: technical_documentation
    accessed: 2026-12-15
    relevance: "Client/server database architecture and server process model."
  - id: POSTGRES-GLOSSARY
    url: "https://www.postgresql.org/docs/current/glossary.html"
    title: "PostgreSQL Documentation: Glossary"
    source_type: technical_documentation
    accessed: 2026-12-15
    relevance: "Transactions, MVCC and database terminology."
---
# Database and Database Management System

## Definition
A database is an organized collection of data maintained for controlled access and use. A database management system (DBMS) is software that defines, stores, queries, updates and protects database state.

## Scope and disambiguation
The database is the managed data collection; the DBMS is the system that operates on it. A database is not necessarily relational, centralized, persistent on one disk, or accessed through SQL. A file, cache, search index and data lake have different contracts even when they store data.

## Purpose
Provide durable or purpose-scoped data management with defined query, consistency, concurrency, integrity, security and recovery behavior.

## Role
A DBMS mediates access to data, enforces constraints, coordinates transactions, manages indexes and storage, and provides backup and recovery facilities.

## Architecture and components
Typical components include query parser/planner, execution engine, transaction manager, concurrency control, buffer/cache manager, storage engine, indexes, log/WAL, replication, access control and backup/recovery tooling.

## Mechanism
Clients submit queries or operations. The DBMS validates and plans them, reads or changes data, coordinates concurrent transactions and persists state according to its durability contract.

## Lifecycle
Model data → provision storage → define constraints and access → load/migrate → query and update → monitor and back up → restore or retire.

## Inputs and outputs
Inputs include queries, transactions, schema changes, data imports and administrative commands. Outputs include result sets, committed state, errors, logs, metrics and recovery artifacts.

## Interfaces and dependencies
Interfaces may include SQL, key-value commands, document APIs, graph queries or application-specific protocols. Behavior depends on the selected data model and implementation.

## Relationships
- CONTAINS: tables, documents, records, indexes or other data structures depending on model.
- PROVIDES: query, transaction and persistence services.
- DEPENDS_ON: storage, memory, CPU, filesystem and backup systems.
- RELATED_TO: data warehouse, cache, search index and object storage.

## Patterns and techniques
Normalization, denormalization, indexing, MVCC, write-ahead logging, replication, partitioning, sharding, materialized views and schema migration are context-dependent techniques.

## Implementations
PostgreSQL, SQLite, MySQL, MariaDB, MongoDB and graph databases implement different data models and consistency/availability trade-offs.

## Standards
SQL is standardized in several editions, but vendor behavior and extensions differ. ACID is a transaction-property model, not a product certification.

## Trade-offs and limitations
Strong consistency, availability, latency, throughput, durability, query flexibility and operational simplicity can conflict. Replication is not a substitute for backup; a successful backup is not a verified restore.

## Verification
Test schema constraints, transaction isolation, concurrent updates, crash recovery, backup restoration, access control, query plans, data migration and consistency under failure.

## Sources and evidence
PostgreSQL documentation is used as a concrete DBMS architecture example, not as a universal database design.
