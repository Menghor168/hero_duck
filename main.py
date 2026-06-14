import sys
import os

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame

from constants  import SCREEN_W, SCREEN_H, TITLE, MAX_LEVEL
import assets
from game_state import GameState
from music      import MusicManager
from menu       import Menu
from level      import run_level
from hud        import HUD
from screens    import show_win, show_lose, show_complete, show_pause


def _init() -> pygame.Surface:
    """
    Initialise pygame and return the display surface.

    Raises:
        RuntimeError: if pygame display cannot be created
    """
    pygame.init()
    try:
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
    except pygame.error as e:
        print(f"[Warning] Audio unavailable: {e}")
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    if screen is None:
        raise RuntimeError("Failed to create display surface")
    pygame.display.set_caption(TITLE)
    return screen


def main():
    """Main application loop: menu -> level progression -> menu."""
    screen = _init()
    clock  = pygame.time.Clock()

    # Load all image/sound assets once — exits on failure
    try:
        assets.load_all()
    except assets.AssetError as e:
        print(f"[Fatal] {e}")
        sys.exit(1)

    state   = GameState()
    manager = MusicManager(enabled=state.music)
    manager.start()
    menu = Menu(state, manager)

    # ---- App loop ----
    while True:
        result = menu.run(screen, clock)

        if result["action"] == "exit":
            break

        if result["action"] != "start":
            continue

        # ---- Level loop ----
        hud = HUD(pygame.font.SysFont("Arial", 22, bold=True))
        lvl = result["level"]

        while 1 <= lvl <= MAX_LEVEL:
            outcome = run_level(screen, clock, lvl, hud)

            if outcome == "quit":
                break

            if outcome == "pause":
                choice = show_pause(screen, clock)
                if choice == "quit":
                    break
                continue

            if outcome == "lose":
                show_lose(screen, clock)
                break

            if outcome == "win":
                if lvl < MAX_LEVEL:
                    state.unlock_level(lvl + 1)
                state.save()
                if lvl == MAX_LEVEL:
                    show_complete(screen, clock, hud.score)
                    break
                show_win(screen, clock, lvl)
                lvl += 1

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
