import unittest
from agent import find_matches

class AgentTests(unittest.TestCase):
    def setUp(self):
        self.lost = {
            "id": 1, "status": "Lost", "title": "Black wallet",
            "description": "Small black leather wallet with student card",
            "category": "Wallet", "location": "Library", "date_reported": "2026-12-07",
            "is_closed": 0
        }
        self.found = {
            "id": 2, "status": "Found", "title": "Dark leather wallet",
            "description": "Black leather wallet found near library entrance",
            "category": "Wallet", "location": "Library entrance", "date_reported": "2026-12-07",
            "is_closed": 0
        }

    def test_matching_finds_opposite_report(self):
        result = find_matches(self.lost, [self.lost, self.found])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["id"], 2)

    def test_same_type_is_not_returned(self):
        result = find_matches(self.lost, [self.lost])
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()
