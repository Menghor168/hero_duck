import pygame
import os
from constants import SND_DIR


class MusicManager:
    """
    Wraps pygame.mixer.music for simple background music control.

    Arguments:
        enabled: initial on/off state (loaded from GameState)
    """

    _TRACK = os.path.join(SND_DIR, "bg_music.mp3")

    def __init__(self, enabled: bool = True):
        self.enabled = enabled
        self._loaded = False

    # ------------------------------------------------------------------ #
    def start(self):
        """Begin looping background music if enabled."""
        if not self.enabled:
            return
        if not pygame.mixer.get_init():
            return
        try:
            if not self._loaded:
                pygame.mixer.music.load(self._TRACK)
                self._loaded = True
            pygame.mixer.music.set_volume(0.4)
            pygame.mixer.music.play(-1)   # -1 = loop forever
        except pygame.error as e:
            print(f"[MusicManager] Could not start music: {e}")

    def stop(self):
        """Stop music immediately."""
        try:
            pygame.mixer.music.stop()
        except pygame.error:
            pass

    def toggle(self, state) -> bool:
        """
        Flip music on/off, update GameState, and return new state.

        Arguments:
            state: a GameState instance

        Returns:
            True if music is now playing, False if stopped
        """
        state.toggle_music()
        self.enabled = state.music
        if self.enabled:
            self.start()
        else:
            self.stop()
        return self.enabled
