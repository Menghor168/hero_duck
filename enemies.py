import pygame
import random
import assets
from constants import CROC_BULLET_S, GROUND_Y, SCREEN_W


class CrocBullet(pygame.sprite.Sprite):
    """
    Fire ball shot by a crocodile toward the hero.

    Args:
        x, y:      spawn centre position
        direction: 1 = right, -1 = left
    """

    def __init__(self, x: int, y: int, direction: int):
        super().__init__()
        base = assets.images["fire"]
        # Flip the fire image to face the direction it travels
        self.image = pygame.transform.flip(base, direction < 0, False)
        self.rect  = self.image.get_rect(center=(x, y))
        self.vx    = direction * CROC_BULLET_S

    def update(self):
        self.rect.x += self.vx
        if self.rect.right < 0 or self.rect.left > SCREEN_W:
            self.kill()


class Crocodile(pygame.sprite.Sprite):
    """
    Ground-patrol enemy that shoots fire at the hero.

    Arguments:
        x:            starting x position
        speed:        patrol speed (px/frame)
        shoot_every:  frames between shots
    """

    def __init__(self, x: int, speed: int = 2, shoot_every: int = 120):
        super().__init__()
        self.image       = assets.images["croc"]
        self.rect        = self.image.get_rect(midbottom=(x, GROUND_Y))
        self.dx          = speed
        self.health      = 2
        self.shoot_every = shoot_every
        self.shoot_cd    = random.randint(20, shoot_every)   # stagger first shot

    def update(self):
        self.rect.x += self.dx
        if self.rect.right >= SCREEN_W or self.rect.left <= 0:
            self.dx = -self.dx
        if self.shoot_cd > 0:
            self.shoot_cd -= 1

    def try_shoot(self, hero_x: int) -> "CrocBullet | None":
        """
        Fire toward the hero if cooldown has expired.

        Args:
            hero_x: hero's current centre-x

        Returns:
            A CrocBullet (fire), or None if cooldown not expired
        """
        if self.shoot_cd <= 0:
            self.shoot_cd = self.shoot_every
            direction = 1 if hero_x > self.rect.centerx else -1
            return CrocBullet(self.rect.centerx, self.rect.centery, direction)
        return None

    def hit(self) -> bool:
        """Take 1 damage. Returns True when the croc dies."""
        self.health -= 1
        return self.health <= 0

    def draw(self, surface: pygame.Surface):
        img = pygame.transform.flip(self.image, self.dx < 0, False)
        surface.blit(img, self.rect)
