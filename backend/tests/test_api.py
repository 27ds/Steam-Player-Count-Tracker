"""Tests for the Steam Player Count Tracker API endpoints."""

import unittest
from unittest.mock import MagicMock, patch

from src.api import APIApp


class TestAPIApp(unittest.TestCase):
    """Tests for the Steam Player Count Tracker API endpoints."""

    def setUp(self) -> None:
        """Set up a mock database adapter and API test client."""
        self.db_adapter = MagicMock()
        self.api_app = APIApp(self.db_adapter)
        self.client = self.api_app.app.test_client()

    def test_get_game_returns_tracked_game(self) -> None:
        """Test that a tracked game is returned successfully."""
        self.db_adapter.get_game.return_value = {
            "game_id": 730,
            "game_name": "Counter-Strike 2",
        }

        response = self.client.get("/api/get_game/730")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["data"]["game_name"],
            "Counter-Strike 2",
        )

    @patch("src.api.SteamClient.get_game_name", return_value="Counter-Strike 2")
    def test_add_game_stores_valid_game(self, _get_game_name: MagicMock) -> None:
        """Test that a valid game is stored successfully."""
        self.db_adapter.add_game.return_value = True

        response = self.client.post("/api/add_game", json={"game_id": 730})

        self.assertEqual(response.status_code, 201)
        self.db_adapter.add_game.assert_called_once_with(730, "Counter-Strike 2")

    @patch("src.api.SteamClient.get_game_name", return_value="Counter-Strike 2")
    def test_add_game_rejects_duplicate(self, _get_game_name: MagicMock) -> None:
        """Test that a duplicate game is rejected successfully."""
        self.db_adapter.add_game.return_value = False

        response = self.client.post("/api/add_game", json={"game_id": 730})

        self.assertEqual(response.status_code, 409)

    def test_add_game_requires_positive_integer_id(self) -> None:
        """Test that game IDs must be positive integers, excluding booleans."""
        response = self.client.post("/api/add_game", json={"game_id": True})

        self.assertEqual(response.status_code, 400)
        self.db_adapter.add_game.assert_not_called()

    def test_remove_game_reports_missing_game(self) -> None:
        """Test that removing an untracked game returns not found."""
        self.db_adapter.remove_game.return_value = False

        response = self.client.delete("/api/remove_game/730")

        self.assertEqual(response.status_code, 404)

    @patch("src.api.SteamClient.get_current_player_count", return_value=5000)
    def test_get_count_returns_live_player_count(
        self, _get_current_player_count: MagicMock
    ) -> None:
        """Test that the live player count is returned successfully."""
        self.db_adapter.get_game.return_value = {
            "game_id": 730,
            "game_name": "Counter-Strike 2",
        }

        response = self.client.get("/api/get_count/730")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["data"]["player_count"], 5000)


if __name__ == "__main__":
    unittest.main()
