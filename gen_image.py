#!/usr/bin/env python3
"""Deterministic 1024x1024 mosaic of 27 Nov 2026 world news."""

import os

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
OUT_NAME = "entry.png"

NAVY = (12, 22, 36)
NAVY_MID = (20, 34, 54)
CARD = (24, 40, 62)
CARD_INNER = (18, 30, 48)
GOLD = (214, 166, 62)
GOLD_DIM = (168, 128, 42)
CREAM = (244, 238, 220)
WHITE = (236, 240, 244)
MUTED = (168, 178, 190)
LINE = (48, 68, 92)

RED = (196, 48, 48)
ORANGE = (220, 118, 52)
BLUE = (72, 122, 176)
TEAL = (46, 150, 138)
GREEN = (92, 148, 78)
STEEL = (74, 128, 168)

FONT_REGULAR = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
)
FONT_BOLD = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
)


def load_font(candidates, size):
    for path in candidates:
        if os.path.isfile(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def measure(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap_text(draw, text, font, max_width):
    chunks = [part.strip() for part in text.replace(";", ";|").split("|") if part.strip()]
    lines = []
    for chunk in chunks:
        words = chunk.split()
        current = ""
        for word in words:
            trial = word if not current else current + " " + word
            width, _ = measure(draw, trial, font)
            if width <= max_width or not current:
                current = trial
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def draw_wrapped(draw, text, font, xy, max_width, fill, line_gap=6):
    x, y = xy
    lines = wrap_text(draw, text, font, max_width)
    cursor = y
    for line in lines:
        draw.text((x, cursor), line, font=font, fill=fill)
        _, h = measure(draw, line, font)
        cursor += h + line_gap
    return cursor


def icon_drone(draw, box, color, accent):
    x, y, s = box[0], box[1], box[2] - box[0]
    body = [
        x + int(s * 0.32),
        y + int(s * 0.40),
        x + int(s * 0.68),
        y + int(s * 0.64),
    ]
    draw.rounded_rectangle(body, radius=8, fill=color)
    draw.line(
        [(x + int(s * 0.16), y + int(s * 0.22)), (x + int(s * 0.84), y + int(s * 0.78))],
        fill=accent,
        width=3,
    )
    draw.line(
        [(x + int(s * 0.84), y + int(s * 0.22)), (x + int(s * 0.16), y + int(s * 0.78))],
        fill=accent,
        width=3,
    )
    r = max(5, int(s * 0.10))
    for px, py in ((0.18, 0.20), (0.82, 0.20), (0.18, 0.80), (0.82, 0.80)):
        cx = x + int(s * px)
        cy = y + int(s * py)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=accent)
    draw.polygon(
        [
            (x + int(s * 0.50), y + int(s * 0.66)),
            (x + int(s * 0.44), y + int(s * 0.90)),
            (x + int(s * 0.56), y + int(s * 0.90)),
        ],
        fill=accent,
    )


def icon_refinery(draw, box, color, accent):
    x, y, s = box[0], box[1], box[2] - box[0]
    draw.ellipse(
        [x + int(s * 0.08), y + int(s * 0.52), x + int(s * 0.40), y + int(s * 0.88)],
        outline=color,
        width=3,
    )
    draw.rectangle(
        [x + int(s * 0.44), y + int(s * 0.38), x + int(s * 0.62), y + int(s * 0.88)],
        outline=color,
        width=3,
    )
    draw.rectangle(
        [x + int(s * 0.68), y + int(s * 0.24), x + int(s * 0.88), y + int(s * 0.88)],
        outline=color,
        width=3,
    )
    draw.rectangle(
        [x + int(s * 0.74), y + int(s * 0.08), x + int(s * 0.82), y + int(s * 0.24)],
        fill=color,
    )
    draw.polygon(
        [
            (x + int(s * 0.78), y + int(s * 0.00)),
            (x + int(s * 0.68), y + int(s * 0.16)),
            (x + int(s * 0.88), y + int(s * 0.16)),
        ],
        fill=accent,
    )
    draw.line(
        [(x + int(s * 0.20), y + int(s * 0.88)), (x + int(s * 0.88), y + int(s * 0.88))],
        fill=color,
        width=3,
    )


def icon_barrage(draw, box, color, accent):
    x, y, s = box[0], box[1], box[2] - box[0]
    r = max(4, int(s * 0.07))
    for row in range(3):
        for col in range(4):
            cx = x + int(s * (0.16 + col * 0.23))
            cy = y + int(s * (0.22 + row * 0.28))
            fill = color if (row + col) % 2 == 0 else accent
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
            draw.line([(cx - r - 4, cy), (cx + r + 4, cy)], fill=fill, width=2)


def icon_eu(draw, box, color, accent):
    x, y, s = box[0], box[1], box[2] - box[0]
    draw.rectangle(
        [x + int(s * 0.14), y + int(s * 0.28), x + int(s * 0.86), y + int(s * 0.38)],
        fill=accent,
    )
    for i in range(4):
        bx = x + int(s * (0.20 + i * 0.16))
        draw.rectangle(
            [bx, y + int(s * 0.38), bx + int(s * 0.10), y + int(s * 0.78)],
            fill=color,
        )
    draw.rectangle(
        [x + int(s * 0.14), y + int(s * 0.78), x + int(s * 0.86), y + int(s * 0.88)],
        fill=color,
    )
    draw.line(
        [(x + int(s * 0.28), y + int(s * 0.08)), (x + int(s * 0.72), y + int(s * 0.24))],
        fill=accent,
        width=3,
    )
    draw.line(
        [(x + int(s * 0.72), y + int(s * 0.08)), (x + int(s * 0.28), y + int(s * 0.24))],
        fill=accent,
        width=3,
    )


def icon_ebola(draw, box, color, accent):
    x, y, s = box[0], box[1], box[2] - box[0]
    cx = x + s // 2
    cy = y + s // 2
    core = max(8, int(s * 0.16))
    draw.ellipse([cx - core, cy - core, cx + core, cy + core], fill=color)
    spikes = (
        (0, -1),
        (0.7, -0.7),
        (1, 0),
        (0.7, 0.7),
        (0, 1),
        (-0.7, 0.7),
        (-1, 0),
        (-0.7, -0.7),
    )
    arm = int(s * 0.36)
    tip = max(4, int(s * 0.07))
    for dx, dy in spikes:
        ex = cx + int(dx * arm)
        ey = cy + int(dy * arm)
        draw.line([(cx, cy), (ex, ey)], fill=accent, width=3)
        draw.ellipse([ex - tip, ey - tip, ex + tip, ey + tip], fill=accent)


def icon_election(draw, box, color, accent):
    x, y, s = box[0], box[1], box[2] - box[0]
    draw.rectangle(
        [x + int(s * 0.18), y + int(s * 0.44), x + int(s * 0.44), y + int(s * 0.88)],
        fill=color,
    )
    draw.rectangle(
        [x + int(s * 0.56), y + int(s * 0.40), x + int(s * 0.82), y + int(s * 0.88)],
        fill=accent,
    )
    draw.rectangle(
        [x + int(s * 0.22), y + int(s * 0.12), x + int(s * 0.78), y + int(s * 0.30)],
        outline=color,
        width=3,
    )
    draw.line(
        [(x + int(s * 0.50), y + int(s * 0.06)), (x + int(s * 0.50), y + int(s * 0.12))],
        fill=color,
        width=3,
    )
    draw.line(
        [(x + int(s * 0.14), y + int(s * 0.88)), (x + int(s * 0.86), y + int(s * 0.88))],
        fill=MUTED,
        width=2,
    )


PANELS = (
    {
        "title": "KUWAIT DRONE ATTACK",
        "body": "Two Italian technicians killed in a drone strike; Italy and Kuwait blame Iran, Tehran denies it.",
        "accent": RED,
        "icon": icon_drone,
        "index": "01",
    },
    {
        "title": "JAZAN REFINERY HIT",
        "body": "Houthi forces strike Saudi Aramco's Jazan refinery; Riyadh intercepts missiles aimed at the capital.",
        "accent": ORANGE,
        "icon": icon_refinery,
        "index": "02",
    },
    {
        "title": "155-DRONE BARRAGE",
        "body": "Russia launches 155 drones at Ukraine overnight; Zelenskyy warns of a major strike on the power grid.",
        "accent": BLUE,
        "icon": icon_barrage,
        "index": "03",
    },
    {
        "title": "EU BUDGET DEADLOCK",
        "body": "EU leaders fail to agree the 2028-2034 budget after marathon talks; Ukraine loan pushed to December.",
        "accent": TEAL,
        "icon": icon_eu,
        "index": "04",
    },
    {
        "title": "EBOLA PASSES 12,000",
        "body": "Congo's Ebola outbreak tops 12,000 cases as fighting in Ituri drives responders out.",
        "accent": GREEN,
        "icon": icon_ebola,
        "index": "05",
    },
    {
        "title": "NZ ELECTION DEADLOCK",
        "body": "Final count leaves New Zealand's coalition on 65 of 130 seats, short of a majority.",
        "accent": STEEL,
        "icon": icon_election,
        "index": "06",
    },
)


def draw_header(draw, fonts):
    header_h = 96
    draw.rectangle([0, 0, SIZE, header_h], fill=NAVY_MID)
    draw.rectangle([0, 0, SIZE, 6], fill=GOLD)
    draw.rectangle([0, header_h - 3, SIZE, header_h], fill=GOLD_DIM)
    date_font, title_font, kicker_font = fonts
    draw.text((28, 18), "27 NOV 2026", font=date_font, fill=GOLD)
    title = "WORLD NEWS IN ONE IMAGE"
    tw, _ = measure(draw, title, title_font)
    draw.text(((SIZE - tw) // 2, 42), title, font=title_font, fill=CREAM)
    kicker = "SIX STORIES  ·  ONE FRAME"
    kw, _ = measure(draw, kicker, kicker_font)
    draw.text((SIZE - 28 - kw, 18), kicker, font=kicker_font, fill=MUTED)
    return header_h


def draw_panel(draw, rect, panel, fonts):
    x0, y0, x1, y1 = rect
    title_font, body_font, index_font = fonts
    draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD)
    draw.rectangle([x0, y0, x0 + 8, y1], fill=panel["accent"])
    pad = 18
    inner_x = x0 + 8 + pad
    inner_y = y0 + pad
    inner_right = x1 - pad
    icon_s = 72
    icon_box = [inner_x, inner_y + 6, inner_x + icon_s, inner_y + 6 + icon_s]
    draw.rounded_rectangle(
        [icon_box[0] - 6, icon_box[1] - 6, icon_box[2] + 6, icon_box[3] + 6],
        radius=10,
        fill=CARD_INNER,
    )
    panel["icon"](draw, icon_box, panel["accent"], GOLD)

    text_x = icon_box[2] + 16
    text_w = inner_right - text_x
    draw.text((text_x, inner_y), panel["index"], font=index_font, fill=panel["accent"])
    title_y = inner_y + 22
    title_lines = wrap_text(draw, panel["title"], title_font, text_w)
    cursor = title_y
    for line in title_lines:
        draw.text((text_x, cursor), line, font=title_font, fill=CREAM)
        _, h = measure(draw, line, title_font)
        cursor += h + 4

    body_y = max(icon_box[3] + 14, cursor + 10)
    draw.line([(inner_x, body_y - 8), (inner_right, body_y - 8)], fill=LINE, width=1)
    max_body_w = inner_right - inner_x
    draw_wrapped(
        draw,
        panel["body"],
        body_font,
        (inner_x, body_y),
        max_body_w,
        MUTED,
        line_gap=5,
    )


def main():
    img = Image.new("RGB", (SIZE, SIZE), NAVY)
    draw = ImageDraw.Draw(img)

    date_font = load_font(FONT_BOLD, 20)
    header_title_font = load_font(FONT_BOLD, 28)
    kicker_font = load_font(FONT_REGULAR, 12)
    title_font = load_font(FONT_BOLD, 18)
    body_font = load_font(FONT_REGULAR, 14)
    index_font = load_font(FONT_BOLD, 13)

    header_h = draw_header(draw, (date_font, header_title_font, kicker_font))

    margin = 18
    gap = 14
    grid_top = header_h + margin
    grid_left = margin
    grid_w = SIZE - margin * 2
    grid_h = SIZE - grid_top - margin
    col_w = (grid_w - gap) // 2
    row_h = (grid_h - gap * 2) // 3

    for i, panel in enumerate(PANELS):
        col = i % 2
        row = i // 2
        x0 = grid_left + col * (col_w + gap)
        y0 = grid_top + row * (row_h + gap)
        x1 = x0 + col_w
        y1 = y0 + row_h
        draw_panel(draw, (x0, y0, x1, y1), panel, (title_font, body_font, index_font))

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), OUT_NAME)
    img.save(out_path, format="PNG", optimize=True, compress_level=9)


if __name__ == "__main__":
    main()
