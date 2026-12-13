#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

A bold, flat illustration drawn entirely in code with PIL.
A huge, serene cat sits primly with a little halo, one front paw
raised as if swearing an oath. That raised paw is coated white
with flour, and a trail of big white pawprints leads across the
dark floor from a toppled flour sack straight to the cat.

The gag is one clue read three ways -- sack, pawprints, flour paw --
so it survives at thumbnail size with no caption.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# Palette: warm wall, pale arch behind the cat, dark floor so the
# white flour trail pops, saturated orange cat as the single hero.
WALL = (255, 241, 214)
ARCH = (174, 221, 214)
FLOOR = (38, 70, 83)
FLOOR_LINE = (28, 52, 63)
INK = (34, 51, 59)
CAT = (244, 132, 43)
CAT_DARK = (180, 74, 18)
CREAM = (255, 232, 194)
PINK = (244, 154, 193)
NOSE = (226, 92, 120)
FLOUR = (255, 255, 255)
SACK = (200, 155, 106)
SACK_DARK = (158, 116, 74)
HALO = (233, 180, 76)
CHEEK = (250, 183, 154)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def thick_line(draw, points, fill, width, outline=INK, outline_extra=22):
    """A bold line with a dark outline, drawn as two passes."""
    draw.line(points, fill=outline, width=width + outline_extra, joint="curve")
    draw.line(points, fill=fill, width=width, joint="curve")
    for x, y in (points[0], points[-1]):
        r = (width + outline_extra) / 2
        draw.ellipse([x - r, y - r, x + r, y + r], fill=outline)
        r = width / 2
        draw.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def pawprint(base, cx, cy, size, angle):
    """One white flour pawprint: a main pad plus four toe beans.

    Drawn on its own layer so it can be rotated along the trail.
    """
    layer = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = size
    # Ink underlay first, expanded a few pixels: the same cartoon
    # outline everything else in the picture has. It keeps each
    # print readable where it crosses the white spill or the cat,
    # instead of dissolving white-on-white.
    shapes = [
        # Main pad, its top tucked up behind the toe beans.
        (c - size * 0.42, c - size * 0.20, c + size * 0.42, c + size * 0.52),
    ]
    # Four big toe beans fanned over the pad, like the raised paw.
    for dx, dy in (
        (-0.48, -0.30),
        (-0.17, -0.46),
        (0.17, -0.46),
        (0.48, -0.30),
    ):
        rx, ry = 0.145 * size, 0.20 * size
        shapes.append(
            (c + dx * size - rx, c + dy * size - ry, c + dx * size + rx, c + dy * size + ry)
        )
    # Each shape gets its ink outline then its white fill in turn,
    # so overlapping beans keep dark separation lines between them
    # and the whole print reads as one paw at thumbnail size.
    grow = max(4, size * 0.055)
    for x0, y0, x1, y1 in shapes:
        d.ellipse([x0 - grow, y0 - grow, x1 + grow, y1 + grow], fill=INK + (255,))
        d.ellipse([x0, y0, x1, y1], fill=FLOUR + (255,))
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=False)
    base.alpha_composite(layer, (int(cx - size), int(cy - size)))


def draw_background(draw):
    draw.rectangle([0, 0, W, H], fill=WALL)
    # Pale arch framing the cat, reaching well left so the raised
    # flour paw and its dust sit inside the frame, not in empty wall.
    draw.ellipse([140, 42, 1016, 822], fill=ARCH)
    # Dark floor across the bottom third.
    draw.rectangle([0, 720, W, H], fill=FLOOR)
    draw.rectangle([0, 720, W, 738], fill=FLOOR_LINE)
    # A few quiet floor boards, kept subtle so the trail owns the floor.
    for y in (812, 904):
        draw.line([(0, y), (W, y)], fill=FLOOR_LINE, width=6)


def draw_sack(draw):
    """Toppled flour sack, a third of the frame wide, mouth to the cat.

    Big enough that the crime reads at thumbnail size without having
    to read the label: brown sack, white mouth, white spill running
    right until it disappears under the cat.
    """
    # Flour spill first, so the sack sits in it: a wide white pool
    # reaching from the sack mouth to underneath the cat's haunch
    # (the cat is drawn over its right end).
    # The pool's bottom edge stays above y=925 so the white pawprint
    # trail in the foreground sits on dark floor, never white-on-white.
    draw.ellipse([300, 810, 660, 925], fill=FLOUR)
    draw.ellipse([370, 780, 590, 895], fill=FLOUR)
    draw.ellipse([280, 860, 540, 928], fill=FLOUR)
    # Sack body lying on its side: about 355px, a third of the frame.
    draw.rounded_rectangle(
        [12, 696, 368, 932], radius=66, fill=SACK, outline=INK, width=14
    )
    # Folded, stitched end on the left.
    draw.line([(78, 714), (78, 914)], fill=SACK_DARK, width=12)
    for y in range(748, 900, 40):
        draw.line([(60, y), (96, y + 17)], fill=SACK_DARK, width=9)
    # Open mouth at the right end, full of flour.
    draw.ellipse([298, 712, 428, 928], fill=FLOUR, outline=INK, width=14)
    draw.ellipse([332, 756, 404, 884], fill=(238, 238, 238))
    # Label, large enough to read at thumbnail size.
    draw.rounded_rectangle(
        [104, 772, 296, 862], radius=16, fill=CREAM, outline=INK, width=8
    )
    label = "FLOUR"
    f = font(46)
    box = draw.textbbox((0, 0), label, font=f)
    draw.text(
        (200 - (box[2] - box[0]) / 2, 817 - (box[3] - box[1]) / 2 - box[1]),
        label,
        font=f,
        fill=INK,
    )
    # A last mound of flour heaped at the mouth, over the pool.
    draw.ellipse([348, 812, 520, 925], fill=FLOUR)
    draw.ellipse([396, 788, 512, 888], fill=FLOUR)


def draw_cat(draw):
    # Tail curling around the right side, tip resting in front.
    thick_line(
        draw,
        [(826, 700), (918, 792), (920, 884), (820, 934), (726, 930)],
        CAT,
        64,
    )
    for x, y in ((902, 826), (884, 892), (812, 926)):
        draw.line([(x - 8, y - 30), (x + 10, y + 28)], fill=CAT_DARK, width=16)

    # Sitting body: one big prim pear shape.
    draw.ellipse([428, 428, 856, 916], fill=CAT, outline=INK, width=12)
    # Haunches.
    draw.ellipse([408, 690, 590, 918], fill=CAT, outline=INK, width=12)
    draw.ellipse([700, 690, 882, 918], fill=CAT, outline=INK, width=12)
    # Cream belly.
    draw.ellipse([540, 560, 756, 892], fill=CREAM)
    # Body stripes on the haunches.
    for x, y in ((470, 780), (486, 836), (806, 780), (792, 836)):
        draw.arc([x - 42, y - 26, x + 42, y + 40], 20, 160, fill=CAT_DARK, width=15)

    # Raised arm (viewer left), going up beside the face in an oath.
    # Drawn after the body so the whole arm reads, before the head
    # so the shoulder tucks behind the cheek. An unoutlined orange
    # shoulder blob melts the arm's base into the orange body.
    thick_line(draw, [(512, 624), (458, 486), (432, 408)], CAT, 84)
    draw.ellipse([438, 540, 588, 700], fill=CAT)
    # Restore the belly where the shoulder blob overlapped it.
    draw.ellipse([540, 560, 756, 892], fill=CREAM)

    # Clean front leg planted straight down beside the belly,
    # paw flat on the floor. Side outlines only; the top melts
    # into the orange chest with no cap line across it.
    draw.rectangle([692, 636, 768, 884], fill=CAT)
    draw.ellipse([684, 606, 778, 694], fill=CAT)
    draw.line([(692, 668), (692, 884)], fill=INK, width=12)
    draw.line([(768, 668), (768, 884)], fill=INK, width=12)
    draw.ellipse([656, 848, 796, 930], fill=CAT, outline=INK, width=12)
    for x in (696, 728, 760):
        draw.line([(x, 886), (x, 918)], fill=CAT_DARK, width=9)

    # Ears.
    draw.polygon([(478, 286), (452, 108), (612, 196)], fill=CAT, outline=INK, width=12)
    draw.polygon([(792, 286), (822, 108), (664, 196)], fill=CAT, outline=INK, width=12)
    draw.polygon([(492, 252), (478, 152), (566, 206)], fill=PINK)
    draw.polygon([(780, 252), (798, 152), (712, 206)], fill=PINK)

    # Head: big and round, the first thing read at any size.
    draw.ellipse([446, 168, 830, 552], fill=CAT, outline=INK, width=12)
    # Forehead stripes.
    for x in (576, 638, 700):
        draw.line([(x, 190), (x, 252)], fill=CAT_DARK, width=18)
    # Cream muzzle.
    draw.ellipse([548, 396, 730, 534], fill=CREAM)
    # Cheeks.
    draw.ellipse([486, 398, 566, 458], fill=CHEEK)
    draw.ellipse([712, 398, 792, 458], fill=CHEEK)

    # Serene closed eyes: calm arcs, brows lifted in innocence.
    draw.arc([508, 306, 606, 386], 195, 345, fill=INK, width=17)
    draw.arc([672, 306, 770, 386], 195, 345, fill=INK, width=17)
    draw.arc([520, 262, 594, 316], 205, 335, fill=CAT_DARK, width=11)
    draw.arc([684, 262, 758, 316], 205, 335, fill=CAT_DARK, width=11)

    # Tiny nose and a small, smug, blameless mouth.
    draw.polygon([(612, 428), (666, 428), (639, 462)], fill=NOSE, outline=INK, width=7)
    draw.arc([592, 448, 640, 500], 15, 150, fill=INK, width=11)
    draw.arc([638, 448, 686, 500], 30, 165, fill=INK, width=11)

    # Whiskers on the right; the raised flour paw covers the left set.
    for y0, y1 in ((430, 414), (458, 458), (486, 502)):
        draw.line([(730, y0), (850, y1)], fill=INK, width=8)

    # Halo, tilted just slightly, floating above the ears' line.
    draw.ellipse([534, 84, 748, 150], outline=HALO, width=24)
    draw.ellipse([534, 84, 748, 150], outline=INK, width=4)


def draw_flour_paw(draw):
    """The raised paw, coated in flour: the giveaway at the end of the arm.

    Shaped like the pawprints on the floor -- four toe beans over a
    main pad -- so the eye links paw to trail instantly. But it must
    read as DUSTY, not as a naturally white paw: the pad edge is an
    uneven scalloped blob, the beans are all different sizes, orange
    fur shows through in specks, and flour dust falls off it onto
    the orange arm and cheek below.
    """
    # Dust puffs drifting off it, bigger to the left to fill the frame.
    for x, y, r in (
        (292, 336, 30),
        (316, 258, 20),
        (266, 420, 18),
        (518, 292, 15),
        (352, 492, 14),
        (398, 530, 10),
    ):
        draw.ellipse([x - r, y - r, x + r, y + r], fill=FLOUR)
    # Toe beans along the top: deliberately uneven sizes and heights.
    for cx, cy, rx, ry in (
        (356, 304, 37, 50),
        (406, 270, 42, 55),
        (458, 274, 34, 46),
        (502, 308, 39, 44),
    ):
        draw.ellipse(
            [cx - rx, cy - ry, cx + rx, cy + ry],
            fill=FLOUR,
            outline=INK,
            width=11,
        )
    # Main pad: an irregular scalloped blob, not a clean ellipse.
    cx, cy, rx, ry = 428, 394, 94, 80
    points = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        wobble = 1 + 0.075 * math.sin(3 * a + 1.2) + 0.05 * math.sin(7 * a + 0.4)
        points.append((cx + rx * wobble * math.cos(a), cy + ry * wobble * math.sin(a)))
    draw.polygon(points, fill=FLOUR)
    draw.line(points + [points[0]], fill=INK, width=12, joint="curve")
    # Grey-white shading lump low on the pad, so it is not flat white.
    draw.ellipse([392, 408, 492, 462], fill=(238, 238, 238))
    # Orange fur showing through the flour: small specks near the
    # pad's edge only, never centred dots that read as polka dots.
    for x, y, r in (
        (360, 388, 5),
        (376, 402, 4),
        (492, 402, 5),
        (478, 420, 4),
        (438, 332, 4),
        (398, 452, 4),
    ):
        draw.ellipse([x - r, y - r, x + r, y + r], fill=CAT)
    # Broken flour dabs down the orange arm (separate blobs with fur
    # gaps between them, not one clean band), then dust specks
    # falling off the paw onto arm and cheek.
    for x, y, rx, ry in (
        (452, 478, 17, 24),
        (436, 516, 13, 20),
        (464, 548, 15, 19),
        (446, 584, 10, 14),
    ):
        draw.ellipse([x - rx, y - ry, x + rx, y + ry], fill=FLOUR)
    for x, y, r in (
        (488, 486, 11),
        (512, 520, 8),
        (478, 552, 7),
        (532, 428, 10),
        (556, 450, 7),
        (520, 462, 6),
        (548, 402, 6),
        (386, 500, 9),
        (424, 580, 6),
    ):
        draw.ellipse([x - r, y - r, x + r, y + r], fill=FLOUR)


def main():
    img = Image.new("RGBA", (W, H), WALL + (255,))
    draw = ImageDraw.Draw(img)

    draw_background(draw)
    draw_sack(draw)
    draw_cat(draw)
    draw_flour_paw(draw)

    # The trail, drawn last so no print hides behind the cat: three
    # LARGE white pawprints (each about 110px wide) crossing the dark
    # foreground floor from the sack's spill to the cat's planted
    # clean paw. Toes point up toward the cat with only a slight
    # walking tilt, so every print is unmistakably paw-shaped --
    # main pad plus four toe beans -- even at thumbnail size.
    trail = [
        (454, 940, 88, -16),
        (578, 952, 90, 13),
        (696, 938, 92, -11),
    ]
    for cx, cy, size, angle in trail:
        pawprint(img, cx, cy, size, angle)
    out = img.convert("RGB")
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", "PNG", optimize=True)
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out.save(local, "PNG", optimize=True)
    print(f"wrote /output/entry.png and {local}: {out.size[0]}x{out.size[1]}")


if __name__ == "__main__":
    main()
