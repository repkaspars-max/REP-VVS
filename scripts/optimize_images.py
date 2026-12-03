#!/usr/bin/env python3
"""Optimize Page image assets into public/images (AVIF, WebP, JPEG/PNG)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw
from pillow_heif import register_heif_opener

register_heif_opener()

SRC = Path("/cursor/stores/user/canvases/4b158cbe-3110-4a53-895a-e0f552281ea7/assets")
OG_SRC = Path("/workspace/repvvs-assets/og-share.png")
OUT = Path("/workspace/repvvs-hemsida/public/images")
ROOT = Path("/workspace/repvvs-hemsida/public")

PHOTOS = [
    "hero.webp",
    "daikin-utomhus.webp",
    "varmepump.webp",
    "daikin-inomhus.webp",
    "tece3.webp",
    "tece1.webp",
    "badrum.webp",
    "installation.webp",
    "tece2.webp",
    "tvattstuga.webp",
    "kaspars.webp",
]

# Display widths used in the layout; 2x of the largest is 1024 for photos.
PHOTO_WIDTHS = (640, 1024)


def save_avif(im: Image.Image, path: Path, quality: int) -> None:
    im.save(path, format="AVIF", quality=quality)


def save_webp(im: Image.Image, path: Path, quality: int, lossless: bool = False) -> None:
    if lossless:
        im.save(path, format="WEBP", lossless=True, method=6)
    else:
        im.save(path, format="WEBP", quality=quality, method=6)


def save_jpeg(im: Image.Image, path: Path, quality: int) -> None:
    rgb = im.convert("RGB")
    rgb.save(path, format="JPEG", quality=quality, optimize=True, progressive=True, subsampling=2)


def resize_w(im: Image.Image, width: int) -> Image.Image:
    if im.width <= width:
        return im
    height = round(im.height * (width / im.width))
    return im.resize((width, height), Image.Resampling.LANCZOS)


def optimize_photos() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name in PHOTOS:
        src = SRC / name
        stem = src.stem
        im = Image.open(src).convert("RGB")
        print(f"photo {name} {im.size}")
        # Full-size set (native, usually 1024 or 512)
        native_w = im.width
        save_avif(im, OUT / f"{stem}.avif", quality=48 if native_w >= 1000 else 52)
        save_webp(im, OUT / f"{stem}.webp", quality=80)
        save_jpeg(im, OUT / f"{stem}.jpg", quality=82)
        if native_w > 700:
            small = resize_w(im, 640)
            save_avif(small, OUT / f"{stem}-640.avif", quality=48)
            save_webp(small, OUT / f"{stem}-640.webp", quality=78)
            save_jpeg(small, OUT / f"{stem}-640.jpg", quality=80)


def optimize_logos() -> None:
    color = Image.open(SRC / "repvvs-logo.png").convert("RGBA")
    white = Image.open(SRC / "repvvs-logo-white.png").convert("RGBA")
    # Header/footer display is max ~11rem (~176px), 3x ≈ 528. Keep 800px for sharpness.
    for stem, im in (("logo", color), ("logo-white", white)):
        out = resize_w(im, 800)
        out.save(OUT / f"{stem}.png", format="PNG", optimize=True)
        save_webp(out, OUT / f"{stem}.webp", quality=90, lossless=True)
        print(f"logo {stem} {out.size} png={(OUT / f'{stem}.png').stat().st_size}")


def make_og() -> None:
    if OG_SRC.exists():
        im = Image.open(OG_SRC).convert("RGBA")
        im.save(OUT / "og-share.png", format="PNG", optimize=True)
        save_jpeg(im, OUT / "og-share.jpg", quality=88)
        print("og-share copied", im.size)
    else:
        # Fallback: paint white logo on navy
        canvas = Image.new("RGB", (1200, 630), (0, 79, 115))
        logo = Image.open(SRC / "repvvs-logo-white.png").convert("RGBA")
        logo = resize_w(logo, 760)
        x = (1200 - logo.width) // 2
        y = (630 - logo.height) // 2
        canvas.paste(logo, (x, y), logo)
        canvas.save(OUT / "og-share.png", format="PNG", optimize=True)
        save_jpeg(canvas, OUT / "og-share.jpg", quality=88)


def make_icons() -> None:
    color = Image.open(SRC / "repvvs-logo.png").convert("RGBA")
    white = Image.open(SRC / "repvvs-logo-white.png").convert("RGBA")
    # Crop a square around the central drop/pipe for small favicons.
    side = color.height
    left = (color.width - side) // 2
    drop = color.crop((left, 0, left + side, side))
    drop_white = white.crop((left, 0, left + side, side))

    def pad_on(bg_color, src, size, pad_ratio=0.16):
        canvas = Image.new("RGBA", (size, size), bg_color)
        inner = size - int(size * pad_ratio * 2)
        fitted = src.copy()
        fitted.thumbnail((inner, inner), Image.Resampling.LANCZOS)
        x = (size - fitted.width) // 2
        y = (size - fitted.height) // 2
        canvas.paste(fitted, (x, y), fitted)
        return canvas

    # apple-touch and 512: navy with white wordmark (brand recognition)
    for size, path in ((180, ROOT / "apple-touch-icon.png"), (512, OUT / "icon-512.png")):
        # Use full wordmark on navy
        canvas = Image.new("RGBA", (size, size), (0, 79, 115, 255))
        # wordmark is wide; fit to ~86% width
        wm = resize_w(white, int(size * 0.86))
        x = (size - wm.width) // 2
        y = (size - wm.height) // 2
        canvas.paste(wm, (x, y), wm)
        canvas.save(path, format="PNG", optimize=True)

    # favicon 32/16: drop icon on transparent, and ico
    fav32 = pad_on((0, 0, 0, 0), drop, 32, 0.04)
    fav16 = pad_on((0, 0, 0, 0), drop, 16, 0.0)
    fav32.save(ROOT / "favicon-32x32.png", format="PNG", optimize=True)
    fav16.save(ROOT / "favicon-16x16.png", format="PNG", optimize=True)
    # 32-on-navy also useful
    pad_on((0, 79, 115, 255), drop_white, 32, 0.08).save(
        ROOT / "favicon-32-navy.png", format="PNG", optimize=True
    )
    ico_32 = pad_on((0, 79, 115, 255), drop_white, 32, 0.08).convert("RGBA")
    ico_16 = pad_on((0, 79, 115, 255), drop_white, 16, 0.04).convert("RGBA")
    ico_32.save(
        ROOT / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32)],
        append_images=[ico_16],
    )
    print("icons written")


if __name__ == "__main__":
    optimize_photos()
    optimize_logos()
    make_og()
    make_icons()
    print("done")
