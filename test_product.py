import unittest
from pathlib import Path


class TestBilingualInvoiceStudio(unittest.TestCase):
    def setUp(self):
        self.html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")

    def test_zero_external_cdn_dependencies(self):
        self.assertNotIn("http://", self.html)
        self.assertNotIn("https://", self.html)

    def test_core_features_present(self):
        for token in (
            "toggleLang",
            "toggleTheme",
            "exportJson",
            "importJson",
            "deposit-pct",
            "t-deposit",
            "t-balance",
            "window.print()",
            "@media print",
            "escapeHtml",
            "localStorage",
        ):
            self.assertIn(token, self.html)

    def test_multi_currency_options(self):
        for cur in ("USD", "EUR", "GBP", "HKD", "CNY"):
            self.assertIn(f'value="{cur}"', self.html)


if __name__ == "__main__":
    unittest.main()
