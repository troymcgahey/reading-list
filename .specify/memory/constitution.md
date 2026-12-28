<!--
Sync Impact Report
- Version change: unratified template → 1.0.0 (initial adoption)
- Modified principles: none; established four initial principles
- Added sections: Additional Constraints; Development Workflow
- Removed sections: none
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md — Constitution Check already supports project-specific gates.
  - ✅ .specify/templates/spec-template.md — requirements and testing sections support these principles.
  - ✅ .specify/templates/tasks-template.md — core behavior tests are now required.
  - ✅ .specify/templates/commands/*.md — no command templates exist.
  - ✅ Runtime guidance — no README.md or docs/quickstart.md exists to update.
- Follow-up TODOs: none.
-->
# Reading List Constitution

## Core Principles

### I. Simplicity
Implement the smallest clear solution that meets the agreed requirements. Avoid
unneeded dependencies, abstractions, and features; add complexity only when a
specific requirement justifies it. This keeps the app approachable and easy to
learn from.

### II. Validate User Input
The application MUST validate user input on the server before storing or acting
on it. Invalid input MUST produce a clear, recoverable response and MUST NOT
silently create or alter data. Server-side validation is authoritative even
when the interface also provides hints.

### III. Test Core Behaviors
Every core user-visible behavior and input-validation rule MUST have automated
test coverage. Tests MUST exercise behavior through the narrowest suitable
application boundary, and relevant tests MUST run during implementation.
A change is not complete while its relevant tests fail.

### IV. Easy Local Setup
The application MUST be runnable locally with a short, documented setup and
test workflow. Core use MUST NOT depend on a hosted service or external account.
Local data MUST persist across application restarts.

## Additional Constraints

Version one MUST use Flask, server-rendered HTML templates, plain CSS, and
SQLite. It MUST NOT add a frontend framework or remote database unless the
constitution is amended.

## Development Workflow

Feature work MUST use the Spec Kit artifacts: specification, implementation
plan, and ordered tasks before implementation. Plans MUST include a
Constitution Check. Tasks MUST include tests for core behaviors, and
implementation MUST run relevant tests before completion. Local setup and test
instructions MUST be documented and verified.

## Governance

The constitution governs project decisions and takes precedence over conflicting
implementation details. Amendments require project-owner approval and MUST
update this document, its version, amendment date, and Sync Impact Report.
Versioning follows semantic versioning: MAJOR for incompatible principle or
governance changes, MINOR for new principles or materially expanded obligations,
and PATCH for clarifications that do not change obligations.

Each feature plan and implementation review MUST check compliance with these
principles. Any exception MUST be documented in the plan with its reason and
approved by the project owner. Simpler alternatives MUST be preferred when they
meet the requirement.

**Version**: 1.0.0 | **Ratified**: 2026-12-28 | **Last Amended**: 2026-12-28
