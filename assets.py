import pygame
import os
import typing
from constants import (
    IMG_DIR, SND_DIR,
    DUCK_W, DUCK_H, CROC_W, CROC_H, COIN_W, COIN_H,
    DOOR_W, DOOR_H, BABY_W, BABY_H, FIRE_W, FIRE_H,
    SCREEN_W, SCREEN_H, MAX_LEVEL,
)


class AssetError(Exception):
    """Raise when a require asset file cannot loaded."""


def load_image(filename: str, size: typing.Optional[tuple] = None) -> pygame.Surface:
    """
    Load an image from IMG_DIR and scale it.

    Arguments:
        filename: image file name
        size:     (width, height) tuple; None keeps original size

    Returns:
        pygame.Surface with per-pixel alpha

    Raises:
        AssetError: if file not found or pygame cannot load it
    """
    path = os.path.join(IMG_DIR, filename)
    if not os.path.exists(path):
        raise AssetError(f"Image not found: {path}")
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, size) if size else img
    except pygame.error as e:
        raise AssetError(f"Cannot load image '{filename}': {e}") from e


def load_sound(filename: str) -> "pygame.mixer.Sound | None":
    """
    Load a sound from SND_DIR.

    Arguments:
        filename: sound file name (e.g. 'shoot_sound.mp3')

    Returns:
        pygame.mixer.Sound, or None if mixer is unavailable
    """
    if not pygame.mixer.get_init():
        return None
    path = os.path.join(SND_DIR, filename)
    if not os.path.exists(path):
        return None          # sounds are optional — just skip
    try:
        return pygame.mixer.Sound(path)
    except pygame.error:
        return None


# ---- Pre-loaded asset cache (populated in main.py after pygame.init) ----
images: dict = {}
sounds: dict = {}


def load_all():
    """Load every asset the game needs into the cache dicts."""

    # Images with their display sizes
    img_specs = {
        "hero":     ("hero_duck.png",      (DUCK_W, DUCK_H)),
        "hero_fly": ("hero_duck_fly.png",  (DUCK_W, DUCK_H)),
        "croc":     ("crocodile.png",      (CROC_W, CROC_H)),
        "egg":      ("egg.png",            (COIN_W, COIN_H)),
        "fire":     ("fire.png",           (FIRE_W, FIRE_H)),
        "door":     ("door.png",           (DOOR_W, DOOR_H)),
        "baby":     ("baby_duck.png",      (BABY_W, BABY_H)),
        "ground":   ("ground.jpg",         (SCREEN_W, 250)),
    }

    # Background images for all 10 levels
    for i in range(1, MAX_LEVEL + 1):
        img_specs[f"bg{i}"] = (f"bg_level{i}.jpg", (SCREEN_W, SCREEN_H))

    for key, (fname, size) in img_specs.items():
        images[key] = load_image(fname, size)

    # Sounds
    snd_files = {
        "shoot":   "shoot_sound.mp3",
        "egg":     "egg_sound.mp3",
        "win":     "win_sound.mp3",
        "lose":    "lose_sound.mp3",
        "win_all": "win_all_sound.mp3",
    }
    for key, fname in snd_files.items():
        sounds[key] = load_sound(fname)
