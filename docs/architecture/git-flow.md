# Holocron Git Flow

Status: proposed for review. Repository settings must be configured separately.

## Permanent branches
- `kyoshi`: default production branch; only approved PRs from release or hotfix branches.
- `develop`: integration branch; only approved PRs.
- Both: require at least one independent approval, dismiss stale approvals, block force pushes and deletion, disallow bypass including administrators. Require CI checks once configured.

## Work branches
- `feature/<issue>-<slug>` and `bugfix/<issue>-<slug>` originate from develop and target develop.
- `release/<version>` originates from develop and targets kyoshi; merge the released changes back into develop through a separate PR.
- `hotfix/<version>` originates from kyoshi and targets kyoshi; integrate the fix into develop (and active release if needed).

## Preparing feature and bugfix PRs
```bash
git fetch origin
git merge origin/kyoshi
git rebase origin/develop
# Run tests and inspect diff before pushing.
git push --force-with-lease
```
Only rewrite your own work branch. For the first push use `git push -u origin HEAD`. Ordinary rebase flattens merge commits; inspect resulting changes. Resolve conflicts and verify both upstream histories are represented. Do not rebase release or hotfix branches onto develop before production PRs: this would introduce unreleased changes. Use merge commits for release/hotfix integration to preserve ancestry; tag the approved production commit.

## Review
Link the issue, describe tests and request independent approval. No direct pushes to permanent branches after protection is enabled. GitHub protection does not by itself prove the local merge/rebase sequence; review or CI must verify relevant ancestry.
