# news-image-20261127 — "THE WORLD IN ONE DAY — FRIDAY 27 NOVEMBER 2026".
# Adapted from the V7 design (news-image-20261119, rank 196/18,695):
# same premium newspaper front page + data journalism + cinematic
# editorial illustration, navy/ivory/gold/red. All 28 stories are real
# events that happened, or were first reported, on 27 November 2026,
# verified against Reuters, AP, AFP, BBC, Al Jazeera, Bloomberg.
# Layout, illustration and typography are redrawn for this day's news.
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

# ---------- palette: warm ivory paper, deep ink navy, crimson, gold ----------
PAPER   = (250, 244, 230)
PANEL   = (252, 249, 241)
NAVY    = (16, 32, 64)
NAVY2   = (26, 48, 92)
NAVY_D  = (10, 20, 42)
INK     = (24, 24, 26)
CRIMSON = (178, 34, 52)
GOLD    = (196, 148, 44)
GOLD_L  = (222, 182, 90)
TEAL    = (0, 110, 96)
GREY    = (88, 86, 80)
LGREY   = (140, 136, 126)
WHITE   = (255, 255, 255)
SKY_TOP = (243, 205, 128)   # hero dusk sky (kept for the storm panel sun)
SKY_MID = (228, 164, 102)
SKY_BOT = (168, 104, 88)
WOOD    = (104, 62, 38)
WOOD_D  = (78, 45, 27)

F_DISP_BLK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
F_DISP_B   = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
F_SERIF_B  = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SERIF_I  = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
F_SANS     = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B   = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS_BLK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
F_SANS_XB  = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"
F_SANS_MED = "/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)

def para(d, x, y, lines, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=fnt, fill=fill, anchor="la")
    return y + len(lines) * lh

def lerp(c1, c2, t):
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))

def vgrad(d, x, y, w, h, c_top, c_bot):
    if h <= 1:
        d.rectangle([x, y, x + w, y + h], fill=c_top)
        return
    for i in range(h):
        d.line([(x, y + i), (x + w, y + i)], fill=lerp(c_top, c_bot, i / (h - 1)))

def hgrad(d, x, y, w, h, c_left, c_right):
    if w <= 1:
        d.rectangle([x, y, x + w, y + h], fill=c_left)
        return
    for i in range(w):
        d.line([(x + i, y), (x + i, y + h)], fill=lerp(c_left, c_right, i / (w - 1)))

def rrect(d, box, fill=None, outline=None, width=1, radius=4):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def flag_nl(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h / 3], fill=(174, 28, 40))
    d.rectangle([x, y + h / 3, x + w, y + 2 * h / 3], fill=WHITE)
    d.rectangle([x, y + 2 * h / 3, x + w, y + h], fill=(0, 50, 140))

def flag_kw(d, x, y, w, h):
    """Kuwait: green, white, red horizontal bands + black trapezoid at hoist."""
    d.rectangle([x, y, x + w, y + h / 3], fill=(0, 122, 61))
    d.rectangle([x, y + h / 3, x + w, y + 2 * h / 3], fill=WHITE)
    d.rectangle([x, y + 2 * h / 3, x + w, y + h], fill=(206, 17, 38))
    d.polygon([(x, y), (x + w * 0.32, y + h * 0.18), (x + w * 0.32, y + h * 0.82),
               (x, y + h)], fill=(0, 0, 0))

def pole_flag(d, cx, top, h, draw_flag, fw=64, fh=42):
    d.line([(cx, top), (cx, top + h)], fill=(60, 50, 40), width=3)
    d.ellipse([cx - 3, top - 4, cx + 3, top + 2], fill=GOLD)
    draw_flag(d, cx + 2, top + 2, fw, fh)

def skyline(d, x0, y_base, x1, h_max, col, seed):
    """Deterministic building silhouettes with lit windows."""
    import random
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        bw = rnd.randint(22, 46)
        bh = rnd.randint(int(h_max * 0.35), h_max)
        d.rectangle([x, y_base - bh, x + bw, y_base], fill=col)
        if rnd.random() < 0.4:  # antenna
            d.line([(x + bw // 2, y_base - bh), (x + bw // 2, y_base - bh - 10)],
                   fill=col, width=2)
        for wy in range(y_base - bh + 6, y_base - 6, 12):
            for wx in range(x + 5, x + bw - 4, 10):
                if rnd.random() < 0.35:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 120))
        x += bw + rnd.randint(2, 8)

def starburst(d, cx, cy, r, fill, fill2=None):
    """Explosion flash: 12-point star."""
    pts = []
    import math
    for i in range(24):
        ang = i * math.pi / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)
    d.ellipse([cx - r * 0.25, cy - r * 0.25, cx + r * 0.25, cy + r * 0.25],
              fill=fill2 or (255, 240, 180))

# ---------- the day's news (verified, 27 November 2026) ----------
MASTHEAD = "THE WORLD IN ONE DAY"
STORY_COUNT = "28 STORIES"
DATE_STR = "FRIDAY 27 NOVEMBER 2026"

HERO = ("Drones kill two Italians at Kuwait air base",
        "Italy and Kuwait blame Iran for the strike on an air-defence site; "
        "Tehran denies it.",
        "Reuters \u00b7 AP")

PANEL_STORM = ("Storm leaves 900,000 without power",
               "Floods hit the East Coast; Macy's 100th parade postponed "
               "for the first time.",
               "AP \u00b7 BBC")

PANEL_MARKETS = ("AI stocks rebound as Nasdaq jumps",
                 "Futures up 2%; November still worst since 2008.",
                 "Reuters \u00b7 Bloomberg")

FEAT_R1 = [
    ("KYIV \u00b7 POLITICS", "Zelensky: Putin 'can't be a friend'",
     "BBC interview; Trump says he wants a deal.", "BBC"),
    ("BRUSSELS \u00b7 EUROPE", "EU summit ends with no budget deal",
     "\u20ac45bn Ukraine loan backed by 24 states, stalled to December.",
     "Reuters"),
]
FEAT_R2 = [
    ("NAYPYIDAW \u00b7 JUSTICE", "Myanmar refuses to carry out ICJ orders",
     "Junta defies genocide ruling on Rohingya.", "AP"),
    ("KYIV \u00b7 WAR", "Ukraine downs Russian drone with laser",
     "First laser kill of a jet-powered drone.", "AP"),
    ("KYIV \u00b7 WAR", "Russian drones cut power in six regions",
     "155 drones overnight; Kyiv warns of mass strike.", "Reuters"),
]
FEAT_R3 = [
    ("OTTAWA \u00b7 LAW", "Canada upholds symbols ban",
     "Quebec's Bill 21 largely stands.", "BBC"),
    ("WELLINGTON \u00b7 POLITICS", "NZ coalition one seat short",
     "Luxon seeks deal to stay in power.", "BBC"),
    ("KINSHASA \u00b7 HEALTH", "Ebola cases pass 12,000",
     "Violence forces responders out.", "AP"),
    ("GAZA \u00b7 WAR", "Israeli strikes kill 8 in Gaza",
     "Three strikes hit Gaza City.", "AP"),
    ("BANGKOK \u00b7 BLAST", "Blast injures 7 at oil plant",
     "Fire forces evacuations.", "AP"),
]

DIGEST = [
    ("TOKYO", "Tokyo inflation hits 2.9%, a 16-month high."),
    ("BEIJING", "China stocks surge; chip index up 17.6%."),
    ("WASHINGTON", "Trade deficit hits $149.5bn."),
    ("WASHINGTON", "Trump calls GDP figures fake."),
    ("FRANKFURT", "Hernandez de Cos to lead ECB."),
    ("PYONGYANG", "Kim tours nuclear plants."),
    ("MADRID", "Spain's leaders in final TV debate."),
    ("TAIPEI", "Taiwan votes Saturday as 30 jets circle."),
    ("MOMBASA", "Cult leader guilty over 123 deaths."),
    ("MEXICO CITY", "Mexico protests DEA tip line."),
    ("OSLO", "Norse Atlantic halts flights."),
    ("BERLIN", "SAP confirms cyber incident."),
    ("PENTAGON", "Air Force cloud breached by hackers."),
    ("ANTARCTICA", "Sea ice hits record daily lows."),
    ("CARACAS", "US urges Venezuela to quit OPEC."),
]

# 8 biggest stories, placed on a stylised flat world map.
MAP_MARKERS = [
    ("Ottawa \u00b7 court", (62, 22), NAVY2, (-58, -18)),
    ("East Coast \u00b7 storm", (70, 30), TEAL, (-66, 16)),
    ("Brussels \u00b7 budget", (198, 14), NAVY2, (-78, 6)),
    ("Kyiv \u00b7 war", (222, 14), CRIMSON, (6, -14)),
    ("Naypyidaw \u00b7 ICJ", (312, 32), GOLD, (-38, -14)),
    ("Gaza \u00b7 war", (232, 34), CRIMSON, (-62, 14)),
    ("Kuwait \u00b7 attack", (255, 36), CRIMSON, (-5, 18)),
    ("Kinshasa \u00b7 Ebola", (208, 50), CRIMSON, (-105, 20)),
]
REGION_COUNTS = ("Asia 6 \u00b7 Europe 8 \u00b7 Middle East 2 \u00b7 Americas 8 \u00b7 "
                 "Oceania 1 \u00b7 Africa 2 \u00b7 Global 1")

FOOTER_SRC = ("Sources: Reuters, AP, AFP, BBC, Al Jazeera, Bloomberg, NPR, "
              "The Straits Times, ABC News")
FOOTER_DATE = ("DATE CHECK \u2014 left out because they were other days' news: "
               "26 NOV: Trump\u2013Rutte NATO statement \u00b7 "
               "28 NOV: Taiwan local elections \u00b7 Victoria state election "
               "\u00b7 Macy's parade do-over.")
FOOTER_NOTE = ("Every story here happened, or was first reported, on Friday "
               "27 November 2026. Disputed claims are attributed, not stated "
               "as fact.")

# ---------- illustrations ----------
def hero_kuwait(d, x, y, w, h):
    """Night over Kuwait City: Kuwait Towers, an air-defence launcher,
    drones in the sky and an explosion flash where one was hit."""
    import random
    vgrad(d, x, y, w, h, NAVY_D, (30, 54, 96))
    rnd = random.Random(27)
    for _ in range(70):  # stars
        sx = x + rnd.randint(4, w - 4)
        sy = y + rnd.randint(4, int(h * 0.55))
        r = rnd.choice([1, 1, 2])
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(220, 225, 240))
    # moon
    d.ellipse([x + w - 130, y + 22, x + w - 82, y + 70], fill=(238, 232, 208))
    d.ellipse([x + w - 118, y + 30, x + w - 104, y + 44], fill=(214, 206, 178))
    d.ellipse([x + w - 104, y + 46, x + w - 94, y + 56], fill=(214, 206, 178))
    # Kuwait Towers (silhouette)
    tow, tow_l = (52, 72, 110), (84, 106, 150)
    tx1 = x + 190
    d.rectangle([tx1 - 3, y + 26, tx1 + 3, y + h - 64], fill=tow)
    d.ellipse([tx1 - 24, y + 52, tx1 + 24, y + 100], fill=tow_l)
    d.ellipse([tx1 - 24, y + 52, tx1 + 24, y + 76], fill=(110, 132, 175))
    d.ellipse([tx1 - 13, y + 108, tx1 + 13, y + 134], fill=tow)
    tx2 = x + 262
    d.rectangle([tx2 - 3, y + 52, tx2 + 3, y + h - 64], fill=tow)
    d.ellipse([tx2 - 17, y + 78, tx2 + 17, y + 112], fill=tow_l)
    d.ellipse([tx2 - 11, y + 120, tx2 + 11, y + 142], fill=tow)
    # ground
    gy = y + h - 64
    d.rectangle([x, gy, x + w, y + h], fill=(13, 22, 40))
    d.line([(x, gy), (x + w, gy)], fill=(70, 90, 130), width=2)
    # air-defence launcher (centre-right)
    lx, ly = x + 560, gy
    d.rectangle([lx - 70, ly - 34, lx + 70, ly], fill=(36, 48, 70))
    d.rectangle([lx + 46, ly - 52, lx + 70, ly - 34], fill=(48, 62, 88))
    d.ellipse([lx - 52, ly - 8, lx - 34, ly + 10], fill=(10, 12, 18))
    d.ellipse([lx + 18, ly - 8, lx + 36, ly + 10], fill=(10, 12, 18))
    d.polygon([(lx - 60, ly - 34), (lx + 60, ly - 34), (lx + 96, ly - 118),
               (lx + 74, ly - 124)], fill=(48, 62, 90))
    for i in range(4):  # missile tubes
        mx = lx - 40 + i * 30
        d.line([(mx, ly - 40), (mx + 34, ly - 116)], fill=(200, 210, 225), width=6)
    d.arc([lx - 108, ly - 78, lx - 68, ly - 38], 180, 360, fill=(150, 165, 195), width=3)
    d.line([(lx - 88, ly - 38), (lx - 88, ly - 58)], fill=(150, 165, 195), width=3)
    # drones
    def drone(cx, cy, s=1.0):
        d.ellipse([cx - 8 * s, cy - 4 * s, cx + 8 * s, cy + 4 * s], fill=(12, 14, 20))
        d.line([(cx - 16 * s, cy - 8 * s), (cx + 16 * s, cy - 8 * s)],
               fill=(90, 100, 120), width=2)
        d.ellipse([cx - 20 * s, cy - 11 * s, cx - 12 * s, cy - 5 * s],
                  fill=(120, 130, 150))
        d.ellipse([cx + 12 * s, cy - 11 * s, cx + 20 * s, cy - 5 * s],
                  fill=(120, 130, 150))
        d.ellipse([cx - 3, cy + 3, cx + 3, cy + 9], fill=(255, 60, 60))
    drone(x + 700, y + 62)
    drone(x + 830, y + 96, 0.8)
    # explosion where a drone was hit
    starburst(d, x + 770, y + 150, 30, (255, 150, 40), (255, 220, 120))
    d.ellipse([x + 745, y + 120, x + 800, y + 150], fill=(120, 120, 125))
    d.ellipse([x + 760, y + 105, x + 805, y + 130], fill=(150, 150, 155))
    # Kuwait flag on a pole at far left
    pole_flag(d, x + 56, y + 84, 96, flag_kw, 56, 36)

def ill_storm(d, x, y, w, h):
    """Thanksgiving storm (92px band): dark clouds, lightning, rain, a
    grounded parade balloon and a flooded street."""
    import random
    vgrad(d, x, y, w, h, (64, 72, 88), (150, 158, 170))
    rnd = random.Random(11)
    for cx in range(x - 20, x + w, 70):
        cy = y + rnd.randint(0, 10)
        d.ellipse([cx, cy, cx + 120, cy + 26], fill=(48, 55, 68))
        d.ellipse([cx + 24, cy - 6, cx + 130, cy + 18], fill=(58, 66, 80))
    # lightning (right of centre)
    d.polygon([(x + 420, y + 12), (x + 432, y + 12), (x + 422, y + 38),
               (x + 434, y + 38), (x + 414, y + 72), (x + 422, y + 44),
               (x + 412, y + 44)], fill=(255, 220, 90))
    # rain
    for _ in range(36):
        rx = x + rnd.randint(0, w)
        ry = y + rnd.randint(24, h - 12)
        d.line([(rx, ry), (rx - 5, ry + 11)], fill=(190, 200, 215), width=1)
    # flooded street
    fy = y + h - 12
    d.rectangle([x, fy, x + w, y + h], fill=(96, 118, 138))
    for i in range(7):
        wx = x + 16 + i * 80
        d.arc([wx, fy + 2, wx + 36, fy + 12], 0, 180, fill=(200, 215, 228), width=2)
    # parade balloon (grounded by the storm, left)
    bx, by = x + 110, y + 40
    d.ellipse([bx - 45, by - 26, bx + 45, by + 26], fill=(232, 110, 52))
    d.ellipse([bx - 32, by - 20, bx + 6, by + 4], fill=(245, 150, 90))
    d.line([(bx - 25, by + 24), (bx - 28, by + 42)], fill=(60, 55, 50), width=2)
    d.line([(bx + 25, by + 24), (bx + 28, by + 42)], fill=(60, 55, 50), width=2)
    d.rectangle([bx - 30, by + 42, bx + 30, by + 54], fill=(96, 62, 38))

def ill_markets(d, x, y, w, h):
    """AI rebound (92px band): dark chart panel, rising gold line, +2% badge.
    Modelled on V7's ill_nasdaq: the line is bounded to stay in the panel."""
    vgrad(d, x, y, w, h, NAVY_D, NAVY)
    for gy in range(y + 14, y + h - 10, 18):
        d.line([(x + 8, gy), (x + w - 8, gy)], fill=(40, 62, 100), width=1)
    lo, hi = y + h - 30, y + 34
    n = 9
    xs = [x + 14 + i * (w - 90) / (n - 1) for i in range(n)]
    ys = [lo - (lo - hi) * (i / (n - 1)) ** 1.15 + (4 if i % 2 else -3)
          for i in range(n)]
    pts = list(zip(xs, ys))
    for i, (px, py) in enumerate(pts[:-1]):
        d.rectangle([px, py - 4, px + 7, py + 8], fill=(70, 160, 110))
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=GOLD_L, width=3)
    for p in pts:
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=GOLD_L)
    d.polygon([(pts[-1][0], pts[-1][1] - 10), (pts[-1][0] + 12, pts[-1][1] + 2),
               (pts[-1][0], pts[-1][1] + 6)], fill=GOLD_L)
    text(d, (x + 14, y + 12), "NDX", font(F_SANS_BLK, 30), fill=WHITE, anchor="la")
    text(d, (x + 96, y + 20), "NASDAQ \u00b7 BLACK FRIDAY", font(F_SANS_B, 11),
         fill=GOLD_L, anchor="la")
    rrect(d, [x + w - 78, y + 10, x + w - 10, y + 34], fill=(34, 120, 60), radius=5)
    text(d, (x + w - 44, y + 22), "+2.0%", font(F_SANS_BLK, 13), fill=WHITE,
         anchor="mm")
    text(d, (x + 14, y + h - 26), "DOW FUTURES +683", font(F_SANS_B, 13),
         fill=WHITE, anchor="la")

def ill_icj(d, x, y, w, h):
    """Peace Palace, The Hague, with a crimson REFUSED badge."""
    vgrad(d, x, y, w, h, (236, 232, 218), (206, 200, 186))
    d.rectangle([x + 10, y + h - 46, x + w - 10, y + h - 12], fill=(244, 240, 228))
    d.polygon([(x + 10, y + h - 46), (x + w // 2, y + h - 72), (x + w - 10, y + h - 46)],
              fill=(150, 40, 44))
    d.rectangle([x + w // 2 - 12, y + h - 96, x + w // 2 + 12, y + h - 72],
                fill=(244, 240, 228))
    d.polygon([(x + w // 2 - 14, y + h - 96), (x + w // 2, y + h - 110),
               (x + w // 2 + 14, y + h - 96)], fill=(150, 40, 44))
    for cx in range(x + 22, x + w - 22, 16):
        d.rectangle([cx, y + h - 38, cx + 7, y + h - 22], fill=(90, 84, 70))
    pole_flag(d, x + w - 22, y + 8, 26, flag_nl, 22, 14)
    bx, by = x + 10, y + 6
    d.ellipse([bx, by, bx + 52, by + 52], fill=CRIMSON)
    text(d, (bx + 26, by + 21), "REFUSED", font(F_SANS_BLK, 8), fill=WHITE,
         anchor="ma")

def ill_quote(d, x, y, w, h):
    """BBC interview: big quotation mark, microphone, BBC tag."""
    vgrad(d, x, y, w, h, (206, 214, 228), (172, 186, 206))
    text(d, (x + 4, y - 6), "\u201c", font(F_DISP_BLK, 54), fill=NAVY2)
    mx, my = x + w - 34, y + 12
    d.rounded_rectangle([mx, my, mx + 16, my + 26], radius=8, fill=(40, 44, 54))
    d.line([(mx + 3, my + 8), (mx + 13, my + 8)], fill=(120, 130, 150), width=1)
    d.line([(mx + 3, my + 14), (mx + 13, my + 14)], fill=(120, 130, 150), width=1)
    d.line([(mx + 8, my + 26), (mx + 8, my + 40)], fill=(40, 44, 54), width=3)
    d.arc([mx - 2, my + 34, mx + 18, my + 46], 0, 180, fill=(40, 44, 54), width=2)
    rrect(d, [x + w - 46, y + h - 18, x + w - 6, y + h - 4], fill=(178, 34, 52),
          radius=2)
    text(d, (x + w - 26, y + h - 16), "BBC", font(F_SANS_B, 9), fill=WHITE,
         anchor="ma")

def ill_eu(d, x, y, w, h):
    """EU flag: blue field, circle of 12 gold stars, gold euro sign."""
    import math
    vgrad(d, x, y, w, h, (0, 51, 153), (0, 38, 118))
    cx, cy, r = x + w // 2, y + h // 2, 20
    for i in range(12):
        ang = -math.pi / 2 + i * 2 * math.pi / 12
        sx = cx + r * math.cos(ang)
        sy = cy + r * math.sin(ang)
        pts = []
        for j in range(10):
            a2 = ang + j * math.pi / 5 - math.pi / 2
            rr = 4 if j % 2 == 0 else 1.8
            pts.append((sx + rr * math.cos(a2), sy + rr * math.sin(a2)))
        d.polygon(pts, fill=GOLD_L)
    text(d, (cx, cy - 2), "\u20ac", font(F_SANS_BLK, 22), fill=GOLD_L, anchor="mm")

def ill_laser(d, x, y, w, h):
    """Ukraine's first laser kill: beam from a ground emitter to a drone."""
    vgrad(d, x, y, w, h, NAVY_D, (42, 62, 102))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(12, 18, 32))
    ex, ey = x + 12, y + h - 12
    d.rectangle([ex, ey - 14, ex + 18, ey], fill=(52, 66, 92))
    d.ellipse([ex + 4, ey - 20, ex + 14, ey - 10], fill=(150, 165, 195))
    dx, dy = x + w - 22, y + 14
    d.ellipse([dx - 7, dy - 3, dx + 7, dy + 3], fill=(12, 14, 20))
    d.line([(dx - 13, dy - 6), (dx + 13, dy - 6)], fill=(120, 130, 150), width=2)
    d.line([(ex + 9, ey - 18), (dx, dy)], fill=(255, 90, 50), width=3)
    d.line([(ex + 9, ey - 18), (dx, dy)], fill=(255, 200, 120), width=1)
    starburst(d, dx, dy, 9, (255, 180, 60), (255, 240, 180))

def ill_kyiv(d, x, y, w, h):
    """Kyiv under drone attack: warm dusk sky, skyline, smoke, drone."""
    vgrad(d, x, y, w, h, (196, 156, 118), (148, 104, 74))
    skyline(d, x, y + h - 10, x + w, 40, (66, 54, 48), 9)
    for sx, sy, sr in [(x + 18, y + 8, 12), (x + 30, y + 2, 9), (x + 62, y + 12, 10)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 112, 100))
    dx, dy = x + w - 20, y + 12
    d.ellipse([dx - 8, dy - 3, dx + 8, dy + 3], fill=(30, 26, 24))
    d.line([(dx - 15, dy - 6), (dx + 15, dy - 6)], fill=(30, 26, 24), width=2)

def ill_court(d, x, y, w, h):
    """Courthouse with a red 21 badge (Quebec's Bill 21)."""
    vgrad(d, x, y, w, h, (222, 226, 234), (192, 198, 210))
    d.polygon([(x + 4, y + 22), (x + w // 2, y + 8), (x + w - 4, y + 22)],
              fill=(120, 40, 44))
    d.rectangle([x + 6, y + 22, x + w - 6, y + h - 10], fill=(244, 240, 228))
    for cx in [x + 10, x + w // 2 - 3, x + w - 16]:
        d.rectangle([cx, y + 24, cx + 6, y + h - 12], fill=(150, 144, 130))
    d.rectangle([x + 4, y + h - 10, x + w - 4, y + h - 6], fill=(120, 40, 44))
    d.ellipse([x + w - 20, y + 2, x + w - 2, y + 20], fill=CRIMSON)
    text(d, (x + w - 11, y + 6), "21", font(F_SANS_BLK, 9), fill=WHITE, anchor="ma")

def ill_ballot(d, x, y, w, h):
    """Ballot box with a paper half-inserted and a green tick."""
    vgrad(d, x, y, w, h, (232, 230, 222), (200, 196, 184))
    d.polygon([(x + 14, y + 6), (x + 26, y + 6), (x + 22, y + 26), (x + 10, y + 26)],
              fill=WHITE, outline=(120, 116, 108))
    d.line([(x + 13, y + 12), (x + 23, y + 12)], fill=(120, 116, 108), width=1)
    d.line([(x + 12, y + 17), (x + 22, y + 17)], fill=(120, 116, 108), width=1)
    d.rectangle([x + 6, y + 26, x + w - 6, y + h - 8], fill=NAVY2)
    d.rectangle([x + 6, y + 26, x + w - 6, y + 30], fill=(0, 51, 153))
    d.line([(x + 14, y + 28), (x + w - 14, y + 28)], fill=(10, 20, 42), width=2)
    d.ellipse([x + w - 18, y + h - 18, x + w - 4, y + h - 4], fill=TEAL)
    d.line([(x + w - 15, y + h - 11), (x + w - 11, y + h - 7),
            (x + w - 7, y + h - 14)], fill=WHITE, width=2)

def ill_health(d, x, y, w, h):
    """Ebola: red cross and virus icons."""
    import math
    vgrad(d, x, y, w, h, (238, 236, 228), (208, 204, 194))
    cx, cy = x + 16, y + 18
    d.rectangle([cx - 4, cy - 12, cx + 4, cy + 12], fill=CRIMSON)
    d.rectangle([cx - 12, cy - 4, cx + 12, cy + 4], fill=CRIMSON)
    def virus(vx, vy, r, col):
        d.ellipse([vx - r, vy - r, vx + r, vy + r], fill=col)
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            d.line([(vx + r * 0.8 * math.cos(a), vy + r * 0.8 * math.sin(a)),
                    (vx + (r + 4) * math.cos(a), vy + (r + 4) * math.sin(a))],
                   fill=col, width=2)
    virus(x + 36, y + 16, 7, (0, 110, 96))
    virus(x + 30, y + 42, 5, (0, 90, 80))

def ill_gaza(d, x, y, w, h):
    """Gaza: road, concrete barrier, smoke."""
    vgrad(d, x, y, w, h, (226, 206, 174), (186, 158, 122))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(96, 84, 70))
    d.line([(x, y + h - 16), (x + w, y + h - 16)], fill=WHITE, width=1)
    d.rectangle([x + 6, y + 14, x + 14, y + h - 16], fill=(150, 48, 52))
    d.rectangle([x + 16, y + 20, x + w - 6, y + 26], fill=(210, 200, 182))
    d.ellipse([x + w - 22, y + 6, x + w - 6, y + 20], fill=(120, 110, 96))
    d.ellipse([x + w - 16, y + 2, x + w - 4, y + 12], fill=(150, 140, 124))

def ill_blast(d, x, y, w, h):
    """Bangkok oil-plant blast: storage tanks, flash, smoke, 7 INJURED tag."""
    vgrad(d, x, y, w, h, (226, 138, 66), (150, 82, 58))
    d.rectangle([x + 6, y + 26, x + 20, y + h - 8], fill=(210, 205, 195))
    d.ellipse([x + 6, y + 20, x + 20, y + 30], fill=(235, 230, 220))
    d.rectangle([x + 26, y + 30, x + 40, y + h - 8], fill=(190, 185, 175))
    d.ellipse([x + 26, y + 24, x + 40, y + 34], fill=(215, 210, 200))
    starburst(d, x + w - 14, y + 16, 11, (255, 190, 60), (255, 240, 180))
    d.ellipse([x + w - 24, y + 2, x + w - 6, y + 16], fill=(90, 85, 80))
    d.ellipse([x + w - 18, y - 2, x + w - 2, y + 10], fill=(120, 115, 110))
    rrect(d, [x + 4, y + h - 14, x + w - 4, y + h - 2], fill=CRIMSON, radius=2)
    text(d, (x + w // 2, y + h - 12), "7 INJURED", font(F_SANS_B, 7), fill=WHITE,
         anchor="ma")

ILL = {
    "hero": hero_kuwait,
    "storm": ill_storm,
    "markets": ill_markets,
    "icj": ill_icj,
    "quote": ill_quote,
    "eu": ill_eu,
    "laser": ill_laser,
    "kyiv": ill_kyiv,
    "court": ill_court,
    "ballot": ill_ballot,
    "health": ill_health,
    "gaza": ill_gaza,
    "blast": ill_blast,
}

# ---------- world map (V7 style: dark navy panel, tan continents) ----------
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY_D)
    # simplified continents (rough shapes, drawn from scratch)
    land = (222, 205, 160)
    d.polygon([(x + 18, y + 18), (x + 60, y + 8), (x + 95, y + 14), (x + 88, y + 30),
               (x + 70, y + 42), (x + 45, y + 48), (x + 30, y + 38), (x + 16, y + 30)], fill=land)
    d.polygon([(x + 78, y + 52), (x + 100, y + 50), (x + 108, y + 62),
               (x + 96, y + 82), (x + 82, y + 70)], fill=land)
    d.polygon([(x + 185, y + 12), (x + 215, y + 6), (x + 230, y + 14), (x + 222, y + 26),
               (x + 200, y + 28), (x + 188, y + 20)], fill=land)
    d.polygon([(x + 190, y + 34), (x + 225, y + 32), (x + 240, y + 44), (x + 228, y + 66),
               (x + 208, y + 72), (x + 196, y + 52)], fill=land)
    d.polygon([(x + 235, y + 8), (x + 300, y + 4), (x + 340, y + 12), (x + 360, y + 24),
               (x + 340, y + 36), (x + 300, y + 40), (x + 270, y + 34), (x + 245, y + 28),
               (x + 232, y + 18)], fill=land)
    d.polygon([(x + 330, y + 62), (x + 355, y + 60), (x + 362, y + 70), (x + 340, y + 74)], fill=land)
    # graticule
    for gx in range(x + 40, x + w - 20, 40):
        d.line([(gx, y + 4), (gx, y + h - 4)], fill=(30, 48, 80), width=1)
    for gy in range(y + 20, y + h - 10, 22):
        d.line([(x + 4, gy), (x + w - 4, gy)], fill=(30, 48, 80), width=1)
    # markers with labels (leader line from dot to label pill)
    fnt = font(F_SANS_B, 10)
    rects = []
    for label, (mx, my), col, (dx, dy) in MAP_MARKERS:
        px, py = x + mx, y + my
        tw = d.textlength(label, font=fnt)
        lx, ly = px + dx, py + dy
        rects.append((lx - 3, ly - 2, lx + tw + 3, ly + 12, label))
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            a, b = rects[i], rects[j]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                print(f"WARN map labels overlap: {a[4]} vs {b[4]}")
    for label, (mx, my), col, (dx, dy) in MAP_MARKERS:
        px, py = x + mx, y + my
        tw = d.textlength(label, font=fnt)
        lx, ly = px + dx, py + dy
        d.line([(px, py), (lx + tw / 2, ly + 12 if dy > 0 else ly - 2)],
               fill=(200, 210, 225), width=1)
        d.rectangle([lx - 3, ly - 2, lx + tw + 3, ly + 12], fill=(8, 16, 34))
        d.text((lx, ly), label, font=fnt, fill=WHITE, anchor="la")
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=col)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], outline=WHITE, width=1)

# ---------- layout ----------
def feature_strip(d, x, y, w, h, key, place_topic, headline, deck, source,
                  ill_w, hl_size=13, deck_size=10.5, show_source=True):
    rrect(d, [x, y, x + w, y + h], fill=PANEL, outline=(205, 198, 182), width=1, radius=3)
    ILL[key](d, x + 4, y + 4, ill_w, h - 8)
    tx = x + ill_w + 12
    tw = x + w - 10 - tx
    cy = y + 7
    text(d, (tx, cy), place_topic, font(F_SANS_B, 9), fill=CRIMSON, anchor="la")
    cy += 13
    hl = wrap(d, headline, font(F_DISP_B, hl_size), tw)
    if len(hl) > 2:
        print(f"WARN headline wraps to {len(hl)}: {headline}")
    cy = para(d, tx, cy, hl, font(F_DISP_B, hl_size), fill=NAVY, leading=int(hl_size * 1.15))
    cy += 2
    dk = wrap(d, deck, font(F_SANS, deck_size), tw)
    if len(dk) > 2:
        print(f"WARN deck wraps to {len(dk)}: {deck}")
    cy = para(d, tx, cy, dk, font(F_SANS, deck_size), fill=INK, leading=int(deck_size * 1.2))
    if show_source:
        text(d, (tx, y + h - 13), source, font(F_SANS, 8.5), fill=GREY, anchor="la")
    return cy

# ---------- main ----------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # border
    d.rectangle([6, 6, W - 6, H - 6], outline=CRIMSON, width=2)
    # ---- top bar: small masthead, small date, scope in the middle ----
    text(d, (14, 14), MASTHEAD, font(F_SANS_BLK, 19), fill=CRIMSON, anchor="la")
    text(d, (512, 24), STORY_COUNT, font(F_SANS_B, 11), fill=GREY, anchor="ma")
    text(d, (1010, 15), DATE_STR, font(F_SERIF_B, 18), fill=NAVY, anchor="ra")
    d.line([(14, 42), (1010, 42)], fill=GOLD, width=2)
    # ---- ONE big hero scene ----
    ILL["hero"](d, 14, 48, 996, 244)
    d.rectangle([14, 48, 1010, 292], outline=(150, 120, 80), width=1)
    text(d, (14, 298), HERO[0], font(F_DISP_B, 27), fill=NAVY, anchor="la")
    text(d, (14, 330), HERO[1] + "  \u2014  " + HERO[2], font(F_SANS, 13),
         fill=GREY, anchor="la")
    # ---- two main panels: storm wide, markets narrow and dark ----
    py, ph = 356, 182
    # storm (light, wide)
    rrect(d, [14, py, 600, py + ph], fill=PANEL, outline=(205, 198, 182), width=1, radius=3)
    ILL["storm"](d, 18, py + 4, 578, 92)
    text(d, (24, py + 104), "UNITED STATES \u00b7 THANKSGIVING STORM",
         font(F_SANS_B, 10), fill=CRIMSON, anchor="la")
    text(d, (24, py + 120), PANEL_STORM[0], font(F_DISP_B, 22), fill=NAVY, anchor="la")
    text(d, (24, py + 148), PANEL_STORM[1], font(F_SANS, 12), fill=INK, anchor="la")
    text(d, (24, py + 166), PANEL_STORM[2], font(F_SANS, 9), fill=GREY, anchor="la")
    # markets (dark, narrow)
    rrect(d, [608, py, 1010, py + ph], fill=NAVY_D, outline=NAVY_D, width=1, radius=3)
    ILL["markets"](d, 612, py + 4, 394, 92)
    text(d, (620, py + 104), "NEW YORK \u00b7 MARKETS", font(F_SANS_B, 10),
         fill=GOLD_L, anchor="la")
    text(d, (620, py + 120), PANEL_MARKETS[0], font(F_DISP_B, 19), fill=WHITE, anchor="la")
    text(d, (620, py + 148), PANEL_MARKETS[1], font(F_SANS, 11), fill=(205, 220, 235), anchor="la")
    text(d, (620, py + 166), PANEL_MARKETS[2], font(F_SANS, 9), fill=GOLD_L, anchor="la")
    # ---- asymmetric features: 2, then 3, then 5 ----
    # row 1: Zelensky wide + EU
    feature_strip(d, 14, 546, 546, 80, "quote", *FEAT_R1[0], ill_w=120, hl_size=14)
    feature_strip(d, 568, 546, 442, 80, "eu", *FEAT_R1[1], ill_w=120, hl_size=14)
    # row 2: Myanmar + laser + Kyiv
    feature_strip(d, 14, 634, 326, 80, "icj", *FEAT_R2[0], ill_w=88, hl_size=13)
    feature_strip(d, 348, 634, 326, 80, "laser", *FEAT_R2[1], ill_w=88, hl_size=13)
    feature_strip(d, 682, 634, 328, 80, "kyiv", *FEAT_R2[2], ill_w=88, hl_size=13)
    # row 3: five compact strips, uneven widths, no per-strip source line
    # (sources are in the footer); smaller headline so nothing wraps past 2 lines
    r3 = [(14, 184, "court", FEAT_R3[0]), (206, 210, "ballot", FEAT_R3[1]),
          (424, 200, "health", FEAT_R3[2]), (632, 190, "gaza", FEAT_R3[3]),
          (830, 180, "blast", FEAT_R3[4])]
    for fx, fw, key, feat in r3:
        feature_strip(d, fx, 722, fw, 76, key, *feat, ill_w=50, hl_size=11,
                      deck_size=10, show_source=False)
    # ---- bottom: informative map + digest ----
    # map panel
    rrect(d, [14, 806, 430, 954], fill=NAVY_D, outline=NAVY_D, width=1, radius=3)
    text(d, (24, 812), "WHERE THE DAY HAPPENED", font(F_SANS_BLK, 12), fill=WHITE, anchor="la")
    text(d, (420, 814), "8 biggest stories", font(F_SANS, 9), fill=(170, 185, 205), anchor="ra")
    draw_map(d, 22, 830, 400, 88)
    text(d, (222, 926), REGION_COUNTS, font(F_SANS, 9.5), fill=(190, 200, 215), anchor="ma")
    # digest panel (two columns, 8 + 7)
    text(d, (438, 812), "THE DAY IN BRIEF \u2014 15 MORE STORIES", font(F_SANS_BLK, 12),
         fill=NAVY, anchor="la")
    d.line([(438, 830), (1010, 830)], fill=GOLD, width=2)
    col_x = [438, 728]
    col_w = [282, 282]
    for i, (place, head) in enumerate(DIGEST):
        cx = col_x[i // 8]
        cy = 838 + (i % 8) * 15
        line = place + " \u2014 " + head
        lw = d.textlength(line, font=font(F_SANS, 10.5))
        if lw > col_w[i // 8]:
            print(f"WARN digest too long ({lw:.0f} > {col_w[i // 8]}): {line}")
        text(d, (cx, cy), place, font(F_SANS_B, 10.5), fill=CRIMSON, anchor="la")
        pw = d.textlength(place + " \u2014 ", font=font(F_SANS_B, 10.5))
        text(d, (cx + pw, cy), head, font(F_SANS, 10.5), fill=INK, anchor="la")
    # ---- footer ----
    fy = 958
    text(d, (14, fy), FOOTER_SRC, font(F_SANS, 10), fill=GREY, anchor="la")
    fy += 14
    fdl = wrap(d, FOOTER_DATE, font(F_SANS, 10), 996)
    fy = para(d, 14, fy, fdl, font(F_SANS, 10), fill=GREY, leading=12)
    fy += 2
    text(d, (14, fy), FOOTER_NOTE, font(F_SERIF_I, 9), fill=GREY, anchor="la")
    fy += 12
    print(f"final_y={fy}")
    img.save(OUT, optimize=True)
    print(f"saved {OUT} ({img.size[0]}, {img.size[1]})")

if __name__ == "__main__":
    main()
