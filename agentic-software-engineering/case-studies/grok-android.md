# Case study: Grok Android

[English](grok-android.md) | [Español](grok-android.es.md) · [Track index](../README.md)

**Learning guide, 28 December 2026**

Source: Grok Build, [Bringing order to agents: 6,806 PRs in a month for Android](https://grok.com/news/how-we-built-grok-android), published 22 December 2026.

## 1. Context and interpretation

The Grok team reported that two engineers, supported by seven coordinated agent projects, integrated 6,806 pull requests in one month while working toward feature parity across clients. These figures are self-reported; the volume of PRs alone does not establish quality or sustainable productivity.

## 2. Seven lessons

1. **Clear ownership.** Give each agent team responsibility for a module or system; coordinate changes across boundaries.
2. **Executable rules.** Turn recurring review feedback into compiler checks, dependency constraints, lint rules or tests.
3. **Independent review.** Do not make the implementing agent the only reviewer of its final change.
4. **Small changes.** Deliver focused PRs with explicit requirements and verifiable acceptance criteria.
5. **Realistic testing.** A successful build is not a substitute for verifying behavior on the target device.
6. **Measure the delivery cycle.** Track time spent waiting for builds and tests, not just code generation time.
7. **Human judgment.** Escalate product, architectural and significant risk decisions to accountable people.

The main insight: faster code generation creates value only when the engineering system preserves quality, consistency and security.

## 3. Practices for a new project

These are practical adaptations of the lessons, not a requirement to replicate Grok's tooling.

| Practice | Concrete application |
| --- | --- |
| Modular architecture | Separate UI, domain, persistence and integrations. Define allowed dependencies. |
| AGENTS.md | Describe responsibilities, invariants, structure and test commands. Keep guidance concise and verifiable. |
| CI as a merge gate | Run tests, lint, type checks where applicable, security audits and builds. Block relevant failures. |
| Review and traceability | Link each PR to its requirement; review the final commit diff and edge cases. |
| Regression prevention | Reproduce a bug with a failing test before fixing it where practical; automate recurring rules. |
| Verifiable releases | Use identifiable versions, stable signing, artifacts from the exact commit and post-deployment validation. |
| Meaningful metrics | Measure CI duration, failures, rework, defects and time to a validated delivery, rather than targeting a PR count. |

When adopting a rule, prefer the least expensive reliable enforcement mechanism: build/compiler constraints, lint or tests, and documented manual review where automation is not practical. Start with one module, inspect the outcomes and expand only when the practice demonstrates value.

## 4. What to avoid

- Agents editing overlapping files without coordination or checking changes to the base branch.
- Large PRs combining unrelated refactoring, dependencies and features.
- Treating green checks as proof that a user's workflow works or ignoring compatibility warnings.
- Copying optimizations across platforms without measuring their actual results.
- Disabling controls to expedite releases or overengineering small applications.

## 5. Reusable checklist

Use the [new-project and PR checklist](../checklists/new-project.md) to assess readiness and review changes. Adapt the depth of validation to the risk.

## 6. Example applications

- **Notepad, Maleta Lista and Mandado Listo:** simple JavaScript modules, JSON validation, non-destructive imports, offline save and recovery tests. Verify the APK's application ID and signing identity.
- **Honda Maintenance:** test mileage and date rules; verify that history and photos survive an upgrade. Check Expo/React Native compatibility before accepting dependency upgrades.
- **Billing Notifications and Gym Platform:** reinforce organization isolation, role-based authorization, idempotency, migration testing and payment states using synthetic data. Verify side effects before enabling real jobs.

AI increases the capacity to produce code. Engineering remains accountable for designing, validating and maintaining a reliable system.
