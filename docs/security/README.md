# Security and threat modeling (draft)

Assets: file content, metadata, device credentials and backups. Trust boundaries: agent, LAN, server, storage and backup target. Threats include unauthorized devices, interception, compromised agents, path traversal, malicious symlinks, accidental mass deletion and ransomware.

Require authenticated encrypted transport before real-data use, explicit device enrollment, safe filesystem access, secret redaction and isolated recoverable backups. Detailed threat model and acceptance tests are tracked in #53–#58. Never publish private network configuration or real personal data.
