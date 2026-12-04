# Holocron

> Your data. Your infrastructure. Your rules.

Holocron is a self-hosted, LAN-first file synchronization and backup system for macOS and Linux.

## Goals
- Bidirectional file synchronization and eventual consistency.
- Offline operation and safe conflict resolution.
- Independent, recoverable backups and version history.
- Docker-based server deployment and cross-platform agents.

## Technology

The server is a modular monolith built with Kotlin/JVM, Spring Boot, Gradle Kotlin DSL, and Java 21. PostgreSQL stores metadata while file content uses dedicated filesystem storage. Agents remain a separate technology decision so native integration and legacy macOS support can be evaluated independently.

Initialize the repository and validate it with:

```shell
./gradlew check
```

See [ADR 0001](docs/adr/0001-technology-stack.md) for the decision and trade-offs.

## Status

Foundation implementation and architecture planning.

See the [development backlog](https://github.com/emprestes/holocron/issues).
