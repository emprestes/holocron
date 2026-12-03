# GitHub Projects integration

Create or select a user-owned Project named Holocron - Engineering and link it to this repository. Configure Status options: Backlog, Refinement, Ready, In Progress, In Review, Testing, Done. Disable overlapping built-in status automations if they conflict.

In repository Settings > Secrets and variables > Actions, set variable HOLOCRON_PROJECT_NUMBER to the numeric project number and secret HOLOCRON_PROJECT_TOKEN to an authorized credential with project write and repository issue read access. Prefer narrowly scoped credentials; never commit or share the token. For a classic PAT, project scope is required; private repository access also requires appropriate repo scope.

After approved integration into develop and release to the actual default branch (intended kyoshi), run Synchronize engineering project manually from Actions. The script imports open issues, skips duplicate #22 and preserves existing intermediate statuses. Completed issues move to Done; reopened Done items return to Backlog. It does not create projects, fields or views. Review output and verify the board. The script can also be run locally with gh authenticated and PROJECT_NUMBER set.

PR-driven transitions, release metadata, priority fields and views are follow-up work. Do not close an issue solely because a PR is merged; verify acceptance criteria. No pull_request_target workflow is used. Do not expose the project token to untrusted PR code. Default branch and protection settings must be configured separately.
