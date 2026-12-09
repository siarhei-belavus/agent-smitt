# Code Host: GitHub

## Binding

- Repository ID: `agent-smitt`
- Remote: `git@github.com:siarhei-belavus/agent-smitt.git`
- Base Branch: `main`
- Repository: `siarhei-belavus/agent-smitt` on `https://github.com`
- Interfaces: `git` for repository revisions and `gh` (`gh repo view`, `gh api`, `gh pr`) for collaboration metadata.

## Repository operations

- Fetch exact revisions and the configured Base Branch with `git fetch origin`.
- Resolve commits with `git rev-parse` and permanent repository metadata with `gh repo view siarhei-belavus/agent-smitt` or `gh api repos/siarhei-belavus/agent-smitt`.
- Resolve an existing target branch with `gh api repos/siarhei-belavus/agent-smitt/branches/<branch>` or `git ls-remote origin refs/heads/<branch>`.
- Treat the configured Base Branch as the delivery anchor even if GitHub's default branch later differs.
- Permanent revision reference: `https://github.com/siarhei-belavus/agent-smitt/commit/<sha>`.

## Published Delivery Heads

- Publish a delivery branch with `git push origin HEAD:<delivery-branch>`.
- Resolve its exact remote revision with `git ls-remote origin refs/heads/<delivery-branch>` and compare it with the intended local head.
- The Workflow Identity may advance a specification integration branch by an ordinary non-forced `git push origin <head>:<integration-branch>`. GitHub rejects a non-fast-forward push without `--force`; never force-push.
- Never push to the Base Branch `main`.

## Review Proposals

- Use one GitHub Pull Request per Repository Delivery, targeting `main` unless the assignment supplies a Target Branch override. Resolve an override to an existing branch in this repository and fix its exact revision before implementation.
- Create or update it with `gh pr create` and `gh pr edit`; use draft state (`--draft`, `gh pr ready`) until the delivery is ready for human review.
- Verify source branch, target branch, draft state, and head with `gh pr view <number> --json headRefName,baseRefName,isDraft,headRefOid,state,mergedAt,mergeCommit`.
- Automatic merge through a provider merge operation is not offered by this binding.

## Review Feedback

- Read reviews, comments, and unresolved threads with `gh pr view <number> --comments`, `gh api repos/siarhei-belavus/agent-smitt/pulls/<number>/comments`, and `gh api repos/siarhei-belavus/agent-smitt/issues/<number>/comments`.
- Publish feedback only when the human has approved its exact meaning and asked to post it; re-read the published comment and keep its permanent URL.

## Workflow Identity permissions

The Workflow Identity may read and fetch repository state, publish delivery branches, advance a specification integration branch by non-forced push, create or update its single Pull Request, read feedback, publish human-approved feedback, and update PR descriptions or draft state. It may not merge or accept a Pull Request, push to `main`, submit an autonomous review, administer the repository, or delete human artifacts. Record no account or credential here.

## Binding validation

Validate non-destructively by reading the repository, `main`, Pull Request metadata, feedback endpoints, and exact remote revisions with `gh api` and `git ls-remote`. Create no probe branch, commit, comment, or Pull Request.
