"""Tests for the Steam Player Count Tracker API endpoints."""

import unittest
from unittest.mock import MagicMock

from src.api import APIApp  # type: ignore[import-not-found]


class TestAPIApp(unittest.TestCase):
    """Tests for the Steam Player Count Tracker API endpoints."""

    def setUp(self) -> None:
        """Set up a mock getter and API test client."""
        self.getter = MagicMock()

        self.api_app = APIApp(self.getter)
        self.client = self.api_app.app.test_client()

    def test_health_endpoint(self) -> None:
        """Test health endpoint."""
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["message"],
            "API is healthy",
        )

    def test_get_game_returns_tracked_game(self) -> None:
        """Test that an existing game is returned successfully."""
        self.getter.get_game_name.return_value = "Counter-Strike 2"

        response = self.client.get("/api/get_game/730")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.get_json()["data"]["game_name"],
            "Counter-Strike 2",
        )

        self.getter.get_game_name.assert_called_once_with(730)

    def test_get_game_returns_not_found(self) -> None:
        """Test that a missing game returns 404."""
        self.getter.get_game_name.return_value = None

        response = self.client.get("/api/get_game/730")

        self.assertEqual(response.status_code, 404)

    def test_get_count_returns_player_count(self) -> None:
        """Test that player count is returned successfully."""
        self.getter.get_count.return_value = 5000

        response = self.client.get("/api/get_count/730")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.get_json()["data"]["player_count"],
            5000,
        )

        self.getter.get_count.assert_called_once_with(730)

    def test_get_count_returns_not_found(self) -> None:
        """Test that unknown game returns 404."""
        self.getter.get_count.return_value = -1

        response = self.client.get("/api/get_count/730")

        self.assertEqual(response.status_code, 404)

    def test_add_game_stores_valid_game(self) -> None:
        """Test that a valid game is stored successfully."""
        self.getter.add_game.return_value = True

        response = self.client.post(
            "/api/add_game",
            json={"game_id": 730},
        )

        self.assertEqual(response.status_code, 201)

        self.getter.add_game.assert_called_once_with(730)

    def test_add_game_rejects_invalid_json(self) -> None:
        """Test that invalid JSON body is rejected."""
        response = self.client.post(
            "/api/add_game",
            data="not json",
            content_type="text/plain",
        )

        self.assertEqual(response.status_code, 400)

    def test_add_game_requires_game_id(self) -> None:
        """Test that game_id is required."""
        response = self.client.post(
            "/api/add_game",
            json={},
        )

        self.assertEqual(response.status_code, 400)

        self.getter.add_game.assert_not_called()

    def test_add_game_requires_positive_integer_id(self) -> None:
        """Test that game_id must be a positive integer."""
        response = self.client.post(
            "/api/add_game",
            json={"game_id": True},
        )

        self.assertEqual(response.status_code, 400)

        self.getter.add_game.assert_not_called()

    def test_add_game_rejects_negative_id(self) -> None:
        """Test that negative IDs are rejected."""
        response = self.client.post(
            "/api/add_game",
            json={"game_id": -1},
        )

        self.assertEqual(response.status_code, 400)

        self.getter.add_game.assert_not_called()

    def test_add_game_reports_failure(self) -> None:
        """Test that add_game failure returns 400."""
        self.getter.add_game.return_value = False

        response = self.client.post(
            "/api/add_game",
            json={"game_id": 730},
        )

        self.assertEqual(response.status_code, 400)

    def test_remove_game_success(self) -> None:
        """Test removing a tracked game."""
        self.getter.remove_game.return_value = True

        response = self.client.delete("/api/remove_game/730")

        self.assertEqual(response.status_code, 200)

        self.getter.remove_game.assert_called_once_with(730)

    def test_remove_game_reports_missing_game(self) -> None:
        """Test that removing an unknown game returns 404."""
        self.getter.remove_game.return_value = False

        response = self.client.delete("/api/remove_game/730")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
