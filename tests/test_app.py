import sqlite3
import tempfile
import unittest
from pathlib import Path

from app import create_app


class ReadingListTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "reading-list.sqlite3"
        self.app = create_app(
            {"TESTING": True, "DATABASE": self.database}
        )
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def get_items(self):
        with sqlite3.connect(self.database) as connection:
            return connection.execute(
                """
                SELECT id, title, url, is_read
                FROM reading_items
                ORDER BY created_at DESC, id DESC
                """
            ).fetchall()

    def test_empty_list_shows_add_guidance(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("Your reading list is empty", response.text)
        self.assertIn('name="title"', response.text)
        self.assertEqual(self.get_items(), [])

    def test_adds_items_with_and_without_urls_and_shows_newest_first(self):
        first = self.client.post(
            "/items",
            data={"title": "First book", "url": ""},
        )
        second = self.client.post(
            "/items",
            data={"title": "Second book", "url": "https://example.org/book"},
        )

        self.assertEqual(first.status_code, 303)
        self.assertEqual(second.status_code, 303)
        response = self.client.get("/")

        self.assertLess(
            response.text.index("Second book"),
            response.text.index("First book"),
        )
        self.assertEqual(
            [(row[1], row[2]) for row in self.get_items()],
            [
                ("Second book", "https://example.org/book"),
                ("First book", None),
            ],
        )

    def test_accepts_http_and_https_urls_as_clickable_current_tab_links(self):
        for title, url in (
            ("HTTP link", "http://example.org/book"),
            ("HTTPS link", "https://example.org/book"),
        ):
            with self.subTest(url=url):
                response = self.client.post(
                    "/items",
                    data={"title": title, "url": url},
                )
                self.assertEqual(response.status_code, 303)

        page = self.client.get("/")

        self.assertIn('href="http://example.org/book"', page.text)
        self.assertIn('href="https://example.org/book"', page.text)
        self.assertNotIn('target="_blank"', page.text)

    def test_trims_title_before_saving(self):
        response = self.client.post(
            "/items",
            data={"title": "  Read this  ", "url": ""},
        )

        self.assertEqual(response.status_code, 303)
        self.assertEqual(self.get_items()[0][1], "Read this")

    def test_rejects_blank_title_and_preserves_submitted_values(self):
        response = self.client.post(
            "/items",
            data={"title": "   ", "url": "https://example.org/book"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("Enter a title", response.text)
        self.assertIn('value="   "', response.text)
        self.assertIn('value="https://example.org/book"', response.text)
        self.assertEqual(self.get_items(), [])

    def test_rejects_invalid_urls_and_preserves_form_values_without_inserting(self):
        invalid_urls = (
            "ftp://example.org/book",
            "https:///missing-host",
            "https://example.org:invalid/book",
            " https://example.org/book",
            "https://example.org/book ",
            "https://example.org/a b",
        )

        for url in invalid_urls:
            with self.subTest(url=url):
                response = self.client.post(
                    "/items",
                    data={"title": "Keep this title", "url": url},
                )

                self.assertEqual(response.status_code, 400)
                self.assertIn("Enter a valid HTTP or HTTPS URL", response.text)
                self.assertIn('value="Keep this title"', response.text)
                self.assertEqual(len(self.get_items()), 0)

    def test_blank_and_whitespace_only_urls_are_optional(self):
        for index, url in enumerate(("", "   "), start=1):
            with self.subTest(url=url):
                response = self.client.post(
                    "/items",
                    data={"title": f"Optional URL {index}", "url": url},
                )
                self.assertEqual(response.status_code, 303)

        self.assertEqual([row[2] for row in self.get_items()], [None, None])

    def test_duplicate_items_are_saved_separately(self):
        data = {"title": "Repeated item", "url": "https://example.org/repeat"}

        for _ in range(2):
            response = self.client.post("/items", data=data)
            self.assertEqual(response.status_code, 303)

        self.assertEqual(len(self.get_items()), 2)

    def test_marking_one_item_read_preserves_other_item_statuses(self):
        for title in ("First item", "Second item"):
            self.client.post("/items", data={"title": title, "url": ""})

        items_before = self.get_items()
        item_to_read = items_before[0]
        response = self.client.post(f"/items/{item_to_read[0]}/read")

        self.assertEqual(response.status_code, 303)
        items_after = self.get_items()
        self.assertEqual(items_after[0][3], 1)
        self.assertEqual(items_after[1][3], 0)

        page = self.client.get("/")
        self.assertIn("Read", page.text)
        self.assertIn("Unread", page.text)

    def test_mark_read_is_idempotent_and_has_no_reverse_action(self):
        self.client.post("/items", data={"title": "One-way item", "url": ""})
        item_id = self.get_items()[0][0]

        self.assertEqual(self.client.post(f"/items/{item_id}/read").status_code, 303)
        self.assertEqual(self.client.post(f"/items/{item_id}/read").status_code, 303)

        item = self.get_items()[0]
        self.assertEqual(item[3], 1)
        page = self.client.get("/")
        self.assertIn("Read", page.text)
        self.assertNotIn(f'action="/items/{item_id}/read"', page.text)

    def test_mark_read_returns_not_found_for_unknown_item(self):
        response = self.client.post("/items/999/read")

        self.assertEqual(response.status_code, 404)

    def test_items_and_read_status_survive_application_recreation(self):
        self.client.post("/items", data={"title": "Persistent item", "url": ""})
        item_id = self.get_items()[0][0]
        self.client.post(f"/items/{item_id}/read")

        restarted_app = create_app(
            {"TESTING": True, "DATABASE": self.database}
        )
        response = restarted_app.test_client().get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("Persistent item", response.text)
        self.assertIn("Read", response.text)
        self.assertEqual(self.get_items()[0][3], 1)


if __name__ == "__main__":
    unittest.main()
