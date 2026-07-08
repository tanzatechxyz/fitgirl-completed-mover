FROM python:3.12-alpine

WORKDIR /app
COPY mover.py .

ENV GAMES_DIR=/games
ENV SCAN_INTERVAL=30

CMD ["python", "-u", "/app/mover.py"]
