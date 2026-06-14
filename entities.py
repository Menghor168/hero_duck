import pygame
import assets
from constants import (
    GRAVITY, FLY_SPEED, MOVE_SPEED, BULLET_SPEED,
    GROUND_Y, CEIL_Y, SCREEN_W, DUCK_W,
)


class Hero(pygame.sprite.Sprite):
    """
    Player duck: arrow keys to move/fly, SPACE to shoot coins.

    Attributes:
        health (int):    remaining lives (starts at 3)
        facing (int):    1 = right, -1 = left
        flying (bool):   True while the UP arrow is held (flying image)
        inv_timer (int): invincibility frames after a hit
    """

    def __init__(self, x: int, y: int):
        super().__init__()
        self.img_normal = assets.images["hero"]
        self.img_fly    = assets.images["hero_fly"]
        self.image      = self.img_normal
        self.rect       = self.image.get_rect(midbottom=(x, y))
        self.vel_y      = 0.0
        self.facing     = 1
        self.flying     = False
        self.health     = 3
        self.inv_timer  = 0

    def move(self, dx: int, dy: int):
        """
        Apply directional input.

        Args:
            dx: -1 left / 0 / 1 right
            dy: -1 fly up / 0 / 1 fall faster
        """
        self.rect.x += dx * MOVE_SPEED
        self.rect.x  = max(0, min(SCREEN_W - DUCK_W, self.rect.x))
        if dx:
            self.facing = 1 if dx > 0 else -1

        self.flying = dy < 0   # show flying image only while UP is held
        if dy < 0:
            self.vel_y = -FLY_SPEED
        elif dy > 0:
            self.vel_y = FLY_SPEED

    def shoot(self) -> "Coin":
        """Return a Coin bullet fired in the hero's facing direction."""
        return Coin(self.rect.centerx, self.rect.centery, self.facing * BULLET_SPEED)

    def take_hit(self) -> bool:
        """Deduct 1 health (if not invincible). Returns True when dead."""
        if self.inv_timer > 0:
            return False
        self.health   -= 1
        self.inv_timer = 60
        return self.health <= 0

    def update(self):
        self.vel_y += GRAVITY
        self.rect.y += int(self.vel_y)
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom, self.vel_y = GROUND_Y, 0
        if self.rect.top <= CEIL_Y:
            self.rect.top, self.vel_y = CEIL_Y, 0
        if self.inv_timer > 0:
            self.inv_timer -= 1

    def draw(self, surface: pygame.Surface):
        """Draw hero; flying image while flying, blink when invincible."""
        if self.inv_timer > 0 and (self.inv_timer // 6) % 2 == 0:
            return
        base = self.img_fly if self.flying else self.img_normal
        img  = pygame.transform.flip(base, self.facing == -1, False)
        surface.blit(img, self.rect)


class Coin(pygame.sprite.Sprite):
    """Egg-shaped projectile fired by the hero."""

    def __init__(self, x: int, y: int, vx: float):
        """
        Args:
            x, y: spawn centre
            vx:   horizontal velocity (sign = direction)
        """
        super().__init__()
        self.image = assets.images["egg"]
        self.rect  = self.image.get_rect(center=(x, y))
        self.vx    = vx

    def update(self):
        self.rect.x += int(self.vx)
        if self.rect.right < 0 or self.rect.left > SCREEN_W:
            self.kill()


class Door(pygame.sprite.Sprite):
    """Exit door — uses the door image, walk into it to go to the next level."""

    def __init__(self, x: int):
        super().__init__()
        self.image = assets.images["door"]
        self.rect  = self.image.get_rect(midbottom=(x, GROUND_Y))


class BabyDuck(pygame.sprite.Sprite):
    """Baby duck at end of level 10 — touch to win the game."""

    def __init__(self, x: int):
        super().__init__()
        self.image = assets.images["baby"]
        self.rect  = self.image.get_rect(midbottom=(x, GROUND_Y))
