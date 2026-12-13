import unittest
from crash import parse


class Crash(unittest.TestCase):
    def test_offsets(self):
        text = "EXCEPTION_CODE: c0000005\nSYMBOL_NAME: App!Read+"
        self.assertEqual(parse(text+'11'), parse(text+'22'))

    def test_distinct(self):
        self.assertNotEqual(parse("FAILURE_BUCKET_ID: x"), parse("FAILURE_BUCKET_ID: y"))

    def test_missing(self):
        with self.assertRaises(ValueError):
            parse("no symbols")
