"""Flask API endpoints for the Steam Player Count Tracker."""

from flask import Flask, Response, jsonify, request


class APIApp:
    """Flask API application."""

    def __init__(self, getter) -> None:
        self.app = Flask(__name__)
        self.getter = getter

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
        return jsonify({
            "status": "success",
            "message": "API is healthy",
        })

    def get_game(self, game_id: int) -> Response | tuple[Response, int]:
        """Return game information."""
        game_name = self.getter.get_game_name(game_id)

        if not game_name:
            return jsonify({
                "status": "error",
                "message": "Game not found",
                "game_id": game_id,
            }), 404

        return jsonify({
            "status": "success",
            "data": {
                "game_id": game_id,
                "game_name": game_name,
            },
        })

    def get_count(self, game_id: int) -> Response | tuple[Response, int]:
        """Return current player count."""
        player_count = self.getter.get_count(game_id)

        if player_count == -1:
            return jsonify({
                "status": "error",
                "message": "Game not found",
                "game_id": game_id,
            }), 404

        return jsonify({
            "status": "success",
            "data": {
                "game_id": game_id,
                "player_count": player_count,
            },
        })

    def add_game(self) -> Response | tuple[Response, int]:
        """Add a game."""
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Invalid JSON body",
            }), 400

        game_id = data.get("game_id")

        if type(game_id) is not int or game_id <= 0:
            return jsonify({
                "status": "error",
                "message": "Valid game_id is required",
            }), 400

        success = self.getter.add_game(game_id)

        if not success:
            return jsonify({
                "status": "error",
                "message": "Could not add game",
                "game_id": game_id,
            }), 400

        return jsonify({
            "status": "success",
            "message": "Game added successfully",
            "game_id": game_id,
        }), 201

    def remove_game(self, game_id: int) -> Response | tuple[Response, int]:
        """Remove a game."""
        success = self.getter.remove_game(game_id)

        if not success:
            return jsonify({
                "status": "error",
                "message": "Could not remove game",
                "game_id": game_id,
            }), 404

        return jsonify({
            "status": "success",
            "message": "Game removed successfully",
            "game_id": game_id,
        })
