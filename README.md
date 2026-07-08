# fitgirl-completed-mover

Tiny Docker container for a Deluge completed-download folder.

It watches `/games/_Completed`, removes `[FitGirl HV Repack]` or `[FitGirl Repack]` from each completed item name, then moves the renamed item into `/games`.

## Run

```yaml
services:
  fitgirl-completed-mover:
    image: ghcr.io/tanzatechxyz/fitgirl-completed-mover:latest
    restart: unless-stopped
    environment:
      GAMES_DIR: /games
      SCAN_INTERVAL: 30
    volumes:
      - /your/games/folder:/games
```

Example:

`/your/games/folder/_Completed/Cool Game [FitGirl Repack]` becomes `/your/games/folder/Cool Game`.

If the destination already exists, the container appends ` (2)`, ` (3)`, etc. It skips hidden dotfiles.

## Local check

```bash
python3 test_mover.py
docker build -t fitgirl-completed-mover .
```
