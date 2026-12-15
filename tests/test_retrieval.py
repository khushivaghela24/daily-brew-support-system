import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from services import retrieval


class RetrievalTests(unittest.TestCase):
    def test_single_intents(self):
        cases = {
            "Cold-brew ratio at home?": "002",
            "How long will opened cold brew keep?": "001",
            "Keeping coffee beans fresh?": "001",
            "Caffeine per instant cup?": "005",
            "Cost of instant coffee?": "007",
            "Classic cold brew price?": "006",
            "Credit cards accepted?": "011",
            "Can I cancel before dispatch?": "013",
            "My bottle is leaking!": "014",
            "Free shipping threshold?": "012",
            "Cash on delivery?": "011",
            "How long does delivery take?": "004",
            "How do I make pancakes?": "016",
            "Who won the cricket match?": "016",
            "Who won last night?": "016",
            "How do I open a support ticket?": "016",
            "Where were these beans grown?": "016",
        }
        for question, suffix in cases.items():
            with self.subTest(question=question):
                self.assertEqual([m.id for m in retrieval.retrieve(question)],
                                 ["kb-" + suffix])

    def test_hinglish(self):
        for question, suffix in [
            ("Kholne ke baad cold brew KITNE din?", "001"),
            ("Cold brew kaise banayein?", "002"),
            ("Instant coffee kaise banaye?", "009"),
            ("Mera order kab aayega?", "004"),
            ("Paise wapas kab milenge?", "015"),
            ("Order cancel karna hai", "013"),
        ]:
            self.assertEqual(retrieval.retrieve(question)[0].id, "kb-" + suffix)

    def test_medical_priority_and_cap(self):
        for concern in ("pregnant", "heart disease", "medication", "diabetes"):
            q = f"{concern}: caffeine, refund, cancellation, payment, UPI"
            matches = retrieval.retrieve(q)
            self.assertEqual(matches[0].id, "kb-003")
            self.assertEqual(len(matches), 3)
            self.assertEqual(matches, retrieval.retrieve(q))
            self.assertEqual(matches, sorted(matches, key=lambda m: (-m.score, m.id)))

    def test_original_json(self):
        match, = retrieval.retrieve("How should I store beans?")
        raw = (retrieval.KB_DIR / "kb-001.json").read_bytes().decode()
        self.assertEqual(match.raw, raw)
        self.assertEqual(json.loads(raw), dict(id=match.id, topic=match.topic,
                                              text=match.text))

    def test_invalid_input(self):
        for value in ("", "   ", None, 42):
            with self.assertRaises(ValueError):
                retrieval.retrieve(value)

    def test_missing_data(self):
        with tempfile.TemporaryDirectory(dir=retrieval.KB_DIR.parent) as tmp:
            folder = Path(tmp) / "kb"
            with patch.object(retrieval, "KB_DIR", folder):
                with self.assertRaises(FileNotFoundError):
                    retrieval.retrieve("Coffee?")
                folder.mkdir()
                with self.assertRaises(ValueError):
                    retrieval.retrieve("Coffee?")
                entry = folder / "example.json"
                entry.write_text('{"id":"x","topic":"orders","text":"x"}')
                with self.assertRaisesRegex(ValueError, "kb-003"):
                    retrieval.retrieve("Heart problems")
                entry.write_text("{}")
                with self.assertRaises(ValueError):
                    retrieval.retrieve("Coffee?")
