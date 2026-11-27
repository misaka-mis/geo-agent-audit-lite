import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import geo_lite


class TestGeoLite(unittest.TestCase):
    def test_soft_404_detection(self) -> None:
        self.assertEqual(geo_lite.classify_probe("/llms.txt", 200, "text/html; charset=utf-8", "<html><body>404</body></html>"), "soft_404_html")
        self.assertEqual(geo_lite.classify_probe("/robots.txt", 200, "text/plain", "User-agent: *\nDisallow: /admin"), "verified_robots")
        self.assertEqual(geo_lite.classify_probe("/.well-known/mcp.json", 200, "application/json", '{"mcpServers":{}}'), "verified_json")


if __name__ == "__main__":
    unittest.main()
