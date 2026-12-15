import unittest

from services.intent_router import order_reply


class RouterTests(unittest.TestCase):
    def test_status_and_delay(self):
        for question in ("Track my parcel please", "Where's my order?",
                         "Why is my order delayed?", "My order hasn't arrived",
                         "Has my order shipped?", "Order status?"):
            with self.subTest(question=question):
                reply = order_reply(question)
                self.assertIn("order number", reply)
                self.assertIn("support team", reply)

    def test_frustration(self):
        reply = order_reply("Where is my order? This service is terrible!")
        self.assertIn("sorry", reply)
        self.assertNotIn("transferred", reply)
        self.assertNotIn("created", reply)

    def test_arrival(self):
        for question in ("When will my package arrive?", "Mera order kab aayega?",
                         "Mera order kab deliver hoga?", "What's my order ETA?"):
            with self.subTest(question=question):
                reply = order_reply(question)
                self.assertIn("3–7 business days", reply)
                self.assertIn("pin code", reply.lower())
                self.assertIn("order number", reply)

    def test_hinglish(self):
        self.assertIn("madad", order_reply("Mera order kahan hai?"))

    def test_ambiguous_and_mixed(self):
        for question in (
            "How do I cancel my order?", "Where is my order refund?",
            "How long does shipping take?", "What are my delivery charges?",
            "My order arrived damaged", "Track my order and check payment",
            "Where is my order? Is caffeine safe during pregnancy?",
            "My order status and heart medication", "My order?",
            "How do I order?", "Where is my order and how do I store beans?",
            "When will my order arrive if I order today?",
            "My order was shipped", "Where is my delivery policy?",
            "What is my order number?", "Where is my order ID?",
        ):
            with self.subTest(question=question):
                self.assertIsNone(order_reply(question))
