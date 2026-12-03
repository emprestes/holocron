# Architecture (proposal)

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

Agents watch and reconcile local files, queue offline operations and apply verified remote revisions. The server candidate maintains revision metadata and a durable journal. Backup isolation, conflict semantics, protocol, storage and technology selection remain open decisions. See #7–#11.
