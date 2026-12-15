"""Offline Streamlit interactions with a temporary support snapshot."""
import json
import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

import optimized
from services import database, llm_client
from views import analytics

ROOT = Path(__file__).resolve().parents[1]


def labeled(widgets, label):
    return next(widget for widget in widgets if widget.label == label)


class WebTests(unittest.TestCase):
    def setUp(self):
        self.temp = Path(self.enterContext(TemporaryDirectory()))
        self.request = self.enterContext(patch.object(optimized, "call_llm"))
        self.answer = self.enterContext(patch.object(
            optimized, "answer", wraps=optimized.answer))
        self.app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
        self.assertFalse(self.app.exception)
        self.answer.assert_not_called()

    def navigate(self, name):
        self.app.sidebar.radio[0].set_value(name).run()
        self.assertFalse(self.app.exception)

    def desk(self):
        for name in ("orders.csv", "tickets.csv", "shipment_dates.csv"):
            shutil.copyfile(database.DATA / name, self.temp / name)
        path = database.initialize(self.temp)
        self.enterContext(patch.object(database, "DB", path))
        self.navigate("Support Desk")
        return self.app

    def test_navigation_and_metrics(self):
        app = self.desk()
        self.assertEqual(len(app.metric), 6)
        self.navigate("Performance Analytics")
        data = json.loads((ROOT / "eval" / "summary.json").read_text())
        self.assertEqual(app.metric[0].value,
                         f"{data['comparison']['input_reduction_pct']:.2f}%")
        self.assertEqual(len(app.table), 1)
        self.assertTrue(any("Q09" in t.value for t in app.text))
        self.assertTrue(any("Q12" in t.value for t in app.text))
        self.navigate("Brew Buddy")
        self.answer.assert_not_called()
        self.request.assert_not_called()

    def test_chat(self):
        app = self.app
        app.chat_input[0].set_value("Where is my order?").run()
        self.assertFalse(app.exception)
        self.assertTrue(any("0 input tokens" in t.value for t in app.caption))
        self.request.assert_not_called()
        self.request.return_value = ("Coffee answer", 31, 9)
        app.chat_input[0].set_value("How do I store cold brew?").run()
        app.run()
        self.navigate("Performance Analytics")
        self.navigate("Brew Buddy")
        self.assertEqual(len(app.chat_message), 4)
        self.assertEqual(app.text[-1].value, "Coffee answer")
        app.button[0].click().run()
        self.assertFalse(app.chat_message)
        self.assertEqual(self.answer.call_count, 2)
        self.request.assert_called_once()

    def test_errors_and_starter(self):
        app = self.app
        app.chat_input[0].set_value("   ").run()
        self.answer.assert_not_called()
        self.request.side_effect = llm_client.LLMError("private detail")
        app.button[2].click().run()
        self.assertNotIn("private detail", app.warning[0].value)
        self.answer.return_value = {"answer": ""}
        app.chat_input[0].set_value("Hello").run()
        self.assertEqual(len(app.warning), 2)
        self.request.assert_called_once()

    def test_search(self):
        app = self.desk()
        for key in ("", "UNKNOWN", "9876500011", "DB10231", "DL883201"):
            labeled(app.text_input, "Customer phone, order ID or AWB").set_value(key)
            labeled(app.button, "Find orders").click().run()
            self.assertFalse(app.exception)
            if key in ("", "UNKNOWN"):
                self.assertGreater(len(app.info), 1)
            else:
                self.assertTrue(any("DB10231" in t.value for t in app.text))
        app.checkbox[1].check().run()
        self.assertTrue(any("DB10231" in t.value for t in app.text))

    def test_drafts(self):
        app = self.desk()
        original = app.text_area[0].value
        app.text_area[0].set_value("Edited reply").run()
        app.radio[0].set_value("T504").run()
        self.assertNotEqual(app.text_area[0].value, "Edited reply")
        app.radio[0].set_value("T503").run()
        self.assertEqual(app.text_area[0].value, "Edited reply")
        self.navigate("Brew Buddy")
        self.navigate("Support Desk")
        self.assertEqual(app.text_area[0].value, "Edited reply")
        labeled(app.button, "Reset to suggestion").click().run()
        self.assertEqual(app.text_area[0].value, original)

    def test_filters(self):
        app = self.desk()
        app.selectbox[2].set_value(2).run()
        labeled(app.text_input, "Ticket ID").set_value("T501").run()
        self.assertEqual(app.radio[0].value, "T501")
        app.selectbox[1].set_value("email").run()
        self.assertFalse(app.text_area)
        labeled(app.text_input, "Ticket ID").set_value("").run()
        app.selectbox[0].set_value("packed").run()
        app.checkbox[0].check().run()
        self.assertFalse(app.text_area)
        self.assertFalse(app.exception)

    def test_missing_files(self):
        with patch.object(database, "DB", self.temp / "absent.sqlite3"):
            self.navigate("Support Desk")
            self.assertIn("scripts.init_database", self.app.code[0].value)
            self.assertFalse(database.DB.exists())
        with patch.object(analytics, "EVAL", self.temp):
            self.navigate("Performance Analytics")
            self.assertTrue(self.app.warning)
            (self.temp / "summary.json").write_text("{")
            self.app.run()
            self.assertTrue(self.app.warning)
            self.assertFalse(self.app.exception)
