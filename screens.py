import pygame
from constants import SCREEN_W, SCREEN_H, YELLOW, WHITE, RED, GRAY, GREEN


def _overlay(screen: pygame.Surface, lines: list, clock: pygame.time.Clock):
    """
    Draw a semi-transparent dark overlay with centred text lines,
    then wait for any key.

    Arguments:
        screen: display surface
        lines:  list of (text, color, font_size)
        clock:  pygame clock
    """
    surf = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 170))
    screen.blit(surf, (0, 0))
    y = SCREEN_H // 2 - len(lines) * 30
    for text, color, size in lines:
        f = pygame.font.SysFont("Arial", size, bold=True)
        s = f.render(text, True, color)
        screen.blit(s, (SCREEN_W // 2 - s.get_width() // 2, y))
        y += size + 10
    pygame.display.flip()
    _wait_key(clock)


def show_win(screen, clock, level_num: int):
    """
    Level-cleared screen.

    Arguments:
        screen:    display surface
        clock:     pygame clock
        level_num: level just completed
    """
    _overlay(screen, [
        (f"Level {level_num} Complete!", YELLOW, 42),
        ("All crocodiles defeated!",     GREEN,  26),
        ("Press any key to continue",    WHITE,  22),
    ], clock)


def show_lose(screen, clock):
    """Game-over screen."""
    _overlay(screen, [
        ("Game Over!",                 RED,   46),
        ("The crocodile got you...",   WHITE, 26),
        ("Press any key to return",    GRAY,  22),
    ], clock)


def show_complete(screen, clock, score: int):
    """Final victory screen after rescuing the baby duck."""
    _overlay(screen, [
        ("You saved the Baby Duck!",  YELLOW, 40),
        (f"Final Score: {score}",     GREEN,  30),
        ("Thanks for playing!",       WHITE,  24),
        ("Press any key",             GRAY,   20),
    ], clock)


def show_pause(screen, clock) -> str:
    """
    Pause overlay — returns 'resume' or 'quit'.

    Arguments:
        screen: display surface
        clock:  pygame clock

    Returns:
        'resume' if player resumes, 'quit' if they choose to exit
    """
    surf = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 160))
    screen.blit(surf, (0, 0))
    font  = pygame.font.SysFont("Arial", 42, bold=True)
    small = pygame.font.SysFont("Arial", 24)
    t1 = font.render("Paused", True, YELLOW)
    t2 = small.render("ENTER - Resume     ESC - Quit to Menu", True, WHITE)
    screen.blit(t1, (SCREEN_W // 2 - t1.get_width() // 2, SCREEN_H // 2 - 50))
    screen.blit(t2, (SCREEN_W // 2 - t2.get_width() // 2, SCREEN_H // 2 + 10))
    pygame.display.flip()
    while True:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "resume"
                if event.key == pygame.K_ESCAPE:
                    return "quit"


def _wait_key(clock: pygame.time.Clock):
    """Block until any key or close."""
    while True:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type in (pygame.QUIT, pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                return
