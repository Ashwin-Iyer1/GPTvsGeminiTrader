import importlib
import unittest
from unittest.mock import patch
from selection import parse_symbols


class SelectionTests(unittest.TestCase):
    def test_commas_and_classes(self):
        self.assertEqual(parse_symbols('["AAPL","BRK.B", "BF-B", "AAPL"]'), ['AAPL', 'BRK.B', 'BF-B'])

    def test_reject_invalid(self):
        for text in ['', 'AAPL 123', 'AAPL; DROP TABLE']:
            with self.assertRaises(ValueError):
                parse_symbols(text)

    def test_universe(self):
        with self.assertRaises(ValueError):
            parse_symbols('FAKE', {'AAPL'})

    def test_entrypoints_and_adapters_have_no_import_connections(self):
        with patch('socket.socket', side_effect=AssertionError('Network access during import')):
            for name in ['main', 'manual', 'chatGPT', 'Gemini', 'News', 'stockdata', 'script']:
                importlib.import_module(name)


if __name__ == '__main__':
    unittest.main()
