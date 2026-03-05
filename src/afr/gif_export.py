from __future__ import annotations

from pathlib import Path

import pygame
from PIL import Image


def surface_to_gif_frame(surface: pygame.Surface) -> Image.Image:
    rgba = pygame.image.tostring(surface, "RGBA")
    image = Image.frombytes("RGBA", surface.get_size(), rgba)
    return image.convert("P", palette=Image.ADAPTIVE, colors=256)


def save_gif_frames(frames: list[Image.Image], path: str | Path, fps: int) -> Path:
    if not frames:
        raise ValueError("Cannot save GIF: no frames were captured.")

    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    duration_ms = max(1, int(round(1000.0 / float(fps))))
    first = frames[0]
    rest = frames[1:]
    first.save(
        out_path,
        save_all=True,
        append_images=rest,
        optimize=False,
        duration=duration_ms,
        loop=0,
        disposal=2,
    )
    return out_path
