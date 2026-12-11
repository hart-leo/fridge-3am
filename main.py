"""The Fridge at 3 A.M. — one image, drawn with the standard library only.

The joke, readable at thumbnail size: the fridge door is open in a dark
kitchen and the food is awake. A milk carton stands guard with a fork,
a cake with a slice missing pretends nothing happened, and three pickles
play poker around a bottle-cap table while the leftovers hold a meeting.
Writes a 1024x1024 PNG to /output/entry.png (MAKEFUN_OUTPUT_DIR overrides).
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx + 1, y + 1, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], y, nodes[i + 1] + 1, y + 1, c)


def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps)
        y = int(y0 + (y1 - y0) * s / steps)
        circle(x, y, w // 2, c)


def rrect(x0, y0, x1, y1, r, c):
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in [(x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)]:
        circle(cx, cy, r, c)


def eyes(cx, cy, gap=26, look=6, r=11):
    for dx in (-gap // 2, gap // 2):
        circle(cx + dx, cy, r, (255, 255, 255))
        circle(cx + dx + look, cy + 2, r // 2 + 1, (25, 25, 35))


def smile(cx, cy, r=16, c=(60, 35, 30)):
    for a in range(15, 166, 4):
        t = math.radians(a)
        circle(int(cx + r * math.cos(t)), int(cy + r * 0.62 * math.sin(t)), 3, c)


def draw():
    # dark kitchen, moon window, clock at three
    rect(0, 0, W, H, (16, 20, 42))
    rect(0, 880, W, H, (24, 22, 48))
    for i in range(9):
        line(i * 128, 880, i * 128 - 60, H, (34, 32, 64), 4)
    rrect(52, 70, 252, 300, 14, (38, 52, 92))
    rect(66, 84, 238, 286, (20, 34, 72))
    circle(180, 140, 34, (240, 238, 205))
    circle(164, 128, 30, (20, 34, 72))
    for x, y in [(95, 110), (120, 210), (210, 240), (90, 260)]:
        circle(x, y, 4, (230, 235, 255))
    line(152, 84, 152, 286, (38, 52, 92), 8)
    line(66, 185, 238, 185, (38, 52, 92), 8)
    circle(905, 150, 62, (235, 232, 215))
    circle(905, 150, 54, (250, 248, 235))
    line(905, 150, 905, 108, (40, 40, 55), 7)   # minute hand up
    line(905, 150, 940, 150, (40, 40, 55), 7)   # hour hand at 3

    # light spill on the floor
    poly([(330, 880), (700, 880), (860, H), (180, H)], (74, 78, 96))

    # fridge body and glowing interior
    rrect(300, 90, 720, 900, 34, (168, 182, 198))
    rrect(326, 116, 694, 874, 24, (255, 246, 205))
    rect(326, 116, 694, 874, (252, 240, 190))
    ellipse(510, 150, 150, 42, (255, 252, 220))
    circle(510, 140, 20, (255, 255, 240))  # the bulb
    for sy in (352, 574, 796):
        rect(340, sy, 680, sy + 14, (196, 205, 210))
        rect(340, sy + 14, 680, sy + 20, (160, 172, 182))

    # open door, angled to the right, with eggs and jars
    poly([(720, 110), (884, 176), (884, 842), (720, 900)], (150, 166, 186))
    poly([(736, 150), (862, 202), (862, 806), (736, 858)], (238, 232, 200))
    for i, sy in enumerate((330, 540, 730)):
        poly([(742, sy), (858, sy - 42), (858, sy - 18), (742, sy + 26)], (196, 205, 210))
    for i in range(4):
        ellipse(772 + i * 26, 300 - i * 2, 11, 15, (250, 244, 228))
    rrect(756, 428, 800, 516, 10, (214, 84, 70))
    rect(756, 428, 800, 448, (150, 50, 44))
    eyes(778, 478, 24, look=-6, r=9)
    rrect(812, 448, 850, 528, 10, (96, 168, 96))
    rect(812, 448, 850, 466, (60, 120, 64))
    eyes(831, 492, 20, look=-5, r=8)

    # --- top shelf: milk carton on guard duty, fork spear, colander helmet
    poly([(392, 210), (452, 168), (512, 210)], (90, 140, 220))
    rect(392, 210, 512, 352, (245, 248, 252))
    rect(392, 262, 512, 306, (90, 140, 220))
    circle(452, 284, 17, (255, 255, 255))
    eyes(452, 240, 34, look=8)
    line(438, 262, 466, 262, (60, 60, 80), 5)  # stern mouth
    ellipse(452, 176, 52, 24, (170, 178, 188))  # colander helmet
    for dx in (-30, -10, 10, 30):
        circle(452 + dx, 172, 4, (110, 120, 132))
    line(516, 330, 556, 196, (190, 196, 205), 7)  # fork spear
    for dx in (-12, 0, 12):
        line(556 + dx, 196, 556 + dx, 164, (210, 216, 224), 5)
    line(556, 196, 544, 196, (210, 216, 224), 5)
    line(392, 300, 356, 336, (245, 248, 252), 12)  # arm akimbo
    # cheese wedge neighbour, asleep
    poly([(560, 352), (660, 352), (660, 272)], (250, 196, 64))
    for cx, cy, r in [(622, 326, 13), (646, 300, 9), (596, 340, 8)]:
        circle(cx, cy, r, (232, 168, 40))
    line(612, 318, 634, 318, (120, 84, 20), 5)  # closed eye

    # --- middle shelf: cake with a slice gone, pretending innocence
    ellipse(500, 566, 132, 26, (210, 218, 226))  # plate
    rect(396, 452, 604, 560, (246, 214, 178))
    rect(396, 452, 604, 492, (250, 150, 178))   # pink frosting
    for x in range(408, 600, 36):
        ellipse(x, 494, 15, 12, (250, 150, 178))
    poly([(604, 452), (604, 560), (528, 560)], (252, 240, 190))  # missing slice
    poly([(560, 452), (528, 560), (548, 560), (578, 452)], (232, 192, 148))
    for cx, cy in [(580, 574), (606, 580), (556, 582)]:  # crumbs give it away
        circle(cx, cy, 5, (222, 178, 128))
    circle(452, 430, 20, (214, 40, 60))          # cherry
    line(452, 414, 470, 392, (90, 60, 40), 5)
    eyes(470, 522, 36, look=10)                  # guilty sideways look
    smile(470, 534, 13)
    line(604, 540, 648, 500, (190, 196, 205), 6)  # knife hidden behind
    poly([(648, 500), (668, 462), (640, 478)], (220, 226, 234))
    # jam jar witness
    rrect(632, 470, 684, 574, 12, (196, 60, 84))
    rect(632, 470, 684, 492, (140, 40, 60))
    eyes(658, 524, 24, look=-7, r=9)

    # --- bottom shelf: pickle poker game around a bottle-cap table
    ellipse(500, 742, 118, 34, (120, 84, 52))
    rect(488, 742, 512, 796, (96, 64, 40))
    for cx, cy, c in [(452, 730, (220, 60, 60)), (500, 720, (60, 110, 220)),
                      (548, 732, (240, 200, 60)), (500, 744, (240, 240, 240))]:
        ellipse(cx, cy, 20, 9, c)
    for cx, cy, ang in [(398, 690, -18), (602, 690, 18), (500, 648, 0)]:
        ellipse(cx, cy, 34, 62, (74, 150, 74))   # pickle body
        ellipse(cx - 10, cy - 18, 10, 30, (104, 182, 96))
        for dx, dy in [(-14, 8), (12, 22), (-6, 38)]:
            circle(cx + dx, cy + dy, 5, (52, 118, 54))
        eyes(cx, cy - 34, 26, look=5, r=9)
        smile(cx, cy - 18, 11)
        rect(cx - 26, cy + 6, cx + 2, cy + 42, (252, 252, 250))  # cards
        rect(cx + 2, cy + 6, cx + 28, cy + 42, (252, 252, 250))
        circle(cx - 12, cy + 22, 6, (214, 40, 60))
        circle(cx + 15, cy + 22, 6, (40, 40, 60))
    # leftover tub holding a meeting, tiny flag
    rrect(348, 806, 452, 868, 10, (240, 240, 244))
    rect(348, 806, 452, 824, (90, 140, 220))
    eyes(400, 846, 26, look=6, r=9)
    line(452, 806, 452, 758, (120, 90, 60), 5)
    poly([(452, 758), (496, 770), (452, 784)], (220, 60, 60))
    # carrot lookout on the crisper
    poly([(600, 796), (636, 796), (618, 700)], (240, 130, 50))
    for dx in (-16, 0, 16):
        line(618, 706, 618 + dx, 664, (70, 160, 80), 7)
    eyes(618, 748, 22, look=-6, r=8)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
