#!/usr/bin/env python3
"""Generate local cyberpunk GIF assets for the GitHub profile README."""

from pathlib import Path
import argparse
import math
import random
import textwrap

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
GREEN = "#39FF14"
TERMINAL = "#00FF66"
CYAN = "#00D9FF"
WHITE = "#E5F2E9"
GREY = "#82918A"
BLACK = "#050706"
SURFACE = "#07130B"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/consolab.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    ]
    if bold:
        candidates.insert(0, "C:/Windows/Fonts/consolab.ttf")
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default()


def save_gif(frames, path: Path, duration: int = 90, loop: int = 0) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frames = [frame.convert("P", palette=Image.Palette.ADAPTIVE, colors=32) for frame in frames]
    frames[0].save(
        path,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=loop,
        optimize=True,
        disposal=2,
    )


def scanline(draw: ImageDraw.ImageDraw, size, offset: int) -> None:
    width, height = size
    y = offset % height
    draw.line((0, y, width, y), fill="#0D2A15", width=1)
    draw.line((0, y + 3, width, y + 3), fill="#020403", width=1)


def generate_matrix(seed: int = 39) -> None:
    random.seed(seed)
    width, height = 320, 180
    chars = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ<>/\\{}[]#$"
    columns = [random.uniform(-180, 180) for _ in range(42)]
    speeds = [random.randint(2, 5) for _ in range(42)]
    frames = []
    for frame_index in range(24):
        image = Image.new("RGB", (width, height), BLACK)
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, width - 1, height - 1), outline="#0A2010")
        mono = font(11, bold=True)
        for column in range(42):
            x = column * 8
            head = int(columns[column] + frame_index * speeds[column]) % (height + 180)
            for row in range(random.randint(4, 8)):
                y = head - row * 13
                if -20 < y < height:
                    char = random.choice(chars)
                    strength = 255 if row == 0 else max(35, 150 - row * 25)
                    draw.text((x, y), char, font=mono, fill=(0, strength, 68 if row > 2 else 45))
        scanline(draw, (width, height), frame_index * 8)
        frames.append(image.resize((640, 180), Image.Resampling.BOX))
    save_gif(frames, ASSETS / "hero" / "matrix-rain.gif", 95)


def generate_identity() -> None:
    width, height = 960, 220
    name = "EMMANUEL S."
    subtitle = "DEVELOPER // BUILDER // EXPLORER"
    frames = []
    name_font = font(66, bold=True)
    sub_font = font(19)
    cursor_font = font(20, bold=True)
    for frame_index in range(40):
        image = Image.new("RGB", (width, height), SURFACE)
        draw = ImageDraw.Draw(image)
        draw.rectangle((1, 1, width - 2, height - 2), outline="#12391B")
        for x in range(0, width, 32):
            draw.line((x, 0, x, height), fill="#09170C")
        for y in range(0, height, 32):
            draw.line((0, y, width, y), fill="#09170C")
        if frame_index < 28:
            count = max(1, int((frame_index / 28) * len(name)))
            shown = name[:count]
        else:
            shown = name
        name_box = draw.textbbox((0, 0), shown, font=name_font)
        name_width = name_box[2] - name_box[0]
        name_x = (width - name_width) // 2
        name_y = 48
        if frame_index % 13 in (10, 11) and frame_index < 30:
            draw.text((name_x - 3, name_y), shown, font=name_font, fill="#00D9FF")
            draw.text((name_x + 3, name_y), shown, font=name_font, fill="#39FF14")
        else:
            draw.text((name_x, name_y), shown, font=name_font, fill=GREEN)
        sub_count = max(0, int(max(0, frame_index - 20) / 20 * len(subtitle)))
        sub_shown = subtitle[:sub_count]
        sub_box = draw.textbbox((0, 0), sub_shown, font=sub_font)
        sub_width = sub_box[2] - sub_box[0]
        sub_y = 150
        draw.text(((width - sub_width) // 2, sub_y), sub_shown, font=sub_font, fill=GREY)
        if frame_index % 8 < 5:
            cursor_x = (width - sub_width) // 2 + sub_width + 8
            draw.text((cursor_x, sub_y), "_", font=cursor_font, fill=TERMINAL)
        scanline(draw, (width, height), frame_index * 11)
        frames.append(image)
    save_gif(frames, ASSETS / "hero" / "identity.gif", 85)


def generate_terminal() -> None:
    width, height = 960, 420
    lines = [
        ("INITIALIZING SESSION...", GREEN),
        ("", GREEN),
        ("> loading user profile...", GREY),
        ("> identifying developer...", GREY),
        ("> scanning interests...", GREY),
        ("> loading development environment...", GREY),
        ("", GREEN),
        ("USER: EMMANUEL S.", WHITE),
        ("ROLE: DEVELOPER / MCA STUDENT", WHITE),
        ("", GREEN),
        ("INTERESTS:", TERMINAL),
        ("[+] SOFTWARE DEVELOPMENT", CYAN),
        ("[+] WEB ENGINEERING", CYAN),
        ("[+] 3D GRAPHICS", CYAN),
        ("[+] CYBERSECURITY", CYAN),
        ("[+] SYSTEMS & COMPUTING", CYAN),
        ("", GREEN),
        ("STATUS: ONLINE", GREEN),
        ("root@emmanuel:~$", WHITE),
    ]
    frames = []
    mono = font(17)
    cursor = font(18, bold=True)
    visible_chars = 0
    total_text = sum(len(text) for text, _ in lines)
    for frame_index in range(52):
        image = Image.new("RGB", (width, height), BLACK)
        draw = ImageDraw.Draw(image)
        draw.rectangle((1, 1, width - 2, height - 2), outline="#16351C")
        draw.text((24, 18), "SESSION://EMMANUEL-S", font=font(13, bold=True), fill=GREY)
        draw.text((width - 142, 18), "[ SECURE ]", font=font(13, bold=True), fill=GREEN)
        draw.line((24, 42, width - 24, 42), fill="#12391B")
        current = int((frame_index / 43) * total_text)
        remaining = current
        y = 58
        for text, color in lines:
            if remaining <= 0:
                break
            visible = text[:remaining]
            remaining -= len(text)
            if visible:
                draw.text((32, y), visible, font=mono, fill=color)
            y += 17
        if frame_index % 8 < 5:
            draw.text((32 + len(lines[-1][0]) * 10, y - 17), "_", font=cursor, fill=TERMINAL)
        scanline(draw, (width, height), frame_index * 7)
        frames.append(image)
    save_gif(frames, ASSETS / "hero" / "terminal.gif", 100)


def generate_avatar() -> None:
    width, height = 600, 280
    frames = []
    pixels = [
        "....XXXXXXXX....",
        "..XXXXXXXXXXXX..",
        ".XX.X.X.X.X.XX.",
        ".XXXXXXXXXXXXXX.",
        "XX.XXXXXXXX.XX",
        "X..X......X..X",
        "X..X.XXX..X..X",
        "..X.XXX.XX.X...",
        "...XXXXXXXX...",
        "..XXX.XX.XXX..",
        ".XXXXXXXXXXXX.",
        ".X.XXXXXXXX.X.",
        ".X.XX....XX.X.",
        "..XX......XX..",
    ]
    for frame_index in range(28):
        image = Image.new("RGB", (width, height), SURFACE)
        draw = ImageDraw.Draw(image)
        draw.rectangle((1, 1, width - 2, height - 2), outline="#12391B")
        label = "[ DIGITAL IDENTITY // ABSTRACT SIGNAL ]"
        draw.text((36, 18), label, font=font(13, bold=True), fill=GREY)
        scale = 10
        ox = (width - len(pixels[0]) * scale) // 2
        oy = 44
        for row, line in enumerate(pixels):
            for col, char in enumerate(line):
                if char == "X":
                    flicker = frame_index % 17 in (4, 5) and (row + col) % 11 == 0
                    color = CYAN if flicker else GREEN
                    draw.rectangle((ox + col * scale, oy + row * scale,
                                    ox + (col + 1) * scale - 2, oy + (row + 1) * scale - 2),
                                   fill=color)
        draw.text((36, height - 38), "SIGNAL: STABLE", font=font(13, bold=True), fill=GREY)
        if frame_index % 10 < 6:
            draw.text((width - 190, height - 38), "NODE: ES-01", font=font(13, bold=True), fill=GREEN)
        frames.append(image)
    save_gif(frames, ASSETS / "identity" / "digital-avatar.gif", 120)


def generate_technology() -> None:
    width, height = 920, 180
    groups = [
        ("CORE", ["C", "JS", "TS", "HTML", "CSS"]),
        ("GRAPHICS", ["REACT", "THREE.JS", "WEBGL"]),
        ("ENV", ["GIT", "GITHUB", "VS CODE", "NPM", "POWER SHELL"]),
    ]
    frames = []
    for frame_index in range(32):
        image = Image.new("RGB", (width, height), BLACK)
        draw = ImageDraw.Draw(image)
        draw.rectangle((1, 1, width - 2, height - 2), outline="#12391B")
        block_width = 280
        for gi, (title, items) in enumerate(groups):
            x = 20 + gi * 300
            draw.text((x, 18), f"// {title}", font=font(13, bold=True), fill=GREY)
            active = (frame_index // 4 + gi) % len(items)
            y = 52
            for ii, item in enumerate(items):
                is_active = ii == active
                color = GREEN if is_active else "#1A5F2B"
                text_color = BLACK if is_active else GREY
                draw.rectangle((x, y, x + block_width - 20, y + 20), outline=color, fill=color if is_active else BLACK)
                draw.text((x + 8, y + 3), item, font=font(11, bold=True), fill=text_color)
                y += 24
        frames.append(image)
    save_gif(frames, ASSETS / "technology" / "technology-showcase.gif", 110)


def generate_separator() -> None:
    width, height = 920, 34
    frames = []
    for frame_index in range(18):
        image = Image.new("RGB", (width, height), BLACK)
        draw = ImageDraw.Draw(image)
        y = 16
        draw.line((20, y, width - 20, y), fill="#12391B")
        head = int((frame_index / 18) * (width - 40)) + 20
        draw.rectangle((head - 35, y - 1, head + 35, y + 1), fill="#39FF14")
        draw.text((head - 24, y - 7), "NEXT", font=font(10, bold=True), fill=BLACK)
        frames.append(image)
    save_gif(frames, ASSETS / "separators" / "data-transfer.gif", 110)


def parse_args():
    parser = argparse.ArgumentParser(description="Generate EmmanuelS-dev profile GIF assets")
    parser.add_argument("--seed", type=int, default=39)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    generate_matrix(args.seed)
    generate_identity()
    generate_terminal()
    generate_avatar()
    generate_technology()
    generate_separator()
    print("Generated profile assets in:", ASSETS)


if __name__ == "__main__":
    main()
