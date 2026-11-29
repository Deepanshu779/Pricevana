import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from app import create_app


class PricevanaV2ApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

    def test_v2_health(self):
        response = self.client.get("/api/v2/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["api_version"], "v2")
        self.assertEqual(response.get_json()["data_policy"], "verified_sources_only")

    def test_retailers_are_explicitly_unconfigured(self):
        response = self.client.get("/api/v2/retailers")
        self.assertEqual(response.status_code, 200)
        retailers = response.get_json()["retailers"]
        self.assertEqual(len(retailers), 5)
        self.assertTrue(all(item["status"] == "not_configured" for item in retailers))

    def test_search_requires_json(self):
        response = self.client.post("/api/v2/search", data="not-json", content_type="text/plain")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json()["error"]["code"], "INVALID_JSON")

    def test_search_requires_query(self):
        response = self.client.post("/api/v2/search", json={"query": "  "})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json()["error"]["code"], "QUERY_REQUIRED")

    def test_search_rejects_long_query(self):
        response = self.client.post("/api/v2/search", json={"query": "x" * 161})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json()["error"]["code"], "QUERY_TOO_LONG")

    def test_search_does_not_return_demo_products_as_live_data(self):
        response = self.client.post("/api/v2/search", json={"query": "laptop"})
        self.assertEqual(response.status_code, 503)
        data = response.get_json()
        self.assertEqual(data["error"]["code"], "SEARCH_NOT_CONFIGURED")
        self.assertEqual(data["results"], [])


if __name__ == "__main__":
    unittest.main()
