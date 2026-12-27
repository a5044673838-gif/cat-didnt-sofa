#!/usr/bin/env python3
"""The cat who definitely didn't touch the sofa.

Pure-stdlib procedural drawing: a tiny rasterizer (rects, ellipses,
polygons, thick lines) plus a PNG encoder built on zlib/struct.
Writes one PNG (<=1024x1024, <=1 MiB, no text) to $ENTRY_OUT or
/output/entry.png, falling back to ./entry.png if /output is absent.
"""
import math
import os
import struct
import zlib

W, H = 1024, 1024
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        base = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = base + x * 3
            px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        if not 0 <= y < H:
            continue
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx + 1, y + 1, c)


def polygon(points, c):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        xs = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(xs[i], y, xs[i + 1] + 1, y + 1, c)


def line(x0, y0, x1, y1, c, thick=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = thick // 2
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, r, r, c)


def arc(cx, cy, rx, ry, a0, a1, c, thick=6):
    steps = 120
    for s in range(steps + 1):
        a = a0 + (a1 - a0) * s / steps
        ellipse(int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a)),
                thick // 2, thick // 2, c)


# Palette
WALL = (168, 216, 208)
WALL_D = (140, 196, 188)
FLOOR = (196, 148, 102)
FLOOR_D = (172, 126, 84)
SOFA = (214, 96, 62)
SOFA_D = (186, 74, 48)
SOFA_L = (232, 124, 86)
CUSH = (240, 168, 84)
CAT = (250, 240, 220)
CAT_D = (232, 214, 186)
PINK = (244, 160, 170)
DARK = (52, 44, 44)
WHITE = (255, 255, 255)
GOLD = (250, 204, 72)


def draw():
    # Room: wall + floor + skirting
    rect(0, 0, W, 700, WALL)
    for x in range(0, W, 128):
        rect(x, 0, x + 4, 700, WALL_D)
    rect(0, 700, W, H, FLOOR)
    for y in range(724, H, 56):
        rect(0, y, W, y + 4, FLOOR_D)
    rect(0, 688, W, 706, WHITE)
    # Rug
    ellipse(500, 920, 460, 86, (150, 84, 96))
    ellipse(500, 920, 400, 66, (176, 104, 116))

    # ---- Sofa (center-left, big and bold) ----
    rect(90, 830, 130, 880, DARK)          # legs
    rect(620, 830, 660, 880, DARK)
    rect(70, 360, 690, 700, SOFA)          # back
    rect(70, 360, 690, 410, SOFA_L)
    rect(70, 640, 690, 840, SOFA_D)        # seat base
    rect(40, 520, 150, 850, SOFA)          # left arm
    rect(610, 520, 720, 850, SOFA)         # right arm
    ellipse(95, 525, 55, 34, SOFA_L)
    ellipse(665, 525, 55, 34, SOFA_L)
    # Back cushions
    rect(160, 410, 370, 640, SOFA_L)
    rect(390, 410, 600, 640, SOFA_L)
    # Seat cushions: left intact, right wrecked
    rect(160, 640, 375, 760, CUSH)
    rect(385, 640, 600, 760, CUSH)
    # Cat-shaped dent in right seat cushion (dark hollow + ears)
    ellipse(492, 712, 88, 40, (196, 128, 58))
    ellipse(492, 706, 70, 30, (172, 106, 44))
    polygon([(448, 684), (458, 656), (472, 682)], (172, 106, 44))
    polygon([(512, 682), (526, 656), (536, 684)], (172, 106, 44))
    # Claw marks: three pale gouges on left back cushion + arm
    for i in range(3):
        line(210 + i * 34, 450, 196 + i * 34, 590, (252, 226, 196), 11)
        line(210 + i * 34, 450, 196 + i * 34, 590, (150, 66, 44), 4)
    for i in range(3):
        line(78 + i * 26, 580, 68 + i * 26, 700, (252, 226, 196), 9)
    # Stuffing bursting from a dark tear
    polygon([(296, 596), (352, 514), (384, 548), (330, 618)], (120, 48, 32))
    for cx, cy, r in [(330, 560, 30), (362, 540, 24), (306, 536, 22), (340, 590, 20)]:
        ellipse(cx, cy, r, r - 6, WHITE)
    # Fur tufts: little zigzag clumps in the cat's cream + ginger
    for cx, cy in [(250, 720), (430, 660), (560, 735), (200, 800),
                   (500, 820), (640, 800), (330, 855), (720, 875)]:
        pts = [(cx - 22, cy), (cx - 12, cy - 13), (cx - 4, cy - 2),
               (cx + 4, cy - 15), (cx + 12, cy - 3), (cx + 22, cy - 11),
               (cx + 18, cy + 5), (cx - 16, cy + 5)]
        polygon(pts, CAT)
        line(cx - 10, cy + 1, cx + 8, cy - 4, CUSH, 5)
    # Toppled cushion on the floor, leaning by the sofa
    polygon([(120, 880), (300, 830), (340, 950), (160, 1000)], CUSH)
    polygon([(150, 885), (295, 845), (322, 935), (180, 972)], (222, 146, 66))
    for i in range(3):
        line(200 + i * 30, 880, 215 + i * 30, 945, (252, 226, 196), 8)

    # Paw prints leading from sofa to the cat
    for cx, cy, s in [(700, 900, 1.0), (760, 930, 1.0), (815, 905, 1.0)]:
        ellipse(cx, cy, int(16 * s), int(13 * s), FLOOR_D)
        for dx in (-18, -6, 6, 18):
            ellipse(cx + dx, cy - 20, 6, 8, FLOOR_D)

    # ---- The cat: prim, wide-eyed, paws together ----
    cx = 855
    # Tail curled neatly low in front, tip tucked by the paws
    arc(cx, 872, 112, 58, math.radians(25), math.radians(160), CAT_D, 34)
    arc(cx, 872, 112, 58, math.radians(25), math.radians(160), CAT, 24)
    ellipse(cx + 104, 902, 20, 15, CUSH)
    # Body (sitting upright, pear shape)
    ellipse(cx, 760, 104, 150, CAT)
    ellipse(cx, 800, 78, 104, WHITE)
    # Front legs straight down, paws together
    rect(cx - 44, 790, cx - 6, 920, CAT)
    rect(cx + 6, 790, cx + 44, 920, CAT)
    ellipse(cx - 25, 926, 30, 17, CAT)
    ellipse(cx + 25, 926, 30, 17, CAT)
    line(cx, 800, cx, 918, CAT_D, 5)
    for dx in (-25, 25):
        line(cx + dx - 10, 920, cx + dx - 10, 934, CAT_D, 4)
        line(cx + dx + 10, 920, cx + dx + 10, 934, CAT_D, 4)
    # Head
    polygon([(cx - 88, 560), (cx - 78, 452), (cx - 22, 522)], CAT)   # ears
    polygon([(cx + 88, 560), (cx + 78, 452), (cx + 22, 522)], CAT)
    polygon([(cx - 76, 542), (cx - 70, 480), (cx - 38, 522)], PINK)
    polygon([(cx + 76, 542), (cx + 70, 480), (cx + 38, 522)], PINK)
    ellipse(cx, 580, 102, 92, CAT)
    # Ginger patches (matches the fur evidence), clear of the face
    ellipse(cx - 58, 508, 30, 16, CUSH)
    ellipse(cx - 84, 760, 22, 40, CUSH)
    # Huge innocent eyes looking up-left, away from the sofa
    for dx in (-40, 40):
        ellipse(cx + dx, 578, 27, 34, WHITE)
        ellipse(cx + dx - 7, 568, 16, 22, DARK)
        ellipse(cx + dx - 12, 558, 6, 8, WHITE)
    # Raised innocent brows
    arc(cx - 40, 540, 30, 16, math.radians(200), math.radians(340), CAT_D, 7)
    arc(cx + 40, 540, 30, 16, math.radians(200), math.radians(340), CAT_D, 7)
    # Tiny nose + small "who, me?" mouth
    polygon([(cx - 11, 612), (cx + 11, 612), (cx, 626)], PINK)
    arc(cx - 13, 626, 14, 11, math.radians(15), math.radians(150), DARK, 5)
    arc(cx + 13, 626, 14, 11, math.radians(30), math.radians(165), DARK, 5)
    # Whiskers
    for dy, tilt in [(-8, -14), (6, 0), (20, 14)]:
        line(cx - 52, 612 + dy, cx - 128, 612 + dy + tilt, CAT_D, 4)
        line(cx + 52, 612 + dy, cx + 128, 612 + dy + tilt, CAT_D, 4)
    # Halo of innocence, floating above the ears
    arc(cx, 428, 66, 20, 0, math.radians(360), GOLD, 13)
    arc(cx, 428, 66, 20, 0, math.radians(360), (255, 232, 150), 5)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    draw()
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        size = write_png(out)
    except OSError:
        out = "entry.png"
        size = write_png(out)
    print(f"wrote {out} {W}x{H} {size} bytes")


if __name__ == "__main__":
    main()
