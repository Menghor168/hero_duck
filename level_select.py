import pygame
from constants import SCREEN_W, SCREEN_H, WHITE, YELLOW, GREEN, GRAY

VISIBLE = 6   # how many level rows fit on screen at once


def run_level_select(screen: pygame.Surface, unlocked: int) -> "int | None":
    """
    Show a scrollable list of unlocked levels plus a Back option.

    Arguments:
        screen:   the display surface
        unlocked: highest unlocked level number

    Returns:
        Chosen level number (int), or None if the player chose Back
    """
    clock  = pygame.time.Clock()
    item_f = pygame.font.SysFont("Arial", 30)
    sub_f  = pygame.font.SysFont("Arial", 20)

    levels = list(range(1, unlocked + 1))
    items  = [f"Level {lv}" for lv in levels] + ["Back"]
    sel    = 0
    offset = 0   # index of first visible item (scroll position)

    while True:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    sel = (sel - 1) % len(items)
                elif event.key == pygame.K_DOWN:
                    sel = (sel + 1) % len(items)
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if sel == len(items) - 1:   # Back selected
                        return None
                    return levels[sel]
                elif event.key == pygame.K_ESCAPE:
                    return None

        # Keep the selected item scrolled into view
        if sel < offset:
            offset = sel
        elif sel >= offset + VISIBLE:
            offset = sel - VISIBLE + 1

        _draw(screen, items, sel, offset, item_f, sub_f)
        pygame.display.flip()


def _draw(screen, items, sel, offset, item_f, sub_f):
    """Draw the scrollable level list with up/down scroll arrows."""
    screen.fill((10, 10, 30))
    title = item_f.render("Select Level", True, YELLOW)
    screen.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 70))

    # Up arrow if more items above
    if offset > 0:
        up = sub_f.render("^ more", True, GRAY)
        screen.blit(up, (SCREEN_W // 2 - up.get_width() // 2, 110))

    for row, label in enumerate(items[offset:offset + VISIBLE]):
        i = offset + row
        is_back = (i == len(items) - 1)
        col = GREEN if i == sel else (GRAY if is_back else WHITE)
        s = item_f.render(label, True, col)
        y = 140 + row * 46
        if i == sel:
            pygame.draw.rect(screen, (40, 40, 80),
                             (SCREEN_W // 2 - 100, y - 4, 200, 36), border_radius=8)
        screen.blit(s, (SCREEN_W // 2 - s.get_width() // 2, y))

    # Down arrow if more items below
    if offset + VISIBLE < len(items):
        down = sub_f.render("v more", True, GRAY)
        screen.blit(down, (SCREEN_W // 2 - down.get_width() // 2, 140 + VISIBLE * 46))

    hint = sub_f.render("Up/Down scroll   ENTER confirm   ESC back", True, GRAY)
    screen.blit(hint, (SCREEN_W // 2 - hint.get_width() // 2, SCREEN_H - 30))
