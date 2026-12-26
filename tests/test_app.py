import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import app as welcome  # noqa: E402


class AppTest(unittest.TestCase):
    def setUp(self):
        self.client = welcome.app.test_client()

    def test_index(self):
        with mock.patch.object(welcome, "WELCOME_MESSAGE", "Hello lab"):
            response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("<h1>Hello lab</h1>", response.get_data(as_text=True))

    def test_index_escapes_message(self):
        with mock.patch.object(welcome, "WELCOME_MESSAGE", "<script>x</script>"):
            body = self.client.get("/").get_data(as_text=True)
        self.assertNotIn("<script>", body)
        self.assertIn("&lt;script&gt;", body)

    def test_healthz(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")


if __name__ == "__main__":
    unittest.main()
