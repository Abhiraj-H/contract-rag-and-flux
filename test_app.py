from io import BytesIO
import unittest
from unittest.mock import patch
from app import app
from retrieval import passages


class ContractSearch(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_passages(self):
        self.assertEqual(passages("one\n\ntwo"), ["one", "two"])
        self.assertEqual([len(x) for x in passages("x"*600)], [500, 150])

    def test_bad_files(self):
        for file, raw in [("x.pdf", b"no"), ("a.txt", b"\xff"), ("a.txt", b"x"*65537)]:
            r = self.client.post("/api/rag", data={"query": "salary", "document": (BytesIO(raw), file)})
            self.assertEqual(r.status_code, 400)

    @patch("app.generate")
    @patch("app.retrieve", return_value=[{"passage": 2, "text": "Example"}])
    def test_upload_and_sample_are_isolated(self, search, generate):
        r = self.client.post("/api/rag", data={"query": "pay", "document": (BytesIO(b"Example"), "a.txt")})
        search.assert_called_once_with("pay", "Example")
        generate.assert_not_called()
        self.assertEqual(r.json["sources"][0]["passage"], 2)
        generate.return_value = "See [P2]"
        r = self.client.post("/api/rag", json={"query": "pay", "token": "mock"})
        search.assert_called_with("pay", None)
        self.assertIn("[P2] Example", generate.call_args.args[-1])
        self.assertEqual(r.json["answer"], "See [P2]")
