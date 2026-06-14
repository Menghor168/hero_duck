import pygame
import assets
from constants import SCREEN_W, SCREEN_H, FPS, GROUND_Y, LEVELS, MAX_LEVEL, WHITE, YELLOW
from entities  import Hero, Coin, Door, BabyDuck
from enemies   import Crocodile
from hud       import HUD

_EXIT_X = SCREEN_W - 80   # door / baby duck position at the right edge


def _spawn_crocs(count: int, speed: int, shoot_every: int) -> list:
    """Space crocodiles evenly, well away from the hero start area."""
    gap = (SCREEN_W - 250) // (count + 1)
    return [Crocodile(250 + gap * (i + 1), speed, shoot_every) for i in range(count)]


def run_level(screen: pygame.Surface, clock: pygame.time.Clock,
              level_num: int, hud: HUD) -> str:
    """
    Run one level until an end condition is met.

    Arguments:
        screen:    main display surface
        clock:     pygame clock
        level_num: 1 to 10
        hud:       shared HUD (score persists across levels)

    Returns:
        'win' | 'lose' | 'quit' | 'pause'
    """
    cfg        = LEVELS[level_num]
    font       = pygame.font.SysFont("Arial", 22, bold=True)
    bg         = assets.images[cfg["bg"]]
    ground_img = assets.images["ground"]
    is_last    = level_num == MAX_LEVEL   # level 10 has the baby duck instead of a door

    hero     = Hero(80, GROUND_Y)
    crocs    = pygame.sprite.Group(_spawn_crocs(int(cfg["crocs"]), int(cfg["croc_speed"]), int(cfg["croc_shoot"])))
    coins: pygame.sprite.Group = pygame.sprite.Group()
    cbullets: pygame.sprite.Group = pygame.sprite.Group()
    door     = None if is_last else Door(_EXIT_X)
    baby     = BabyDuck(_EXIT_X - 10) if is_last else None
    shoot_cd = 0

    while True:
        clock.tick(FPS)

        # ---- Events ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "pause"
                if event.key == pygame.K_SPACE and shoot_cd <= 0:
                    coins.add(hero.shoot())
                    _play(assets.sounds["shoot"])
                    shoot_cd = 18

        # ---- Input ----
        keys = pygame.key.get_pressed()
        dx   = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
        dy   = int(keys[pygame.K_DOWN])  - int(keys[pygame.K_UP])
        hero.move(dx, dy)

        # ---- Update ----
        hero.update()
        crocs.update()
        coins.update()
        cbullets.update()
        if shoot_cd > 0:
            shoot_cd -= 1

        # Crocs shoot fire toward hero
        for croc in list(crocs):
            b = croc.try_shoot(hero.rect.centerx)
            if b: cbullets.add(b)

        # Hero coin hits croc
        for coin in list(coins):
            for croc in pygame.sprite.spritecollide(coin, crocs, False):
                coin.kill()
                _play(assets.sounds["egg"])
                if croc.hit():
                    croc.kill()
                    hud.add_score(10)

        # Fire hit hero
        for _ in pygame.sprite.spritecollide(hero, cbullets, True):
            if hero.take_hit():
                _play(assets.sounds["lose"])
                return "lose"
            _play(assets.sounds["lose"])

        # Croc body touch hero
        for croc in list(crocs):
            if croc.rect.colliderect(hero.rect):
                croc.kill()
                if hero.take_hit():
                    _play(assets.sounds["lose"])
                    return "lose"

        # ---- Win conditions ----
        cleared = len(crocs) == 0
        if not is_last and cleared and door is not None and hero.rect.colliderect(door.rect):
            _play(assets.sounds["win"])
            return "win"
        if is_last and cleared and baby is not None and hero.rect.colliderect(baby.rect):
            _play(assets.sounds["win_all"])
            return "win"

        # ---- Draw ----
        screen.blit(bg, (0, 0))
        screen.blit(ground_img, (0, GROUND_Y))
        if door:
            screen.blit(door.image, door.rect)
        if baby:
            screen.blit(baby.image, baby.rect)
        for croc in crocs:
            croc.draw(screen)
        coins.draw(screen)
        cbullets.draw(screen)
        hero.draw(screen)
        hud.draw(screen, hero.health, level_num)
        hint = font.render("Arrows: Move/Fly   SPACE: Shoot   ESC: Pause", True, WHITE)
        screen.blit(hint, (SCREEN_W // 2 - hint.get_width() // 2, SCREEN_H - 26))
        if crocs:
            screen.blit(font.render(f"Crocs: {len(crocs)}", True, YELLOW), (10, SCREEN_H - 26))
        pygame.display.flip()


def _play(sound):
    """Play a sound; silently ignores None."""
    if sound:
        sound.play()
