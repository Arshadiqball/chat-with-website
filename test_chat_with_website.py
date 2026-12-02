import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import chat_with_website as m
class T(unittest.TestCase):
    def test_cites_url(self):
        site = m.SiteChat()
        site.add("https://example.com/a", "Billing is annual.")
        site.add("https://example.com/b", "Install with pip install demo.")
        hit = site.ask("How to install?")
        self.assertEqual(hit["url"], "https://example.com/b")
    def test_http_rejected(self):
        with self.assertRaises(ValueError):
            m.SiteChat().add("http://example.com", "text here")
    def test_miss(self):
        site = m.SiteChat(); site.add("https://example.com/a", "Billing is annual.")
        with self.assertRaises(LookupError):
            site.ask("kubernetes sidecar")
