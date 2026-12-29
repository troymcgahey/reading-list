# Route Contract: Reading List App

The interface is a server-rendered HTML page with standard form submissions.
All state-changing routes use POST. No JSON API is included.

## `GET /`

- **Purpose**: Show the reading list and add-item form.
- **Success**: `200 OK`, newest items first, each with a visible read/unread
  status. When present, an item's URL is a clickable link that opens in the
  current tab. With no items, show the empty-state message and add guidance.

## `POST /items`

- **Form fields**:
  - `title` (required): surrounding whitespace is removed before saving; a
    blank value after trimming is invalid.
  - `url` (optional): blank or whitespace-only input is equivalent to absent.
    A non-blank value must contain no whitespace and be an absolute HTTP/HTTPS
    URL with a hostname. Reject whitespace around or within it rather than
    trimming it.
- **Valid submission**: Insert a new unread item and return
  `303 See Other` redirecting to `GET /`.
- **Invalid submission**: Return `400 Bad Request` with a helpful field-level
  error and the submitted values retained in the form. Do not insert an item.
- **Duplicates**: Accept duplicate title and URL combinations as separate
  items.

## `POST /items/<item_id>/read`

- **Purpose**: Mark an unread item as read.
- **Existing unread item**: Set it to read and return `303 See Other`
  redirecting to `GET /`.
- **Already-read item**: Leave it read and redirect to `GET /` without error.
- **Unknown item ID**: Return `404 Not Found`.
- There is no operation for changing a read item back to unread.

## Shared behavior

- Validation is performed on the server for every submission.
- Use bound SQL parameters for form values and item IDs.
- HTML output is rendered by the server; form errors and read status are
  expressed in text as well as visual styling.
