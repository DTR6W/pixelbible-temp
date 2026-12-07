# Adapter: channel's original look (scene6 backgrounds + chars2 characters) for the v9 Shorts generator.
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "old")); sys.path.insert(0, os.path.join(HERE, "old", "px"))
import scene6 as S6, chars2
from scene6 import C, rock_wall, hut, town, tree, cross

PW, PH = 180, 320
FEET = 226
F32 = np.float32

# ---- extra characters / tweaks
SP = chars2.SPECS
SP["Girl"] = dict(robe="rose", w=(9, 12), hem=100, sash="brown", skin="tan", hair="hair", style="veil", veil="cream", inner="cream", beard=None,
                  prop="none", brow="hair", eyes=(36, 24, 20), sleeve="short", trim="cream", kid=True, kind=True)
SP["Villain"] = dict(robe="black", w=(12, 16), hem=109, mantle="crimson", sash="brown", skin="tan", hair="black", style="sides", beard=("black", 6, 8),
                     prop="none", brow="black", eyes=(20, 14, 14), sleeve="long", trim="crimson")
SP["Pharaoh"] = SP["King"]
SP["King"] = dict(robe="crimson", w=(13, 19), hem=109, mantle="gold", sash="gold", skin="tan", hair="black", style="crown", beard=("black", 7, 8),
                  prop="scepter", brow="black", eyes=(30, 20, 18), sleeve="long", trim="gold")
SP["Moses"] = dict(SP["Moses"], prop="staff")
SP["Woman"] = dict(SP["Woman"], prop="none")
for nm in list(SP):
    if SP[nm].get("prop") in ("net", "rod", "sling", "scroll", "tablets", "jar"): SP[nm] = dict(SP[nm], prop="none")
NAMES = set(SP) | {"sheep"}

# ---- environments
ENV_MAP = {"temple": "palace", "palace": "palace", "house": "house", "prison": "prison", "shore": "shore",
           "day": "day", "golden": "golden", "dusk": "dusk", "dawn": "dawn", "night": "night", "storm": "storm", "desert": "desert"}
INDOOR = {"palace", "house", "prison", "shore"}

def _tent(arr, x, yb, col=(196, 170, 130)):
    for k in range(28):
        w = int(k * 0.9)
        y = yb - 28 + k
        x0, x1 = max(0, x - w), min(PW, x + w + 1)
        if x1 > x0: arr[y, x0:x1] = C(col) * (0.82 if k % 6 == 0 else 1.0)
    arr[yb - 14:yb, max(0, x - 3):x + 4] = C((60, 40, 30))

def _wall(arr):
    rock_wall(arr, 0, PW, 104, 150, (196, 170, 130), seed=8)
    for x in range(0, PW, 12): arr[98:104, x:x + 7] = C((196, 170, 130)); arr[98:99, x:x + 7] = C((226, 204, 164))
    arr[118:150, 78:102] = C((60, 40, 30)); arr[114:118, 80:100] = C((60, 40, 30))

def _tomb(arr, x, yb):
    for y in range(yb - 56, yb):
        f = (y - (yb - 56)) / 56.0; w = int(26 + 12 * min(1, f * 2))
        arr[y, max(0, x - w):min(PW, x + w)] = C((128, 120, 112)) * (0.9 + 0.1 * ((y // 6) % 2))
    yy, xx = np.mgrid[0:PH, 0:PW]
    d = ((xx - x) ** 2 / 100.0 + (yy - (yb - 16)) ** 2 / 196.0) < 1
    arr[d] = C((20, 16, 18))
    d2 = ((xx - (x + 24)) ** 2 + (yy - (yb - 12)) ** 2) < 150
    arr[d2] = C((150, 142, 132))

def _boat(arr, x, yb):
    for k in range(10):
        w = 26 - k
        arr[yb - 10 + k, max(0, x - w):min(PW, x + w)] = C((110, 70, 40)) if k > 1 else C((150, 100, 60))
    arr[yb - 50:yb - 10, x:x + 2] = C((90, 60, 36))
    for k in range(34):
        arr[yb - 48 + k, x + 2:min(PW, x + 2 + int(k * 0.6))] = C((236, 228, 210))

def _pillars(arr):
    for px in (8, 152):
        arr[60:226, px:px + 20] = C((214, 200, 176)); arr[60:226, px:px + 4] = C((240, 230, 210)); arr[60:226, px + 16:px + 20] = C((170, 156, 136))
        arr[54:62, px - 3:px + 23] = C((226, 212, 186)); arr[220:228, px - 3:px + 23] = C((190, 176, 150))

def _crosses(arr):
    for x, h in ((50, 48), (90, 62), (130, 48)): cross(arr, x, 160, h)

def background(env, props):
    """props from the story format: strings or (name, x, ...) tuples."""
    e = ENV_MAP.get(env, "day")
    outdoor_p, extra = [], []
    names = []
    for p in props:
        nm = p if isinstance(p, str) else p[0]
        x = None if isinstance(p, str) or len(p) < 2 else p[1]
        names.append(nm)
        if nm == "palm": outdoor_p.append(("palm", x, 160, 52))
        elif nm == "tree": outdoor_p.append(("tree", x, 162, 50))
        elif nm == "olive": outdoor_p.append(("olive", x, 162, 42))
        elif nm == "well": outdoor_p.append(("well", x, 168))
        elif nm == "altar": outdoor_p.append(("altar", x, 168))
        elif nm == "cross": outdoor_p.append(("cross", x, 166, 62))
        elif nm == "statue": outdoor_p.append(("statue", x, 168))
        elif nm in ("town", "house"):
            outdoor_p += [("hut", 22, 156, 34, 26, (196, 160, 116), (150, 110, 70)), ("hut", 150, 156, 34, 26, (186, 150, 108), (140, 100, 64))]
        else: extra.append((nm, x))
    key = (env, tuple(sorted(str(p) for p in props)))
    if key in _BG: return _BG[key]
    if e in INDOOR:
        arr = S6.static(e if e != "palace" else ("palace" if env == "palace" else "palace"), ["throne"] if ("throne" in names and env == "palace") else (["table"] if "table" in names and e == "palace" else []))
        arr = arr.copy()
        if env == "temple": _pillars(arr)
    else:
        arr = S6.build_outdoor(e, outdoor_p) if outdoor_p else S6.build_outdoor(e, [])
        if any(n == "wall" for n, _ in extra):
            _wall(arr)
    for nm, x in extra:
        if nm == "tent": _tent(arr, x, 160)
        elif nm == "tomb": _tomb(arr, x, 168)
        elif nm == "crosses": _crosses(arr)
        elif nm == "boat" and e == "shore": _boat(arr, x, 150)
    _BG[key] = arr
    return arr
_BG = {}

def animate(arr, env, t):
    e = ENV_MAP.get(env, "day")
    if e in ("prison", "house"): S6.dyn_room(arr, e, t)
    elif e == "palace": S6.dyn_palace(arr, e, t, [])
    elif e == "shore": S6.dyn_sea(arr, e, t)
    else: S6.dyn_outdoor(arr, e, t, [])
    if env == "night":
        arr[:] = np.clip(arr * 1.35 + np.array([14, 18, 30], dtype=F32), 0, 255)
    if env == "storm":
        r = random.Random(int(t * 30))
        for _ in range(60):
            x = r.randrange(PW); y = r.randrange(PH - 8)
            arr[y:y + 6, x] = np.clip(arr[y:y + 6, x] * 0.6 + C((170, 180, 210)) * 0.4, 0, 255)

# ---- poses: my pose names -> chars2 arm poses (angle from hanging, forearm bend) + extras
def pose(p, k, side):
    s = math.sin
    if p in ("idle", "look_up", "walk"): return None, {}
    if p == "talk": return {"ra": (40 + 28 * s(k * 3.1), -34 + 10 * s(k * 5)), "la": (14 + 8 * s(k * 2.3), 10)}, {}
    if p == "point": return {"ra": (95 + 5 * s(k * 3), -6)}, {}
    if p == "point_up": return {"ra": (165 + 4 * s(k * 3), -4)}, {}
    if p in ("raise", "praise"): return {"la": (150 + 8 * s(k * 4), -8), "ra": (150 + 8 * s(k * 4 + 1), -8)}, {}
    if p == "cheer": return {"la": (140 + 15 * s(k * 7), -10), "ra": (140 + 15 * s(k * 7 + 2), -10)}, {"hop": abs(s(k * 7)) * 3}
    if p == "welcome": return {"la": (75, -8), "ra": (75, -8)}, {}
    if p in ("pray", "hands"): return {"la": (10, -150), "ra": (10, -150)}, {}
    if p == "hide_face": return {"la": (160, -160), "ra": (160, -160)}, {"rot": 4 * side}
    if p == "shield_eyes": return {"ra": (140, -150)}, {}
    if p == "cower": return {"la": (140, -130), "ra": (140, -130)}, {"rot": 7 * side, "sq": 0.95}
    if p in ("offer", "carry"): return {"la": (30, -110), "ra": (30, -110)}, {}
    if p == "hug": return {"la": (45, -120), "ra": (45, -120)}, {}
    if p == "strike": return {"ra": (100 + 50 * s(k * 6), -10)}, {}
    if p in ("dig", "hammer"): return {"la": (60 + 25 * s(k * 5), -30), "ra": (60 + 25 * s(k * 5), -30)}, {}
    if p == "laugh": return {"la": (20, -130), "ra": (20, -130)}, {"hop": abs(s(k * 9)) * 1.5}
    if p == "shout": return {"ra": (135 + 10 * s(k * 6), -15), "la": (20, 10)}, {}
    if p == "eat": return {"ra": (20, -150)}, {}
    if p == "bow": e = min(1.0, k / 0.8); return {"la": (20, 30), "ra": (20, 30)}, {"rot": 18 * e * side, "sq": 1 - 0.05 * e}
    if p == "kneel": return {"la": (10, -150), "ra": (10, -150)}, {"sq": 0.78, "rot": 6 * side}
    if p == "flee": return {"la": (150, -20), "ra": (150, -20)}, {}
    if p in ("cross_arms", "cross"): return {"la": (92, 0), "ra": (92, 0)}, {}
    if p in ("lie", "sleep", "fall", "dead"): return None, {"rot": 88 * side, "lie": True}
    return None, {}

_SC = {}
def draw_char(base, name, x, yf, s, p, t, lt, flip=False, talk=0.0, seed=0, walk=0.0):
    if name == "sheep":
        arr = S6.es.SP["sheep"](t + seed, 0.4)
    else:
        side = -1 if flip else 1
        pz, ex = pose(p, lt, side)
        blink = (t * 0.9 + seed * 0.37) % 3.4 < 0.12
        amp = talk
        if p in ("shout", "laugh", "cheer") and amp == 0: amp = 0.35 + 0.25 * math.sin(t * 9)
        arr = chars2.draw(name, t + seed, amp, blink, pz, walk=walk, look=0.0)
    im = Image.fromarray(arr, "RGBA")
    ex = ex if name != "sheep" else {}
    sq = ex.get("sq", 1.0)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s * sq))), Image.NEAREST)
    if ex.get("rot"):
        im = im.rotate(-ex["rot"], resample=Image.NEAREST, expand=True, center=(im.width / 2, im.height))
        if ex.get("lie"):
            bb = im.getbbox()
            if bb: im = im.crop(bb)
            base.paste(im, (int(x - im.width / 2), int(yf - im.height + 2)), im); return
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    hop = ex.get("hop", 0)
    base.paste(im, (int(x - im.width / 2), int(yf - im.height + 3 - hop)), im)
