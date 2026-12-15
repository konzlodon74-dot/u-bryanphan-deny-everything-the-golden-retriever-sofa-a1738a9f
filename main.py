"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Editorial cartoon drawn with PIL only. A golden retriever sits proudly
in the middle of a sofa cushion that has clearly exploded, wearing the
calm face of a dog certain that nothing happened at all.
"""
import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024
INK = (74, 44, 28)
WALL = (250, 231, 197)
WALL_LOW = (244, 214, 170)
FLOOR = (176, 116, 72)
FLOOR_LINE = (150, 94, 56)
RUG = (196, 84, 74)
RUG_EDGE = (236, 196, 140)
SOFA = (47, 122, 133)
SOFA_DARK = (34, 94, 104)
SOFA_LIGHT = (74, 150, 158)
CUSHION = (58, 138, 148)
HOLE = (38, 62, 66)
FLUFF = (255, 253, 247)
FLUFF_SHADE = (232, 226, 214)
GOLD = (232, 168, 76)
GOLD_DARK = (201, 130, 52)
GOLD_LIGHT = (246, 196, 112)
CREAM = (253, 238, 205)
PINK = (244, 138, 148)

random.seed(7)
img = Image.new("RGB", (W, H), WALL)
d = ImageDraw.Draw(img, "RGBA")


def ellipse(box, fill, outline=INK, width=6):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(box, radius, fill, outline=INK, width=6):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def cloud(cx, cy, scale, shade=True):
    """One puffy cluster of cushion stuffing."""
    blobs = [(-46, 8, 34), (-18, -14, 42), (16, -18, 46), (46, 6, 34), (0, 12, 44)]
    for dx, dy, r in blobs:
        x, y, rr = cx + dx * scale, cy + dy * scale, r * scale
        d.ellipse([x - rr, y - rr * 0.82, x + rr, y + rr * 0.82],
                  fill=FLUFF_SHADE if shade else FLUFF)
    for dx, dy, r in blobs:
        x, y, rr = cx + dx * scale, cy + dy * scale - 5 * scale, r * scale * 0.92
        d.ellipse([x - rr, y - rr * 0.82, x + rr, y + rr * 0.82], fill=FLUFF)
    # a few ink arcs so the fluff reads against the pale wall
    for dx, dy, r in blobs[1:4]:
        x, y, rr = cx + dx * scale, cy + dy * scale - 5 * scale, r * scale * 0.92
        d.arc([x - rr, y - rr * 0.82, x + rr, y + rr * 0.82], 140, 330,
              fill=(196, 186, 168), width=max(2, int(3 * scale)))


def feather(cx, cy, angle, length=46):
    pts = []
    for t in range(0, 101, 10):
        f = t / 100.0
        wdt = math.sin(f * math.pi) * 13
        pts.append((cx + math.cos(angle) * length * (f - 0.5)
                    - math.sin(angle) * wdt,
                    cy + math.sin(angle) * length * (f - 0.5)
                    + math.cos(angle) * wdt))
    for t in range(100, -1, -10):
        f = t / 100.0
        wdt = math.sin(f * math.pi) * 13
        pts.append((cx + math.cos(angle) * length * (f - 0.5)
                    + math.sin(angle) * wdt,
                    cy + math.sin(angle) * length * (f - 0.5)
                    - math.cos(angle) * wdt))
    d.polygon(pts, fill=FLUFF, outline=(196, 186, 168))
    d.line([cx - math.cos(angle) * length * 0.5, cy - math.sin(angle) * length * 0.5,
            cx + math.cos(angle) * length * 0.5, cy + math.sin(angle) * length * 0.5],
           fill=(196, 186, 168), width=2)


# ---- room -------------------------------------------------------------
d.rectangle([0, 700, W, H], fill=FLOOR)
for i in range(6):
    y = 700 + i * 56
    d.line([0, y, W, y], fill=FLOOR_LINE, width=4)
d.rectangle([0, 668, W, 702], fill=WALL_LOW)
d.line([0, 668, W, 668], fill=INK, width=5)
# picture frame, knocked crooked by the blast
frame = [(118, 96), (330, 74), (344, 252), (132, 276)]
d.polygon(frame, fill=(255, 248, 230), outline=INK, width=7)
d.polygon([(150, 118), (302, 100), (312, 230), (160, 248)],
          fill=(168, 214, 226), outline=INK, width=4)
ellipse([196, 128, 252, 184], (250, 204, 92), width=4)
d.polygon([(160, 248), (226, 176), (312, 230)], fill=(120, 178, 120), outline=INK, width=4)
# window light patch on the right
d.polygon([(760, 60), (980, 60), (980, 330), (800, 330)], fill=(255, 244, 205), outline=INK, width=6)
d.line([872, 60, 884, 330], fill=INK, width=5)
d.line([768, 196, 980, 196], fill=INK, width=5)
ellipse([884, 92, 950, 158], (250, 204, 92), width=4)
# rug
ellipse([70, 800, 954, 1010], RUG, width=7)
ellipse([130, 830, 894, 985], RUG_EDGE, outline=None, width=1)
ellipse([190, 852, 834, 962], RUG, outline=None, width=1)

# ---- sofa -------------------------------------------------------------
# backrest
rrect([92, 330, 932, 640], 70, SOFA, width=8)
for x in (92, 372, 652):
    rrect([x + 18, 352, x + 262, 612], 48, CUSHION, width=5)
# buttons on the intact back cushions
for cx in (232, 792):
    for cy in (430, 520):
        ellipse([cx - 11, cy - 11, cx + 11, cy + 11], SOFA_DARK, width=3)
# arms
rrect([52, 478, 196, 800], 62, SOFA_DARK, width=8)
rrect([828, 478, 972, 800], 62, SOFA_DARK, width=8)
ellipse([66, 470, 190, 548], SOFA_LIGHT, width=6)
ellipse([834, 470, 958, 548], SOFA_LIGHT, width=6)
# seat base and the two surviving seat cushions
rrect([150, 690, 874, 812], 36, SOFA_DARK, width=8)
rrect([168, 612, 392, 716], 34, CUSHION, width=6)
rrect([632, 612, 856, 716], 34, CUSHION, width=6)
# the exploded middle cushion: dark torn crater with jagged fabric lips
crater = [(392, 700), (404, 640), (448, 668), (478, 622), (516, 656),
          (552, 620), (586, 660), (622, 636), (632, 700), (600, 722),
          (430, 722)]
d.polygon(crater, fill=HOLE, outline=INK, width=7)
# torn fabric flaps peeling outward
for flap in ([(404, 648), (356, 610), (392, 700)],
             [(622, 644), (676, 606), (632, 700)],
             [(478, 628), (452, 574), (516, 646)],
             [(556, 626), (592, 572), (596, 652)]):
    d.polygon(flap, fill=SOFA_LIGHT, outline=INK, width=5)
# sofa legs
for x in (150, 828):
    d.polygon([(x, 806), (x + 44, 806), (x + 36, 858), (x + 8, 858)],
              fill=(110, 70, 40), outline=INK, width=5)

# fluff bursting from the crater, behind the dog
cloud(372, 596, 1.15)
cloud(656, 592, 1.15)
cloud(430, 520, 0.9)
cloud(606, 512, 0.9)
cloud(512, 470, 0.75)

# ---- the dog, planted in the crater -----------------------------------
# tail thumping innocently on the right cushion
d.polygon([(618, 676), (726, 640), (748, 676), (640, 716)],
          fill=GOLD_DARK, outline=INK, width=6)
ellipse([700, 632, 762, 684], GOLD_LIGHT, width=5)
# haunches and body
ellipse([356, 596, 512, 742], GOLD, width=7)
ellipse([512, 596, 668, 742], GOLD, width=7)
ellipse([396, 452, 628, 726], GOLD, width=8)
# cream chest bib
ellipse([448, 520, 576, 706], CREAM, outline=None, width=1)
for i in range(4):
    y = 556 + i * 38
    d.arc([472, y, 552, y + 44], 20, 160, fill=(226, 200, 158), width=4)
# front legs straight down, paws together, very proper
rrect([446, 622, 500, 742], 24, GOLD, width=6)
rrect([524, 622, 578, 742], 24, GOLD, width=6)
ellipse([434, 716, 508, 758], CREAM, width=6)
ellipse([516, 716, 590, 758], CREAM, width=6)
for x in (462, 484, 544, 566):
    d.line([x, 728, x, 748], fill=INK, width=4)
# side paws on the crater rim
ellipse([356, 700, 446, 748], CREAM, width=6)
ellipse([578, 700, 668, 748], CREAM, width=6)

# ears first, then head
ellipse([368, 268, 466, 486], GOLD_DARK, width=7)
ellipse([558, 268, 656, 486], GOLD_DARK, width=7)
ellipse([392, 306, 446, 448], (222, 156, 84), outline=None, width=1)
ellipse([578, 306, 632, 448], (222, 156, 84), outline=None, width=1)
ellipse([398, 216, 626, 486], GOLD, width=8)
ellipse([430, 216, 594, 320], GOLD_LIGHT, outline=None, width=1)
# cream muzzle
ellipse([442, 356, 582, 482], CREAM, width=6)
# nose, big and glossy
ellipse([476, 368, 548, 424], (40, 30, 30), width=5)
ellipse([490, 378, 518, 396], (255, 255, 255), outline=None, width=1)
# mouth: one flat, unbothered line, tongue tip peeking at the corner
d.arc([472, 402, 552, 470], 25, 155, fill=INK, width=6)
d.line([512, 420, 512, 444], fill=INK, width=5)
d.polygon([(540, 446), (574, 452), (566, 492), (538, 478)],
          fill=PINK, outline=INK, width=4)
# eyes: half-lidded side-eye, pupils slid hard to his left
for cx in (462, 562):
    ellipse([cx - 30, 306, cx + 30, 354], (255, 255, 255), width=5)
    ellipse([cx - 26, 314, cx - 2, 348], (40, 30, 30), outline=None, width=1)
    ellipse([cx - 22, 318, cx - 12, 330], (255, 255, 255), outline=None, width=1)
    # heavy innocent eyelid
    d.pieslice([cx - 32, 300, cx + 32, 358], 180, 360, fill=GOLD, outline=INK, width=4)
    d.line([cx - 30, 326, cx + 30, 322], fill=INK, width=5)
# raised, blameless eyebrows
d.arc([424, 262, 500, 306], 200, 330, fill=INK, width=7)
d.arc([524, 262, 600, 306], 210, 340, fill=INK, width=7)
# cheek blush of pure innocence
ellipse([414, 384, 462, 414], (244, 170, 140, 160), outline=None, width=1)
ellipse([562, 384, 610, 414], (244, 170, 140, 160), outline=None, width=1)

# torn crater rim in front of the dog so the burst cushion stays visible:
# dark jagged hole wedges and peeled fabric flaps on both sides of him
for wedge in ([(330, 742), (344, 660), (392, 700), (420, 648), (448, 742)],
              [(694, 742), (680, 660), (632, 700), (604, 648), (576, 742)]):
    d.polygon(wedge, fill=HOLE, outline=INK, width=6)
for flap in ([(344, 668), (288, 618), (330, 742)],
             [(680, 668), (736, 618), (694, 742)],
             [(420, 656), (398, 600), (452, 700)],
             [(604, 656), (626, 600), (572, 700)]):
    d.polygon(flap, fill=SOFA_LIGHT, outline=INK, width=5)
# loose threads dangling from the burst seam
for x, y in [(368, 700), (404, 724), (620, 724), (656, 700)]:
    d.line([x, y, x - 8, y + 30, x + 6, y + 52], fill=CREAM, width=4)

# ---- fluff everywhere --------------------------------------------------
# halo of stuffing hovering over his head: one tight tilted ring of puffs
for i in range(14):
    a = i / 14 * 2 * math.pi
    hx = 512 + math.cos(a) * 104
    hy = 176 + math.sin(a) * 26 - math.cos(a) * 14
    r = 27 - abs(math.sin(a)) * 5
    d.ellipse([hx - r, hy - r * 0.78, hx + r, hy + r * 0.78],
              fill=FLUFF, outline=(196, 186, 168), width=3)
# one incriminating puff stuck on top of his head, one on his nose
cloud(452, 224, 0.42)
cloud(548, 366, 0.30)
cloud(636, 330, 0.36)
# drifts burying the sofa arms and seat
cloud(150, 486, 0.95)
cloud(874, 486, 0.95)
cloud(268, 632, 0.85)
cloud(758, 632, 0.85)
cloud(352, 716, 0.8)
cloud(676, 716, 0.8)
# snowdrifts of stuffing on the rug and floor
cloud(196, 884, 1.25)
cloud(828, 884, 1.25)
cloud(512, 926, 1.35)
cloud(330, 952, 1.0)
cloud(700, 952, 1.0)
cloud(96, 952, 0.85)
cloud(930, 952, 0.85)
# stuffing still falling through the air
for cx, cy, s in [(250, 330, 0.55), (790, 330, 0.55), (176, 430, 0.45),
                  (856, 424, 0.45), (330, 176, 0.5), (700, 150, 0.5),
                  (512, 84, 0.55), (120, 620, 0.5), (908, 620, 0.5)]:
    cloud(cx, cy, s)
for _ in range(26):
    feather(random.randint(60, 964), random.randint(70, 940),
            random.uniform(0, math.pi), random.randint(34, 58))
# a few feathers resting on the dog himself
feather(470, 560, 0.6, 44)
feather(580, 600, 2.4, 40)
feather(512, 262, 1.2, 38)

out_dir = "/output" if os.path.isdir("/output") else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.png")
img.save(path, optimize=True)
print(path, img.size, os.path.getsize(path))
