"""Render the animated token diagrams of the IDLM post.

Every GIF is produced twice, once per site theme, so the diagrams match the page
in both the dark and the light theme:

    idlm-<name>.gif         dark theme
    idlm-<name>-light.gif   light theme

The colours mirror the diagram tokens in homepage/static/homepage/blog.css
(blue = settled, aqua = just generated, grey = unknown, red = conflict).

Run with the project's virtualenv:  .venv/bin/python scripts/generate_blog_gifs.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "homepage" / "static" / "homepage" / "blog"

Color = tuple[int, int, int]

THEMES: dict[str, dict[str, Color]] = {
    "dark": {
        "bg": (10, 15, 28),
        "ink": (233, 238, 248),
        "muted": (169, 180, 200),
        "line": (58, 68, 94),
        "blue": (51, 140, 237),
        "aqua": (0, 168, 136),
        "aqua_ink": (95, 211, 187),
        "noise": (142, 154, 176),
        "red": (235, 98, 99),
        "red_ink": (242, 148, 149),
    },
    "light": {
        "bg": (248, 250, 252),
        "ink": (15, 23, 42),
        "muted": (71, 85, 105),
        "line": (196, 204, 217),
        "blue": (37, 125, 224),
        "aqua": (0, 159, 128),
        "aqua_ink": (0, 112, 90),
        "noise": (123, 135, 156),
        "red": (220, 60, 61),
        "red_ink": (180, 35, 38),
    },
}


def mix(color: Color, base: Color, amount: float) -> Color:
    """Blend ``color`` over ``base`` (amount 0..1), like a translucent fill."""
    return tuple(round(base[i] + (color[i] - base[i]) * amount) for i in range(3))  # type: ignore[return-value]


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in [
        "/System/Library/Fonts/SFNSMono.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/Monaco.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size=size)
        except OSError:
            continue
    return ImageFont.load_default()


def background(width: int, height: int, t: dict[str, Color]) -> Image.Image:
    return Image.new("RGB", (width, height), t["bg"])


def style(kind: str, t: dict[str, Color]) -> tuple[Color, Color, Color]:
    """(fill, outline, text) for a token box."""
    if kind == "active":
        return mix(t["aqua"], t["bg"], 0.18), t["aqua"], t["ink"]
    if kind == "unknown":
        return mix(t["noise"], t["bg"], 0.14), t["noise"], t["muted"]
    if kind == "bad":
        return mix(t["red"], t["bg"], 0.16), t["red"], t["ink"]
    if kind == "muted":
        return mix(t["noise"], t["bg"], 0.07), t["line"], t["muted"]
    return mix(t["blue"], t["bg"], 0.16), t["blue"], t["ink"]


def draw_text_centered(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    text: str,
    *,
    fill: Color,
    size: int,
    max_pad: int = 34,
) -> None:
    local_font = font(size)
    max_w = box[2] - box[0] - max_pad
    while size > 26:
        local_font = font(size)
        bbox = draw.textbbox((0, 0), text, font=local_font)
        if bbox[2] - bbox[0] <= max_w:
            break
        size -= 2
    bbox = draw.textbbox((0, 0), text, font=local_font)
    x = box[0] + (box[2] - box[0] - (bbox[2] - bbox[0])) / 2 - bbox[0]
    y = box[1] + (box[3] - box[1] - (bbox[3] - bbox[1])) / 2 - bbox[1] - 2
    draw.text((x, y), text, font=local_font, fill=fill)


def draw_token(
    img: Image.Image,
    box: tuple[int, int, int, int],
    text: str,
    kind: str,
    t: dict[str, Color],
    *,
    focus: bool = False,
    font_size: int = 50,
) -> None:
    fill, outline, text_color = style(kind, t)
    draw = ImageDraw.Draw(img)
    if focus:
        ring = (box[0] - 9, box[1] - 9, box[2] + 9, box[3] + 9)
        draw.rounded_rectangle(ring, radius=30, outline=mix(outline, t["bg"], 0.55), width=4)
    draw.rounded_rectangle(box, radius=22, fill=fill, outline=outline, width=4)
    draw_text_centered(draw, box, text, fill=text_color, size=font_size)


def generation_boxes(width: int) -> list[tuple[int, int, int, int]]:
    token_w = 240
    token_h = 108
    gap = 34
    y = 92
    total = 5 * token_w + 4 * gap
    x0 = (width - total) // 2
    return [(x0 + i * (token_w + gap), y, x0 + i * (token_w + gap) + token_w, y + token_h) for i in range(5)]


def draw_generation_frame(tokens: list[str], kinds: list[str], t: dict[str, Color]) -> Image.Image:
    img = background(1400, 295, t)
    for box, text, kind in zip(generation_boxes(1400), tokens, kinds):
        draw_token(img, box, text, kind, t, font_size=52)
    return img


def factor_boxes(width: int) -> list[tuple[int, int, int, int]]:
    token_w = 270
    token_h = 108
    gap = 28
    y = 196
    total = 4 * token_w + 3 * gap
    x0 = (width - total) // 2
    return [(x0 + i * (token_w + gap), y, x0 + i * (token_w + gap) + token_w, y + token_h) for i in range(4)]


def pill(draw: ImageDraw.ImageDraw, text: str, x: int, y: int, t: dict[str, Color], tone: str) -> None:
    """Caption chip in the top-left corner. ``tone``: neutral, good or bad."""
    outline, text_color = {
        "neutral": (t["line"], t["muted"]),
        "good": (t["aqua"], t["aqua_ink"]),
        "bad": (t["red"], t["red_ink"]),
    }[tone]
    small = font(24)
    bbox = draw.textbbox((0, 0), text, font=small)
    box = (x, y, x + bbox[2] - bbox[0] + 34, y + 44)
    draw.rounded_rectangle(box, radius=20, fill=t["bg"], outline=outline, width=2)
    draw.text((x + 17, y + 10), text, font=small, fill=text_color)


def arc_between(
    draw: ImageDraw.ImageDraw,
    boxes: list[tuple[int, int, int, int]],
    t: dict[str, Color],
    *,
    color: Color,
    broken: bool = False,
) -> None:
    x1 = (boxes[1][0] + boxes[1][2]) // 2
    x2 = (boxes[2][0] + boxes[2][2]) // 2
    y = boxes[1][1] - 68
    draw.arc((x1, y - 74, x2, y + 74), 205, 335, fill=color, width=7)
    draw.ellipse((x1 - 10, boxes[1][1] - 15, x1 + 10, boxes[1][1] + 5), fill=color)
    draw.ellipse((x2 - 10, boxes[2][1] - 15, x2 + 10, boxes[2][1] + 5), fill=color)
    if broken:
        cx = (x1 + x2) // 2
        cy = y + 4
        draw.line((cx - 17, cy - 17, cx + 17, cy + 17), fill=t["red"], width=7)
        draw.line((cx + 17, cy - 17, cx - 17, cy + 17), fill=t["red"], width=7)


def noun_verb_labels(draw: ImageDraw.ImageDraw, boxes: list[tuple[int, int, int, int]], t: dict[str, Color]) -> None:
    for idx, label in [(1, "noun"), (2, "verb")]:
        cx = (boxes[idx][0] + boxes[idx][2]) // 2
        box = (cx - 92, boxes[idx][1] - 96, cx + 92, boxes[idx][1] - 42)
        draw.rounded_rectangle(box, radius=14, fill=mix(t["blue"], t["bg"], 0.16), outline=t["blue"], width=2)
        draw_text_centered(draw, box, label, fill=t["ink"], size=24, max_pad=20)
        draw.polygon([(cx - 10, boxes[idx][1] - 32), (cx + 10, boxes[idx][1] - 32), (cx, boxes[idx][1] - 12)], fill=t["blue"])


def draw_factor_frame(
    tokens: list[str],
    kinds: list[str],
    t: dict[str, Color],
    *,
    label: str,
    tone: str = "neutral",
    arc: str | None = None,
    broken_arc: bool = False,
    noun_labels: bool = False,
    focus_index: int | None = None,
    underline_bad: bool = False,
) -> Image.Image:
    img = background(1400, 424, t)
    draw = ImageDraw.Draw(img)
    boxes = factor_boxes(1400)
    pill(draw, label, 78, 58, t, tone)
    if arc is not None:
        arc_between(draw, boxes, t, color=t[arc], broken=broken_arc)
    if noun_labels:
        noun_verb_labels(draw, boxes, t)
    for i, (box, text, kind) in enumerate(zip(boxes, tokens, kinds)):
        draw_token(img, box, text, kind, t, focus=i == focus_index, font_size=46)
    if underline_bad:
        y = boxes[1][3] + 22
        draw.line((boxes[1][0] + 36, y, boxes[2][2] - 36, y), fill=t["red"], width=6)
    return img


def save_gif(path: Path, frames: list[Image.Image], durations: list[int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    palette_frames = [frame.convert("P", palette=Image.Palette.ADAPTIVE, colors=64) for frame in frames]
    palette_frames[0].save(
        path,
        save_all=True,
        append_images=palette_frames[1:],
        duration=durations,
        loop=0,
        disposal=2,
        optimize=True,
    )


def generation_gifs(t: dict[str, Color], suffix: str) -> None:
    def frame(tokens: list[str], kinds: list[str]) -> Image.Image:
        return draw_generation_frame(tokens, kinds, t)

    save_gif(
        OUT / f"idlm-autoregressive-generation{suffix}.gif",
        [
            frame(["The", "?", "?", "?", "?"], ["active", "unknown", "unknown", "unknown", "unknown"]),
            frame(["The", "small", "?", "?", "?"], ["settled", "active", "unknown", "unknown", "unknown"]),
            frame(["The", "small", "cat", "?", "?"], ["settled", "settled", "active", "unknown", "unknown"]),
            frame(["The", "small", "cat", "sat", "?"], ["settled", "settled", "settled", "active", "unknown"]),
            frame(["The", "small", "cat", "sat", "down"], ["settled", "settled", "settled", "settled", "active"]),
        ],
        [900, 980, 980, 980, 1700],
    )
    save_gif(
        OUT / f"idlm-diffusion-generation{suffix}.gif",
        [
            frame(["?", "?", "?", "?", "?"], ["unknown"] * 5),
            frame(["The", "?", "cat", "?", "down"], ["active", "unknown", "active", "unknown", "active"]),
            frame(["The", "?", "cat", "?", "down"], ["settled", "unknown", "settled", "unknown", "settled"]),
            frame(["The", "small", "cat", "sat", "down"], ["settled", "active", "settled", "active", "settled"]),
            frame(["The", "small", "cat", "sat", "down"], ["settled"] * 5),
        ],
        [900, 980, 980, 980, 1700],
    )


def factorization_gifs(t: dict[str, Color], suffix: str) -> None:
    def frame(tokens: list[str], kinds: list[str], **options) -> Image.Image:
        return draw_factor_frame(tokens, kinds, t, **options)

    first = frame(
        ["The", "?", "?", "sleeping"],
        ["muted", "unknown", "unknown", "muted"],
        label="two linked blanks",
        arc="blue",
    )
    save_gif(
        OUT / f"idlm-factorization-large-step{suffix}.gif",
        [
            first,
            frame(
                ["The", "?", "?", "sleeping"],
                ["muted", "unknown", "unknown", "muted"],
                label="factorized large jump",
                noun_labels=True,
            ),
            frame(
                ["The", "cat", "are", "sleeping"],
                ["active", "bad", "bad", "active"],
                label="sampled independently",
                arc="red",
                broken_arc=True,
            ),
            frame(
                ["The", "cat", "are", "sleeping"],
                ["active", "bad", "bad", "active"],
                label="inconsistent sentence",
                tone="bad",
                arc="red",
                broken_arc=True,
                underline_bad=True,
            ),
        ],
        [900, 1050, 1200, 1500],
    )
    save_gif(
        OUT / f"idlm-factorization-small-steps{suffix}.gif",
        [
            first,
            frame(
                ["The", "cat", "?", "sleeping"],
                ["active", "active", "unknown", "active"],
                label="small step: noun",
                arc="blue",
                focus_index=1,
            ),
            frame(
                ["The", "cat", "is", "sleeping"],
                ["active", "active", "active", "active"],
                label="next step: verb",
                arc="aqua",
                focus_index=2,
            ),
            frame(
                ["The", "cat", "is", "sleeping"],
                ["active", "active", "active", "active"],
                label="consistent sentence",
                tone="good",
                arc="aqua",
            ),
        ],
        [900, 1050, 1200, 1500],
    )


def main() -> None:
    for name, theme in THEMES.items():
        suffix = "" if name == "dark" else f"-{name}"
        generation_gifs(theme, suffix)
        factorization_gifs(theme, suffix)


if __name__ == "__main__":
    main()
