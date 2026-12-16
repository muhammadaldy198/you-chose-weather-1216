import unittest

from main import TEXT


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(TEXT) <= 179)
        self.assertTrue(TEXT.strip())

    def test_receipt_chain(self):
        for anchor in ("2:11 a.m.", "$96", "fog machine", "$41", "$900", "landlord"):
            self.assertIn(anchor, TEXT)

    def test_punch_last(self):
        self.assertTrue(TEXT.endswith("you chose weather."))

    def test_no_stock_cluster(self):
        for banned in ("haunted doll", "fraud", "impulse", "savings"):
            self.assertNotIn(banned, TEXT.lower())


if __name__ == "__main__":
    unittest.main()
