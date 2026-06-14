import pygame
from constants     import SCREEN_W, SCREEN_H, WHITE, YELLOW, GREEN, GRAY
from level_select  import run_level_select


class Menu:
    """
    Main menu screen — navigate with arrow keys, confirm with ENTER.

    Arguments:
        state:   GameState instance (unlocked level, music flag)
        manager: MusicManager instance
    """

    def __init__(self, state, manager):
        self.state   = state
        self.manager = manager
        self.title_f = pygame.font.SysFont("Arial", 48, bold=True)
        self.item_f  = pygame.font.SysFont("Arial", 30)
        self.sub_f   = pygame.font.SysFont("Arial", 20)

    def run(self, screen: pygame.Surface, clock: pygame.time.Clock) -> dict:
        """
        Block until the player chooses an option.

        Returns:
            dict with 'action' key: 'start'|'exit'|'menu'
            and optional 'level' key when action == 'start'
        """
        selected = 0
        while True:
            clock.tick(30)
            items = self._build_items()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return {"action": "exit"}
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        selected = (selected - 1) % len(items)
                    elif event.key == pygame.K_DOWN:
                        selected = (selected + 1) % len(items)
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        result = self._activate(items[selected]["id"])
                        if result["action"] != "menu":
                            return result
                        # music toggled — stay in menu, refresh
            self._draw(screen, items, selected)
            pygame.display.flip()

    def _build_items(self) -> list:
        """Rebuild item list each frame so music label stays current."""
        music_label = "Music: ON" if self.state.music else "Music: OFF"
        return [
            {"id": "start",    "label": "Start"},
            {"id": "continue", "label": "Continue"},
            {"id": "level",    "label": f"Level  (unlocked: {self.state.level})"},
            {"id": "music",    "label": music_label},
            {"id": "exit",     "label": "Exit"},
        ]

    def _activate(self, item_id: str) -> dict:
        """Process the selected menu item and return an action dict."""
        if item_id == "start":
            self.state.reset()
            return {"action": "start", "level": 1}
        if item_id == "continue":
            return {"action": "start", "level": self.state.level}
        if item_id == "level":
            screen = pygame.display.get_surface()
            lvl = run_level_select(screen, self.state.level)
            if lvl is None:
                return {"action": "menu"}   # Back — stay in menu
            return {"action": "start", "level": lvl}
        if item_id == "music":
            self.manager.toggle(self.state)
            return {"action": "menu"}
        if item_id == "exit":
            return {"action": "exit"}
        return {"action": "menu"}

    def _draw(self, screen: pygame.Surface, items: list, selected: int):
        screen.fill((10, 10, 30))
        title = self.title_f.render("Hero Duck", True, YELLOW)
        sub   = self.sub_f.render("Save the Baby Duck from the Crocodile!", True, WHITE)
        screen.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 55))
        screen.blit(sub,   (SCREEN_W // 2 - sub.get_width() // 2, 115))
        for i, item in enumerate(items):
            col = GREEN if i == selected else WHITE
            if item["id"] == "continue" and self.state.level == 1:
                col = GRAY
            y = 185 + i * 50
            if i == selected:
                pygame.draw.rect(screen, (40, 40, 80),
                                 (SCREEN_W // 2 - 160, y - 4, 320, 38), border_radius=8)
            s = self.item_f.render(item["label"], True, col)
            screen.blit(s, (SCREEN_W // 2 - s.get_width() // 2, y))
        hint = self.sub_f.render("Up/Down navigate   ENTER select", True, GRAY)
        screen.blit(hint, (SCREEN_W // 2 - hint.get_width() // 2, SCREEN_H - 34))
