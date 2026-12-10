#!/usr/bin/env python3
"""Application main file of Steam Player Count Tracker."""

import datetime
import logging
import signal
import threading
import tomllib
from pathlib import Path
from types import FrameType

from api import APIApp
from db_client import DBClient
from steam_client import SteamClient

logger = logging.getLogger(__name__)
stop_event = threading.Event()


def handle_sigterm(_signum: int, _frame: FrameType | None) -> None:
    """Set stop_event to exit while loop."""
    stop_event.set()


def db_feader_worker(db: DBClient, interval_seconds: int) -> None:
    """Runns in a interval and add data to db."""
    logger.info("Start chrown job do add data every %s s.", interval_seconds)
    while not stop_event.is_set():
        stored_games_ids = get_stored_game_ids(db)

        # use same timestamp vo avoid diffrent colums
        time_stamp = datetime.datetime.now(datetime.UTC)
        for game_id in stored_games_ids:
            current_player_count = SteamClient.get_current_player_count(game_id)
            db.add_data(game_id, current_player_count, time_stamp)
            logger.info(
                "Add Game: %s, current player: %s", game_id, current_player_count
            )

            # 1s timeout to avoid "HTTP 429 (Too Many Requests)"
            if stop_event.wait(timeout=1):
                break

        if stop_event.wait(timeout=interval_seconds):
            break


def get_stored_game_ids(db: DBClient) -> list[int]:
    """Returns game_ids as list."""
    stored_games: list[int] = []
    for game in db.get_games():
        stored_games.append(int(game["game_id"]))
    return stored_games


def add_new_game(db: DBClient, game_id: int) -> None:
    """Add a new game to db and get name."""
    stored_games = get_stored_game_ids(db)
    if game_id in stored_games:
        logger.info("Game %s is already in db.", game_id)
        return

    game_name: str = SteamClient.get_game_name(game_id)
    db.add_game(game_id, game_name)


class HandleAPI:
    """Callback functions from API."""

    def __init__(self, db: DBClient) -> None:
        self.db = db

    def get_game(self, game_id: int) -> str:
        """Returns the game name."""
        for game in self.db.get_games():
            if game_id == int(game["game_id"]):
                return str(game["game_name"])
        return ""


def main() -> None:
    """Init programm."""
    signal.signal(signal.SIGTERM, handle_sigterm)
    signal.signal(signal.SIGINT, handle_sigterm)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    logger.info("Start Steam Player Count Tracker")

    script_dir = Path(__file__).resolve().parent
    config_path = script_dir.parent / "config.toml"

    with open(config_path, "rb") as config_file:
        config = tomllib.load(config_file)
    logger.info("Read Config")

    db = DBClient()
    logger.info("DB connectet")

    if config["games"]["init_default_list"]:
        logger.info("load_default_games")

        for game_id in config["games"]["default_game_id_list"]:
            add_new_game(db, game_id)
        logger.info(
            "sucsecflly addet %s games", len(config["games"]["default_game_id_list"])
        )

    threading.Thread(
        target=db_feader_worker,
        args=(
            db,
            config["update_intervall"],
        ),
        daemon=True,
    ).start()

    handle_api = HandleAPI(db)
    api = APIApp(handle_api.get_game)
    api.app.run(host="0.0.0.0", port=5000, debug=True)


if __name__ == "__main__":
    main()
