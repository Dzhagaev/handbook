# Instructions for Claude Code

## CI minutes: work in large stages (owner's rule, 2026-11-25)

GitHub Actions minutes are paid and limited, and every push means a CI run and an e-mail to the owner.

1. Work in large stages: stage done → full checks run **locally** → acceptance → one push → one CI run.
2. Small changes (a logo, a typo, one line) are not pushed on their own: keep them as local commits and ship them with the next stage.
3. No "push to see what CI says": linters, tests and secret scans run locally before the push.
4. Editing workflows and starting or re-running CI also spends minutes: only with a reason.
5. A red run is fixed by one commit verified locally, not by a series of attempts. If it cannot be fixed quickly, `git revert`.
6. Dependabot PRs are merged in one batch once a month, not one by one; security fixes go in right away.
7. The stage report says how many pushes and CI runs it took.

## Commits

Author: Albert Green <Dzhagaev@users.noreply.github.com>. No Co-Authored-By or other attribution lines. Do not rewrite history.
