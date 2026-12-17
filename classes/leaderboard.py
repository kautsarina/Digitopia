import json
import os

class Leaderboard:
    def __init__(self, file_path="data/leaderboard.json"):
        self._file_path = file_path
        self._scores = []
        self._load()

    def _load(self):
        if os.path.exists(self._file_path):
            try:
                with open(self._file_path, "r", encoding="utf-8") as file:
                    self._scores = json.load(file)
            except (json.JSONDecodeError, OSError):
                self._scores = []

    def add_score(self, player, level, score, attempts):
        self._scores.append({
            "player": player,
            "level": level,
            "score": score,
            "attempts": attempts
        })
        self._scores.sort(key=lambda item: item["score"], reverse=True)
        self._scores = self._scores[:10]
        self._save()

    def _save(self):
        os.makedirs(os.path.dirname(self._file_path), exist_ok=True)
        with open(self._file_path, "w", encoding="utf-8") as file:
            json.dump(self._scores, file, indent=4, ensure_ascii=False)

    def get_scores(self):
        return self._scores.copy()
