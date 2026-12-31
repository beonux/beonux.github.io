# 14. Protect the main branch after launch

Status: accepted
Date: 2026-12-29

## Context

`main` has no protection, so a change could reach it with failing checks. The project has one maintainer.

## Decision

After the launch, every check must pass before a change reaches `main`. Force-pushes and deletion are refused. No second review is asked for.

## Consequences

Nothing changes before launch. The owner switches the rule on. The owner did so early, on 2026-12-30: a ruleset on `main` asks for signed commits, a pull request and seven checks. A second review is added when a second maintainer joins.
