# Feature Specification: Reading List App

**Feature Branch**: `001-reading-list-app`

**Created**: 2026-12-28

**Status**: Draft

**Input**: User description: "Create a local, single-user reading list. Add an item with a required title and optional URL; display saved items newest first; mark items as read and clearly show read status; preserve items and read status after application restarts; show helpful validation messages without losing entered values; show a helpful empty state. Accounts, syncing, deletion, editing, tags, search, and deployment are outside version-one scope."

## Clarifications

### Session 2026-12-28

- Q: How should surrounding whitespace in titles be handled? → A: Trim leading/trailing whitespace when saving; reject blank after trimming.
- Q: Should duplicate reading items be allowed? → A: Allow duplicate titles and URLs as separate items.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and View Reading Items (Priority: P1)

As the sole local user, I want to save a title and optional URL and see my saved
items, so I can keep track of what I intend to read.

**Why this priority**: Creating and viewing entries provides the essential
reading-list value.

**Independent Test**: Start with an empty list, add entries with and without a
URL, and verify they appear newest first. Submit invalid input and verify a
helpful message appears without clearing the entered values.

**Acceptance Scenarios**:

1. **Given** the list is empty, **When** I open it, **Then** I see a helpful
   empty state and a clear way to add the first item.
2. **Given** I enter a non-blank title and no URL, **When** I save the item,
   **Then** it appears in the list with its title.
3. **Given** I enter a non-blank title and an accepted URL, **When** I save the
   item, **Then** it appears with the title and URL.
4. **Given** I have saved multiple items, **When** I view the list, **Then**
   the newest item appears first.
5. **Given** I submit a blank or invalid value, **When** validation fails,
   **Then** I see a helpful message identifying the problem and my entered
   values remain available to correct.
6. **Given** I enter a malformed URL or a URL that does not use HTTP or HTTPS,
   **When** I submit the item, **Then** I see a helpful URL validation message,
   the entered values remain available to correct, and no item is added.
7. **Given** I enter a title with surrounding whitespace, **When** I save the
   item, **Then** the saved and displayed title has that whitespace removed.
8. **Given** an item with the same title and URL already exists, **When** I
   save it again, **Then** the app stores and displays it as a separate item.
9. **Given** an item has a saved URL, **When** I view the list, **Then** the
   displayed URL is a clickable link that opens in the current tab when followed.

### User Story 2 - Track Read Status (Priority: P2)

As the sole local user, I want to mark an item as read and see its status, so I
can distinguish completed reading from items I have not read yet.

**Why this priority**: Read status makes the list useful for tracking progress
after items have been collected.

**Independent Test**: Save an item, mark it as read, and verify its status is
clearly distinguishable from an unread item and remains read after restarting
the application.

**Acceptance Scenarios**:

1. **Given** an item is unread, **When** I mark it as read, **Then** the item
   visibly shows that it is read.
2. **Given** an item is marked read, **When** I restart and reopen the
   application, **Then** the item and its read status are still present.
3. **Given** I mark one item as read, **When** I view other items, **Then**
   their read statuses are unchanged.
4. **Given** an item is marked read, **When** I view or act on it, **Then** I
   cannot change it back to unread.

### Edge Cases

- A title containing only whitespace is treated as blank and is not saved;
  surrounding whitespace is removed from a non-blank title before saving.
- A URL omitted or left blank is treated as optional and does not prevent
  saving a valid title.
- A URL containing only whitespace is treated as blank. Whitespace around or
  within a non-blank URL is rejected.
- A non-empty URL that does not meet the accepted URL rules is rejected with a
  helpful message; the submitted title and URL remain available for correction.
- When validation fails, no new item is added.
- A list containing both read and unread items shows each item's status
  independently.
- The list remains empty after reopening if no item has ever been saved.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The app MUST let the local user submit a reading item with a
  required title and an optional URL.
- **FR-002**: The app MUST trim leading and trailing whitespace from a title
  before saving it and MUST reject the title if it is empty after trimming.
- **FR-003**: When submission fails validation, the app MUST show a helpful
  message that identifies the problem and MUST retain the values the user
  entered so they can be corrected.
- **FR-004**: If a URL is provided, the app MUST accept only an absolute URL
  using the HTTP or HTTPS scheme, with a hostname and no whitespace, and
  reject other or malformed values with a helpful validation message. A URL
  consisting only of whitespace is treated as blank and accepted as absent;
  whitespace around or within a non-blank URL is rejected rather than trimmed.
- **FR-005**: The app MUST display saved items from newest to oldest.
- **FR-006**: When no items have been saved, the app MUST show an empty state
  that explains the list is empty and indicates how to add an item.
- **FR-007**: The app MUST let the user mark an unread item as read and MUST
  clearly distinguish read items from unread items.
- **FR-008**: Marking an item as read MUST be a one-way action; the user MUST
  NOT be able to change a read item back to unread.
- **FR-009**: The app MUST preserve each saved item's title, optional URL, and
  read status after the application is closed and restarted.
- **FR-010**: The app MUST support one local user without accounts or syncing.
- **FR-011**: Version one MUST NOT include accounts, syncing, deletion,
  editing, tags, search, or deployment functionality.
- **FR-012**: The app MUST allow items with duplicate titles and URLs and treat
  each successful submission as a separate item.
- **FR-013**: When an item has a URL, the app MUST display it as a clickable
  link that opens in the current tab.

### Key Entities *(include if data is involved)*

- **Reading item**: A saved item with a required title, an optional URL, a
  read/unread status, and an order reflecting when it was added.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In acceptance tests, every valid submission with a non-blank
  title appears in the list, both with and without an optional URL.
- **SC-002**: In acceptance tests with multiple items, the most recently added
  item appears before older items.
- **SC-003**: After a restart, all previously saved items and their read
  statuses are unchanged.
- **SC-004**: Every tested invalid submission displays a helpful validation
  message, retains entered values, and adds no item.
- **SC-005**: With no saved items, the user can identify that the list is empty
  and how to add the first item without consulting separate instructions.

## Assumptions

- The app is used locally by one person; multi-user access and synchronization
  are not required.
- A title is trimmed of surrounding whitespace and rejected if blank after
  trimming. A missing or blank URL is equivalent to no URL.
- A provided URL must be an absolute HTTP or HTTPS URL.
- A whitespace-only URL is treated as absent. A non-blank URL must not contain
  whitespace; surrounding whitespace is rejected rather than removed.
- A saved URL is displayed as a link and follows normal current-tab navigation.
- Read status can only change from unread to read.
- "Newest first" means items are ordered by when they were added.
- The list provides a distinct visible indication for both read and unread
  items.
- The version-one exclusions in FR-011 apply even if they would otherwise be
  common list features.
