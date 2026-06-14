import json
import os
from constants import MAX_LEVEL

SAVE_FILE = os.path.join(os.path.dirname(__file__), "save.json")

# Default data when no save file exists
_DEFAULT = {"level": 1, "music": True}


class GameState:
    """
    Stores and persists player progress.

    Attributes:
        level (int):  highest unlocked level (1–MAX_LEVEL)
        music (bool): whether background music is enabled
    """

    def __init__(self):
        self.level: int  = _DEFAULT["level"]
        self.music: bool = _DEFAULT["music"]
        self._load()

    # ------------------------------------------------------------------ #
    def _load(self):
        """Load state from disk; silently use defaults if file missing."""
        if not os.path.exists(SAVE_FILE):
            return
        try:
            with open(SAVE_FILE, "r") as f:
                data = json.load(f)
            self.level = int(data.get("level", self.level))
            self.music = bool(data.get("music", self.music))
        except (json.JSONDecodeError, ValueError):
            pass   # corrupted save → keep defaults

    def save(self):
        """Write current state to disk."""
        try:
            with open(SAVE_FILE, "w") as f:
                json.dump({"level": self.level, "music": self.music}, f)
        except OSError as e:
            print(f"[GameState] Could not save: {e}")

    def unlock_level(self, lvl: int):
        """Unlock a level if higher than current, capped at MAX_LEVEL."""
        if lvl > self.level and lvl <= MAX_LEVEL:
            self.level = lvl
            self.save()

    def toggle_music(self):
        """Flip the music flag and persist."""
        self.music = not self.music
        self.save()

    def reset(self):
        """Reset progress to defaults (used by 'New Game')."""
        self.level = 1
        self.music = True
        self.save()
