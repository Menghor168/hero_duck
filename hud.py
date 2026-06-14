import pygame
from constants import WHITE, RED, YELLOW, GRAY, SCREEN_W


class HUD:
    """
    Draws the in-game overlay (health, level, score).

    Arguments:
        font: a pygame.Font used for text labels
    """

    def __init__(self, font: pygame.font.Font):
        self.font  = font
        self.score = 0

    def add_score(self, points: int = 10):
        """Award points (default 10 per croc)."""
        self.score += points

    def draw(self, surface: pygame.Surface, health: int, level: int):
        """
        Render HUD onto surface.

        Arguments:
            surface: the screen
            health:  hero's remaining health (0–3)
            level:   current level number
        """
        # Health hearts
        for i in range(3):
            color = RED if i < health else GRAY
            pygame.draw.polygon(surface, color, self._heart(15 + i * 30, 18))

        # Level label
        lvl_surf = self.font.render(f"Level {level}", True, YELLOW)
        surface.blit(lvl_surf, (SCREEN_W // 2 - lvl_surf.get_width() // 2, 8))

        # Score
        sc_surf = self.font.render(f"Score: {self.score}", True, WHITE)
        surface.blit(sc_surf, (SCREEN_W - sc_surf.get_width() - 10, 8))

    # ------------------------------------------------------------------ #
    @staticmethod
    def _heart(cx: int, cy: int) -> list:
        """Return polygon points for a small heart centred at (cx, cy)."""
        return [
            (cx,      cy + 6),
            (cx - 10, cy - 2),
            (cx - 6,  cy - 8),
            (cx,      cy - 4),
            (cx + 6,  cy - 8),
            (cx + 10, cy - 2),
        ]
