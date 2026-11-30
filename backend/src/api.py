"""Flask API endpoints for the Steam Player Count Tracker."""

from flask import Flask, Response, jsonify

from db_client import DBClient
from steam_client import SteamClient


class APIApp:
    """Flask API application."""

    def __init__(self, db_client: DBClient | None = None) -> None:
        self.app = Flask(__name__)

        self.db_client = db_client if db_client is not None else DBClient()
        self.steam_client = SteamClient()

        self.app.add_url_rule(
            "/api/get_game/<int:game_id>",
            "get_game",
            self.get_game,
            methods=["GET"],
        )

        self.app.add_url_rule(
            "/api/add_game",
            "add_game",
            self.add_game,
            methods=["POST"],
        )

        self.app.add_url_rule(
            "/api/remove_game/<int:game_id>",
            "remove_game",
            self.remove_game,
            methods=["DELETE"],
        )

        self.app.add_url_rule(
            "/api/get_count/<int:game_id>",
            "get_count",
            self.get_count,
            methods=["GET"],
        )

        self.app.add_url_rule(
            "/api/health",
            "health",
            self.health,
            methods=["GET"],
        )

    def health(self) -> Response:
        """Health check endpoint."""
        return jsonify(
            {
                "status": "success",
                "message": "API is healthy",
            }
        )

    def get_game(self, game_id: int) -> Response | tuple[Response, int]:
        """Return game information."""
        game_name = SteamClient.get_game_name(game_id)

        if game_name == "":
            return jsonify(
                {
                    "status": "error",
                    "message": "Game not found",
                    "game_id": game_id,
                }
            ), 404

        return jsonify(
            {
                "status": "success",
                "data": {
                    "game_id": game_id,
                    "game_name": game_name,
                },
            }
        )

    def get_count(self, game_id: int) -> Response | tuple[Response, int]:
        """Return player count."""
        # pyrefly: ignore[missing-attribute]
        player_count = SteamClient.get_current_player(game_id)

        if player_count == -1:
            return jsonify(
                {
                    "status": "error",
                    "message": "Game not found",
                    "game_id": game_id,
                }
            ), 404

        return jsonify(
            {
                "status": "success",
                "data": {
                    "game_id": game_id,
                    "player_count": player_count,
                },
            }
        )

    def add_game(self) -> Response:
        """Placeholder for adding a game."""
        return jsonify(
            {
                "status": "success",
                "message": "add_game endpoint",
            }
        )

    def remove_game(self, game_id: int) -> Response:
        """Placeholder for removing a game."""
        return jsonify(
            {
                "status": "success",
                "message": f"remove_game endpoint for {game_id}",
            }
        )


if __name__ == "__main__":
    api = APIApp()
    api.app.run(host="127.0.0.1", port=5000, debug=True)
