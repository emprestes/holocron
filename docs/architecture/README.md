# Architecture

A centralized LAN server in Docker with native agents is the initial candidate, not an accepted decision. Compare centralized, peer-to-peer and hybrid topology in #7.

```mermaid
flowchart TD
  A[macOS agent] <--> S[Holocron server]
  B[Linux agent] <--> S
  C[openSUSE agent] <--> S
  D[Legacy macOS agent] <--> S
  S --> M[Metadata and change journal]
  S --> O[Content storage]
  S --> V[Independent backup target]
```

Agents watch and reconcile local files, queue offline operations and apply verified remote revisions. The server maintains revision metadata and a durable journal.

The server is a Kotlin and Spring Boot modular monolith. Gradle modules are grouped under `_common`, `_core`, `_repository`, `_service`, and `_web`; dependencies point inward and `_web/server` is the executable assembly. PostgreSQL stores metadata and the change journal, while content uses a filesystem or dedicated volume. See [ADR 0001](../adr/0001-technology-stack.md).

Agent technology, topology, backup isolation, conflict semantics, protocol, and detailed persistence design remain separate decisions. See #7–#11.
