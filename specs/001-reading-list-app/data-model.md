# Data Model: Reading List App

## Reading Item

Represents one entry saved by the local user.

| Field | Shape | Rules |
|-------|-------|-------|
| `id` | Integer identifier | Required; unique per row; generated when saved. |
| `title` | Text | Required; surrounding whitespace is removed before save; must not be blank afterward. Duplicate titles are allowed. |
| `url` | Optional text | Missing or whitespace-only input is stored as no URL. A non-blank value must contain no whitespace and be an absolute HTTP/HTTPS URL with a hostname; whitespace around or within it is rejected, not trimmed. |
| `is_read` | Boolean state | Required; defaults to unread. Can transition from unread to read only. |
| `created_at` | Timestamp | Required; assigned when the item is saved; used for newest-first ordering. |

Each accepted form submission creates a separate item, including when its
title and URL match an existing item. There are no relationships to other
entities in version one.

## State Transitions

```text
Unread ── mark as read ──> Read
```

There is no transition from Read to Unread. Repeating the mark-read request for
an already-read item leaves it read.

## Persistence and Ordering

The SQLite table contains one row per item. Order list results by `created_at`
descending, then `id` descending so two items with the same stored timestamp
still appear in insertion order. A restart does not change item fields or
read state.
