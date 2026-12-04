# ADR 0001: Initial technology stack

- Status: Accepted
- Date: 2026-12-04
- Issue: [#8](https://github.com/emprestes/holocron/issues/8)

## Context

Holocron needs a server that can expose a network API, coordinate synchronization, persist metadata, and run predictably in Docker. It also needs clear internal boundaries without the deployment and operational cost of premature microservices. The desktop agents have different constraints, especially filesystem integration, packaging, and support for legacy macOS, so the server choice must not determine their implementation language.

## Decision

The server will be a modular monolith built with Kotlin/JVM 2.2, Spring Boot 4.0, and Gradle Kotlin DSL. Java 21 is the minimum server JDK and the configured compilation toolchain. Spring Boot 4 requires Java 17 or newer and supports Gradle 8.14+ and 9.x, so Java 21 and the Gradle 9.2 wrapper are compatible choices.

PostgreSQL will hold metadata and the change journal. File contents will live on a filesystem or dedicated Docker volume rather than in PostgreSQL. Docker is the server distribution and execution target.

Modules are grouped by technical responsibility:

```text
_common/
_core/
  api/
  model/
  synchronization/
  storage/
_repository/
  api/
  metadata/
  filesystem/
_service/
  api/
  synchronization/
  backup/
  device/
_web/
  webmvc/
  server/
```

Only modules needed by an implemented capability should be created. Dependencies point inward: web modules consume service APIs, services consume core and repository APIs, and infrastructure implements those APIs. A layer is a module boundary, not a separately deployed process.

The build uses `emprestes/modular-plugin` v1.0.7 for shared Kotlin and Spring Boot conventions. The tagged source is included as a composite build under `build-logic/modular-plugin` because GitHub Packages requires authentication even for local builds. The snapshot is kept in the repository to make clean and offline builds reproducible. Holocron-specific conventions may be added separately; upstream plugin code must not become a home for product-specific rules. Automatic module discovery is deferred because explicit `include` declarations are easier to audit while the structure is small.

Server tests use Kotlin Test and JUnit 5. Module tests exercise domain and service behavior; Spring context tests cover wiring; repository integration tests will use disposable PostgreSQL containers; and end-to-end synchronization tests will run Dockerized servers with isolated agent workspaces. Cross-platform agent contract tests will reuse protocol fixtures independently of the agent implementation.

Agent technology remains undecided. Kotlin/JVM is attractive for shared concepts but increases runtime and packaging requirements. Swift offers the best native macOS integration but does not cover Linux alone. Rust can produce portable native binaries and support older systems, at the cost of a separate ecosystem and more explicit platform bindings. The agent decision must follow a compatibility spike that establishes the minimum supported macOS version and tests filesystem events, permissions, signing, packaging, and offline upgrades on every supported platform. No promise of legacy macOS support is made until that spike succeeds.

## Alternatives considered

- Java would integrate equally well with Spring but is more verbose for the domain and does not improve the agent compatibility question.
- Go and Rust could reduce server runtime size, but would give up the existing reusable Gradle conventions and Spring ecosystem. Rust remains a strong agent candidate.
- Maven is predictable and widely supported, but would repeat more configuration across this module layout and offers a less direct path to the existing convention plugins and aggregate tasks.
- Microservices were rejected for the initial implementation because module boundaries provide separation without distributed failure modes or multiple deployments.
- A floating `modular-plugin` snapshot or an authenticated package dependency was rejected because clean builds must be reproducible without private credentials.

## Consequences

The server has a supported LTS runtime, explicit module boundaries, and a reproducible build. Developers need JDK 21 or newer; Gradle uses the Java 21 toolchain for application code. The checked-in build infrastructure adds repository weight and must be updated deliberately when adopting a newer tagged `modular-plugin` release.

The technology choice does not settle topology, synchronization semantics, persistence schema, protocol, or agent technology. Those remain separate decisions.
