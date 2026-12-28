# Checklist: new projects and pull requests

[English](new-project.md) | [Español](new-project.es.md) · [Track index](../README.md)

Copy this checklist into a project plan or PR template. Mark items not applicable with a reason; do not silently skip a relevant control. Adapt checks to the project's risk.

## Project setup

- [ ] Define the problem, target users, use cases, scope, non-goals, risks and definition of done.
- [ ] Define module responsibilities, logical ownership, contracts and allowed dependencies.
- [ ] Add a README and concise AGENTS.md with repository conventions, invariants, test commands and boundaries.
- [ ] Establish branches, versioning, secret protection and permissions.
- [ ] Set up domain unit tests, integration tests at boundaries and smoke tests of the main user workflow.
- [ ] Configure CI for relevant tests, lint, type checks, security checks and builds on every PR.
- [ ] Decide release identification, artifact verification, signing where relevant and post-merge validation.
- [ ] Define authorization limits. Sensitive changes, publishing, real data and irreversible operations require human decisions.
- [ ] Establish baseline delivery metrics (CI duration, failure and rework rates, defects and time to validated delivery).

## Each change

- [ ] Link the requirement and acceptance criteria; keep the PR focused with one logical owner.
- [ ] Verify the current base branch and coordinate overlapping changes.
- [ ] For a bug, reproduce it and add a regression test where practical.
- [ ] Check edge cases and failure recovery: malformed files, offline operation, storage errors and retries, as applicable.
- [ ] Validate authorization, data isolation and side effects with synthetic or authorized test data where relevant.
- [ ] Run relevant tests and checks against the final commit. Record what ran and what did not.
- [ ] Obtain independent review of the final diff; resolve findings without bypassing controls.
- [ ] Obtain required approval before merge or any consequential action.

## Release and follow-up

- [ ] Confirm the merged commit, workflow results and artifact provenance.
- [ ] Validate the deployed version or installed build through the main user workflow, including the target platform where applicable.
- [ ] Verify compatibility, persistence, recovery and signing identity where relevant.
- [ ] Record remaining risk and unverified scenarios; do not describe an untested workflow as verified.
- [ ] Convert repeated review findings into appropriate automated rules.
- [ ] Review delivery metrics and adjust the process; avoid optimizing for PR count alone.

Suggested workflow: requirement → focused change → tests → independent review → approval → merge → verification.

Source and rationale: [Grok Android case study](../case-studies/grok-android.md).
