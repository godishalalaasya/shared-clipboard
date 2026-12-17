import unittest

import app as clipboard


class SharedClipboardTests(unittest.TestCase):
    def setUp(self):
        clipboard.saved_items.clear()
        clipboard.app.config["TESTING"] = True
        self.client = clipboard.app.test_client()

    def save(self, text):
        return self.client.post("/", data={"action": "save", "text": text})

    def clear(self):
        return self.client.post("/", data={"action": "clear"})

    def test_saving_text_shows_it_on_the_page(self):
        response = self.save("Buy milk and call mom")
        page = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Buy milk and call mom", page)
        self.assertNotIn("Nothing saved yet.", page)
        self.assertEqual(clipboard.saved_items, ["Buy milk and call mom"])

    def test_saved_html_shows_as_plain_text(self):
        page = self.save("<b>not bold</b>").get_data(as_text=True)
        self.assertIn("&lt;b&gt;not bold&lt;/b&gt;", page)
        self.assertNotIn("<b>not bold</b>", page)

    def test_newest_item_comes_first(self):
        self.save("First note")
        page = self.save("Second note").get_data(as_text=True)
        self.assertEqual(clipboard.saved_items, ["Second note", "First note"])
        self.assertLess(page.index("Second note"), page.index("First note"))

    def test_empty_text_is_rejected(self):
        page = self.save("   ").get_data(as_text=True)
        self.assertIn("Please type some text before saving.", page)
        self.assertEqual(clipboard.saved_items, [])

    def test_keeps_only_the_last_five_items(self):
        for number in range(1, 7):
            self.save(f"Note {number}")
        page = self.client.get("/").get_data(as_text=True)
        self.assertEqual(
            clipboard.saved_items,
            ["Note 6", "Note 5", "Note 4", "Note 3", "Note 2"],
        )
        self.assertNotIn("Note 1", page)
        self.assertEqual(page.count('class="copy-button"'), 5)

    def test_clear_removes_all_saved_items(self):
        self.save("First note")
        self.save("Second note")
        page = self.clear().get_data(as_text=True)
        self.assertEqual(clipboard.saved_items, [])
        self.assertIn("Nothing saved yet.", page)
        self.assertNotIn('value="clear"', page)

    def test_text_at_length_limit_is_accepted(self):
        text = "a" * clipboard.MAX_TEXT_LENGTH
        page = self.save(text).get_data(as_text=True)
        self.assertEqual(clipboard.saved_items, [text])
        self.assertNotIn('class="error"', page)

    def test_text_over_length_limit_is_rejected(self):
        self.save("Short note")
        too_long = "b" * (clipboard.MAX_TEXT_LENGTH + 1)
        page = self.save(too_long).get_data(as_text=True)
        self.assertIn("That text is too long.", page)
        self.assertEqual(clipboard.saved_items, ["Short note"])


if __name__ == "__main__":
    unittest.main()
