# Tasks: Reading List App

**Input**: Design documents from `/specs/001-reading-list-app/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`,
`contracts/routes.md`, `quickstart.md`

**Tests**: Required by the project constitution. Add automated tests for core
user-visible behavior and validation, then run them during implementation.

**Organization**: Tasks are grouped by user story. Complete setup and shared
database prerequisites first; then deliver and verify each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: The task can be completed in parallel with other marked tasks
  because it uses separate files and has no unfinished prerequisite.
- **[Story]**: User story served by a task; setup, foundation, and polish tasks
  do not have a story label.
- Each task names the concrete file(s) it changes or verifies.

## Phase 1: Setup

**Purpose**: Establish minimal dependencies and keep local artifacts out of Git.

- [ ] T001 Add Flask 3.1.x as the sole runtime dependency in `requirements.txt`.
- [ ] T002 [P] Ignore `.venv/`, `__pycache__/`, `*.py[cod]`, and `instance/` in `.gitignore`.

## Phase 2: Foundational

**Purpose**: Provide the shared application and persistent database foundation
required by both user stories.

**⚠️ CRITICAL**: Complete this phase before user-story implementation.

- [ ] T003 Create the `reading_items` table schema with generated ID, required title, optional URL, unread default, and creation timestamp in `schema.sql`.
- [ ] T004 Implement configurable SQLite connection, request/app-context cleanup, and idempotent database initialization in `db.py`.
- [ ] T005 Create the Flask application factory, configure the default `instance/reading-list.sqlite3` path, create its parent directory, and initialize the database in `app.py`.

**Checkpoint**: App factory starts with a fresh database and can be configured
to use an isolated temporary database in tests.

## Phase 3: User Story 1 - Add and View Reading Items (Priority: P1) 🎯 MVP

**Goal**: Add valid items, show the list newest first, link saved URLs, and
provide useful empty-state and validation feedback.

**Independent Test**: With a temporary empty database, load the page, add valid
items with and without URLs, and verify ordering, duplicate handling, title
trimming, and invalid-form feedback without data loss or insertion.

### Tests for User Story 1

- [ ] T006 [US1] Add Flask test-client cases for the empty state; valid submissions with omitted, blank, and whitespace-only URLs and valid HTTP/HTTPS URLs; clickable URL links; newest-first order; duplicate items; title trimming; and URL validation rejecting unsupported schemes, missing hostnames, malformed URLs, and whitespace around or within non-blank URLs, while preserving invalid form values and adding no item in `tests/test_app.py`.

### Implementation for User Story 1

- [ ] T007 [US1] Implement `GET /` and `POST /items` with ordered reads, title and HTTP/HTTPS URL validation, bound SQL parameters, no insert on invalid input, and redirect after valid insertion in `app.py`.
- [ ] T008 [P] [US1] Create the server-rendered add-item form, list, empty state, validation errors, retained form values, text-based read/unread status, and clickable saved URL links that open in the current tab in `templates/index.html`.
- [ ] T009 [P] [US1] Add plain CSS for readable layout, validation feedback, and distinct read/unread presentation in `static/style.css`.
- [ ] T010 [US1] Run `python -m unittest discover -s tests -v` and resolve failures for the User Story 1 cases in `tests/test_app.py`, `app.py`, and `templates/index.html`.

**Checkpoint**: A user can save and see entries; invalid submissions preserve
their values and do not create entries.

## Phase 4: User Story 2 - Track Read Status (Priority: P2)

**Goal**: Mark an unread item read, clearly show the status, and preserve it.

**Independent Test**: Add two items, mark one read, verify only that item
changes status, repeat the action safely, and recreate the app against the same
database to confirm the status persists and cannot be reversed.

### Tests for User Story 2

- [ ] T011 [US2] Add test-client cases for marking one item read, unchanged status on other items, repeated mark-read, unknown item handling, and persistence after app recreation in `tests/test_app.py`.

### Implementation for User Story 2

- [ ] T012 [US2] Implement `POST /items/<item_id>/read` to perform only the unread-to-read transition, handle repeated requests idempotently, return not found for unknown IDs, and redirect to `/` in `app.py`.
- [ ] T013 [US2] Add a mark-read form for unread items and render read items without a reverse action in `templates/index.html`.
- [ ] T014 [US2] Run `python -m unittest discover -s tests -v` and resolve failures for the User Story 2 cases in `tests/test_app.py`, `app.py`, and `templates/index.html`.

**Checkpoint**: Read status is visible, one-way, isolated per item, and durable.

## Phase 5: Polish and Final Verification

**Purpose**: Make local setup straightforward and verify the full experience.

- [ ] T015 Document virtual-environment setup, Flask installation, local run, database location/persistence, and test commands in `README.md` consistent with `specs/001-reading-list-app/quickstart.md`.
- [ ] T016 Verify the quickstart on the supported Python baseline: create a clean virtual environment, install from `requirements.txt`, run the app locally, exercise add/invalid/read flows, restart and verify persistence, and run the complete unittest suite; record any setup corrections in `README.md`.

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No prerequisites.
- **Foundational (Phase 2)**: Depends on setup; blocks both user stories.
  - T003 defines the schema used by `db.py`.
  - T004 implements initialization and connections used by the app factory.
  - T005 depends on T003 and T004.
- **User Story 1 (Phase 3)**: Depends on T005. Complete its tests and
  implementation before considering the MVP usable.
  - T006 should be written first and should fail until behavior is implemented.
  - T007 depends on the database foundation; T008 and T009 can proceed in
    parallel with T007 after T006 is specified.
  - T010 follows the US1 implementation.
- **User Story 2 (Phase 4)**: Depends on the shared foundation and on the
  reading-item list/form from US1.
  - T011 should be written first and should fail until the read action exists.
  - T012 and T013 can proceed in parallel after T011 is specified.
  - T014 follows the US2 implementation.
- **Polish (Phase 5)**: T015 can proceed after setup commands are known; T016
  depends on the completed app and README.

### User Story Dependencies

- **US1 (P1)**: Starts after the database and app factory are ready; provides
  the add/list flow, URL links, and shared page needed to reach US2.
- **US2 (P2)**: Depends on US1's saved items and list presentation.

### Parallel Opportunities

- T002 can proceed alongside T001.
- T008 and T009 touch separate presentation files and can proceed alongside
  T007 after test expectations in T006 are established.
- T012 and T013 touch separate files and can proceed together after T011.
- T015 can be drafted independently of read-status work once install/run
  behavior is established.

## Resolved Planning Decisions

- Support Python 3.11 and newer; verify against this baseline in T016.
- Render provided URLs as clickable links that open in the current tab.
- Treat whitespace-only URL input as absent; reject whitespace surrounding or
  within a non-blank URL. Only title whitespace is trimmed.

## Parallel Example: User Story 1

After T006 defines the expected page behavior, work can be split by file:

```text
T007: Implement list and add-form routes in app.py
T008: Implement page, form, empty state, and validation rendering in templates/index.html
T009: Implement presentation styles in static/style.css
```

## Implementation Strategy

### MVP First (User Story 1)

1. Complete setup and the shared SQLite/app-factory foundation.
2. Write and run the US1 tests; verify they fail before implementation.
3. Implement add/list, validation feedback, empty state, and styling.
4. Run the focused US1 tests and validate the MVP.
5. Add one-way read tracking and its persistence tests as US2.

### Completion

1. Document local environment setup and test commands.
2. Run the full suite and follow the quickstart end-to-end, including restart
   persistence.
3. Stop without adding excluded features such as accounts, deletion, editing,
   tags, search, syncing, or deployment.

## Notes

- `[P]` marks only work on separate files that can proceed without an
  incomplete dependency.
- Keep tests in the single planned test module, `tests/test_app.py`.
- No implementation tasks create a frontend framework, ORM, migration system,
  or separate API.
