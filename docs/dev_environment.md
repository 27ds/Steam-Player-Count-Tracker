# Development environment

The development environment is provided by a Docker Compose stack.

## Database connection

The backend connects to a PostgreSQL database.

The `tracked_games` table is created automatically on the first API request.
Database credentials must not be committed to the repository.

## API endpoints

- `GET /api/get_game/<game_id>` — Returns stored information about a tracked game.
- `POST /api/add_game` — Adds a game to tracking.
- `DELETE /api/remove_game/<game_id>` — Removes a game from tracking.
- `GET /api/get_count/<game_id>` — Returns the current player count.

## Linting and formatting

- Pyrefly
- Ruff

## Documentation tools

- Markdown
- Mermaid

## Git branch prefixes

- feat/
- doc/
- fix/
- test/
- build/
- enh/

## Naming convention

- Snake case
