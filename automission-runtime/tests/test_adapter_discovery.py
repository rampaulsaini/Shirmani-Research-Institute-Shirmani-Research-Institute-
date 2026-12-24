import os
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import connectors


class AdapterDiscoveryTests(unittest.TestCase):
    def test_configured_adapter_candidates_are_channel_scoped_and_unverified(self):
        module = types.ModuleType("adapters.test_feed")
        module.health = lambda: True
        module.discover = lambda: [{
            "title": "Writing research opportunity",
            "url": "https://example.test/opportunity/1",
            "evidence_url": "https://example.test/evidence/1",
            "channel": "economic_vision",
        }]
        module.prepare = lambda item: item
        module.execute = lambda item: {"status": "PLANNED"}
        with patch.dict(os.environ, {"AUTOMISSION_FREELANCING_ADAPTER": "adapters.test_feed"}), \
             patch.object(connectors, "CHANNELS", ("freelancing",)), \
             patch.object(connectors, "ALLOWED_ADAPTERS", ("adapters.test_feed",)), \
             patch.dict(sys.modules, {"adapters.test_feed": module}):
            result = connectors.discover_all()

        self.assertEqual(result["status"]["freelancing"], "CANDIDATES_FOUND")
        self.assertEqual(len(result["items"]), 1)
        self.assertEqual(result["items"][0]["channel"], "freelancing")
        self.assertEqual(result["items"][0]["source"], "adapter:adapters.test_feed")
        self.assertEqual(result["items"][0]["evidence_url"], "https://example.test/evidence/1")

    def test_unconfigured_adapter_is_reported_without_candidates(self):
        with patch.object(connectors, "CHANNELS", ("freelancing",)), \
             patch.dict(os.environ, {}, clear=True):
            result = connectors.discover_all()

        self.assertEqual(result, {
            "items": [],
            "status": {"freelancing": "NOT_CONFIGURED"},
        })


    def test_configured_adapter_is_rejected_when_allowlist_is_empty(self):
        module = types.ModuleType("adapters.unapproved")
        module.health = lambda: True
        module.discover = lambda: []
        module.prepare = lambda item: item
        module.execute = lambda item: {"status": "PLANNED"}
        with patch.dict(os.environ, {"AUTOMISSION_FREELANCING_ADAPTER": "adapters.unapproved"}, clear=True), \
             patch.object(connectors, "CHANNELS", ("freelancing",)), \
             patch.object(connectors, "ALLOWED_ADAPTERS", ()), \
             patch.dict(sys.modules, {"adapters.unapproved": module}):
            result = connectors.discover_all()

        self.assertEqual(result["items"], [])
        self.assertIn("not explicitly allowlisted", result["status"]["freelancing"])

    def test_invalid_adapter_discovery_shape_fails_closed_and_is_reported(self):
        module = types.ModuleType("adapters.bad_feed")
        module.health = lambda: True
        module.discover = lambda: {"not": "a list"}
        module.prepare = lambda item: item
        module.execute = lambda item: {"status": "PLANNED"}
        with patch.dict(os.environ, {"AUTOMISSION_FREELANCING_ADAPTER": "adapters.bad_feed"}), \
             patch.object(connectors, "CHANNELS", ("freelancing",)), \
             patch.object(connectors, "ALLOWED_ADAPTERS", ("adapters.bad_feed",)), \
             patch.dict(sys.modules, {"adapters.bad_feed": module}):
            result = connectors.discover_all()

        self.assertEqual(result["items"], [])
        self.assertTrue(result["status"]["freelancing"].startswith("ERROR:"))

if __name__ == "__main__":
    unittest.main()
