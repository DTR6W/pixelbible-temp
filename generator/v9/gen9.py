# Pixel Bible generator v9: v8 pipeline + the channel's original look (scene6 backgrounds, chars2 characters, DejaVu text, bloom grade).
# Rules baked in: hook scene first, no black first frame, narrator and character lines never overlap,
# character lines in light-blue quotes, keyword captions, short CTA over the last scene, -14 LUFS.
import sys, os, math, random, subprocess, json
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import old_art as A

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, K = 1080, 1920, 30, 6
SR = 24000
NARR = ("am_michael", 1.0)
VOICE = {"Jesus": ("bm_george", 0.95), "God": ("am_onyx", 0.9), "Angel": ("am_onyx", 0.95), "Mary": ("af_heart", 1.0), "Woman": ("af_sarah", 1.0),
         "Girl": ("af_sky", 1.05), "Queen": ("bf_isabella", 1.0), "Boy": ("af_nicole", 1.08), "Peter": ("am_eric", 1.0), "John": ("am_liam", 1.0),
         "Paul": ("am_puck", 1.0), "Moses": ("bm_daniel", 0.95), "Elder": ("bm_daniel", 0.95), "King": ("bm_lewis", 0.95), "Solomon": ("bm_lewis", 1.0),
         "David": ("am_liam", 1.0), "Soldier": ("am_fenrir", 1.0), "Villain": ("am_fenrir", 0.95), "Pharisee": ("bm_fable", 1.0), "Priest": ("bm_fable", 0.95),
         "Fisherman": ("am_echo", 1.0), "Shepherd": ("am_adam", 1.0), "Crowd": ("am_fenrir", 1.05), "Governor": ("bm_lewis", 0.95)}
ECHO_ENV = {"palace", "temple", "prison"}
F_TITLE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_CAP = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_fc = {}
def font(path, sz):
    k = (path, sz)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, sz)
    return _fc[k]

# ------------------------------------------------------------------ story model
def parse_cast(specs):
    out = []
    for sp in specs:
        tk = sp.split(); c = dict(n=tk[0], x=float(tk[1]), y=A.FEET, s=1.0, flip=False, acts=[(0.0, "idle")], walk=None)
        for t in tk[2:]:
            if t == "f": c["flip"] = True
            elif t[0] == "s" and t[1:].replace(".", "").isdigit(): c["s"] = round(float(t[1:]) / 1.75, 3)
            elif t[0] == "y" and t[1:].isdigit(): c["y"] = int(t[1:]) - 22
            elif t[0] == "t" and ":" in t:
                a, b = t[1:].split(":"); c["acts"].append((float(a), b))
            elif t[0] == "w" and "@" in t:
                tx, tt = t[1:].split("@"); a, b = tt.split("-"); c["walk"] = (float(tx), float(a), float(b))
        c["acts"].sort(key=lambda z: z[0])
        if len(c["acts"]) > 1 and c["acts"][1][0] == 0: c["acts"] = c["acts"][1:]
        out.append(c)
    return out

def spread(cast):
    """Keep every standing character fully on screen and apart from the others (no overlapping bodies)."""
    stand = [c for c in cast if c["y"] >= A.FEET - 30]
    if len(stand) >= 4:
        for c in stand: c["s"] = min(c["s"], 0.74)
    gap = 54 if len(stand) <= 3 else 40
    lo, hi = 32, 148
    for c in cast:
        c["x"] = min(max(c["x"], lo), hi)
        if c["walk"]:
            tx = c["walk"][0]
            if 0 < tx < 180: tx = min(max(tx, 38), 142)   # stay fully in frame (only clear exits leave the screen)
            c["walk"] = (tx, c["walk"][1], c["walk"][2])
    st = sorted(stand, key=lambda c: c["x"])
    for _ in range(40):
        moved = False
        for a, b in zip(st, st[1:]):
            dx = b["x"] - a["x"]
            if dx < gap:
                push = (gap - dx) / 2 + 0.5; a["x"] -= push; b["x"] += push; moved = True
        for c in st: c["x"] = min(max(c["x"], lo), hi)
        if not moved: break
    if len(st) * gap > hi - lo + gap:
        step = (hi - lo) / max(1, len(st) - 1)
        for i, c in enumerate(st): c["x"] = lo + i * step

def pose_at(c, lt):
    p = c["acts"][0][1]
    for a, b in c["acts"]:
        if lt >= a: p = b
    if c["walk"]:
        tx, a, b = c["walk"]
        if a <= lt < b and p in ("idle", "talk"): p = "walk"
    return p

def x_at(c, lt):
    if not c["walk"]: return c["x"]
    tx, a, b = c["walk"]
    if lt <= a: return c["x"]
    if lt >= b: return tx
    f = (lt - a) / (b - a); f = f * f * (3 - 2 * f)
    return c["x"] + (tx - c["x"]) * f

# ------------------------------------------------------------------ TTS
_K = None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(f"{ROOT}/models/kokoro-v1.0.onnx", f"{ROOT}/models/voices-v1.0.bin")
    return _K

def tts(text, voice, speed, path):
    if os.path.exists(path):
        x, _ = sf.read(path); return x
    x, sr = kokoro().create(text, voice=voice, speed=speed, lang="en-us")
    assert sr == SR
    idx = np.where(np.abs(x) > 0.01)[0]
    if len(idx): x = x[max(0, idx[0] - int(0.02 * SR)):idx[-1] + int(0.08 * SR)]
    x = x / (np.abs(x).max() + 1e-9) * 0.9
    sf.write(path, x, SR); return x

def voice_fx(x, echo=False, deep=False):
    from pedalboard import Pedalboard, HighpassFilter, Compressor, Reverb, LowShelfFilter, Limiter, Delay
    chain = [HighpassFilter(80), LowShelfFilter(cutoff_frequency_hz=200, gain_db=2.0), Compressor(threshold_db=-18, ratio=3, attack_ms=5, release_ms=80)]
    if deep: chain.append(Reverb(room_size=0.6, wet_level=0.18, dry_level=0.9))
    if echo: chain += [Delay(delay_seconds=0.09, feedback=0.25, mix=0.18), Reverb(room_size=0.75, damping=0.4, wet_level=0.22, dry_level=0.85)]
    chain.append(Limiter(-1.0))
    y = Pedalboard(chain)(x.astype(np.float32).reshape(1, -1), SR).reshape(-1)
    return y

# ------------------------------------------------------------------ build
def build(story, outdir):
    os.makedirs(outdir, exist_ok=True)
    key = story["key"]
    scenes = [dict(sc) for sc in story["scenes"]]
    for sc in scenes:
        sc["cast_p"] = parse_cast(sc.get("cast", []))
        spread(sc["cast_p"])
    # CTA scene over the final story scene
    last = scenes[-1]
    cta_text = f'{story["lesson"]} Comment {story["word"].lower()} below, and subscribe!'
    cta = dict(t=("COMMENT", story["word"].upper()), env=last["env"], props=last.get("props", []), cast_p=[dict(c, acts=[(0.0, (c["acts"][-1][1] if c["acts"][-1][1] in ("cheer", "praise", "raise", "welcome", "pray", "hands", "kneel", "point_up", "look_up", "hug", "bow") else "idle"))], walk=None, x=(c["walk"][0] if c["walk"] else c["x"])) for c in last["cast_p"]],
               n=cta_text, lines=[], cam="pull", cta=True, kw=[story["word"].upper()])
    scenes.append(cta)
    # ---------------- audio per scene (sequential segments)
    segs_all = []; auds = []
    for si, sc in enumerate(scenes):
        parts = [p.strip() for p in sc.get("n", "").split(" | ")]
        lines = sc.get("lines", [])
        nv = sc.get("voice")
        nvoice = VOICE.get(nv, NARR) if nv else NARR
        out = []; segs = []; cur = 0
        def add(x, text, who):
            nonlocal cur
            segs.append((cur / SR, (cur + len(x)) / SR, text, who)); out.append(x); cur += len(x)
        def gap(sec):
            nonlocal cur
            z = np.zeros(int(sec * SR)); out.append(z); cur += len(z)
        echo = sc.get("env") in ECHO_ENV
        for pk, ptx in enumerate(parts):
            if ptx:
                x = tts(ptx, nvoice[0], nvoice[1] * 1.08, f"{outdir}/s{si}_p{pk}.wav")
                x = voice_fx(x, echo=(echo and nv is not None), deep=(nv in ("God", "Angel")))
                add(x, ptx, nv)
            if pk < len(lines):
                who, ltxt = lines[pk]; v = VOICE.get(who, ("am_echo", 1.0))
                gap(0.18)
                y = tts(ltxt, v[0], v[1] * 1.04, f"{outdir}/s{si}_l{pk}.wav")
                add(voice_fx(y, echo=echo, deep=(who in ("God", "Angel"))), ltxt, who); gap(0.1)
        for j in range(len(parts), len(lines)):
            who, ltxt = lines[j]; v = VOICE.get(who, ("am_echo", 1.0))
            gap(0.18); y = tts(ltxt, v[0], v[1] * 1.04, f"{outdir}/s{si}_l{j}.wav")
            add(voice_fx(y, echo=echo, deep=(who in ("God", "Angel"))), ltxt, who); gap(0.1)
        au = np.concatenate(out) if out else np.zeros(SR)
        auds.append(au); segs_all.append(segs)
    starts = []; durs = []; pos = 0.0
    for si, au in enumerate(auds):
        lead = 0.12 if si == 0 else 0.22
        tail = 0.35 if si < len(auds) - 1 else 0.9
        starts.append(pos); durs.append(lead + len(au) / SR + tail); pos += durs[-1]
    TOTAL = pos
    n = int(TOTAL * SR) + SR
    voice = np.zeros(n)
    seg_abs = []
    for si, au in enumerate(auds):
        lead = 0.12 if si == 0 else 0.22
        a = int((starts[si] + lead) * SR); voice[a:a + len(au)] += au
        for (g0, g1, text, who) in segs_all[si]:
            seg_abs.append(dict(si=si, t0=starts[si] + lead + g0, t1=starts[si] + lead + g1, text=text, who=who, a=a + int(g0 * SR), b=a + int(g1 * SR)))
    # ---------------- word timing from speech mask (per segment)
    words = []
    for gi, sg in enumerate(seg_abs):
        x = voice[sg["a"]:sg["b"]]; win = int(0.01 * SR); m = max(1, len(x) // win)
        env = np.array([np.sqrt(np.mean(x[i * win:(i + 1) * win] ** 2)) for i in range(m)])
        sp = env > max(0.01, env.max() * 0.08); cum = np.concatenate([[0], np.cumsum(sp)]) / 100.0; tot = cum[-1]
        toks = sg["text"].split(); line = sg["who"] is not None and not scenes[sg["si"]].get("voice")
        if line and toks: toks[0] = "“" + toks[0]; toks[-1] = toks[-1] + "”"
        ws = [len(t.strip(",.:?!;“”")) + 1.3 for t in toks]; tw = sum(ws); c = 0
        def t_of(st):
            j = int(np.searchsorted(cum, st)); return min(j, m) * 0.01
        for ti, (tk, w) in enumerate(zip(toks, ws)):
            a = t_of(tot * c / tw); c += w; b = t_of(tot * c / tw)
            words.append(dict(w=tk, t0=sg["t0"] + a, t1=sg["t0"] + b, si=sg["si"], gi=gi, line=line))
    chunks = []; cur = []
    for i, wd in enumerate(words):
        if cur and (words[cur[-1]]["gi"] != wd["gi"]): chunks.append(cur); cur = []
        cur.append(i)
        if len(cur) >= 3 or wd["w"][-1] in ",.:?!;”" or len(" ".join(words[q]["w"] for q in cur)) > 15:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    chunk_t = []
    for ci, c in enumerate(chunks):
        a = words[c[0]]["t0"]; b = words[c[-1]]["t1"] + 0.12
        if ci + 1 < len(chunks) and words[chunks[ci + 1][0]]["gi"] == words[c[0]]["gi"]: b = max(b, words[chunks[ci + 1][0]]["t0"] - 0.01)
        chunk_t.append((a, b))
    # ---------------- mouth amplitude for line speakers
    spf = SR // FPS; nfr = int(TOTAL * FPS) + 1
    rms = np.array([np.sqrt(np.mean(voice[i * spf:(i + 1) * spf] ** 2)) for i in range(nfr)])
    rms = rms / (np.percentile(rms[rms > 0.005], 90) + 1e-9) if (rms > 0.005).any() else rms
    def speaker_at(t):
        for sg in seg_abs:
            if sg["t0"] <= t < sg["t1"]: return sg["who"], sg["si"]
        return None, None
    # ---------------- music + sfx
    music = make_music(n, story.get("mood", "warm"))
    sfx = np.zeros(n)
    rng = np.random.default_rng(3)
    for si in range(1, len(scenes)):
        a = int((starts[si] - 0.05) * SR); L = int(0.45 * SR)
        noise = rng.standard_normal(L) * np.hanning(L) * 0.12
        from scipy.signal import butter, lfilter
        bb, aa = butter(2, [400 / (SR / 2), 3000 / (SR / 2)], btype="band"); noise = lfilter(bb, aa, noise)
        sfx[a:a + L] += noise[:max(0, min(L, n - a))]
    for si, sc in enumerate(scenes):
        for bt in sc.get("boom", []) + ([sc["quake"][0]] if sc.get("quake") else []):
            a = int((starts[si] + bt) * SR); L = int(1.4 * SR); tt = np.arange(L) / SR
            boom = (np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 3.2) * 0.55 + rng.standard_normal(L) * np.exp(-tt * 6) * 0.08)
            sfx[a:a + L] += boom[:max(0, min(L, n - a))]
    # CTA chime
    a = int((starts[-1] + 0.1) * SR); L = int(1.2 * SR); tt = np.arange(L) / SR
    sfx[a:a + L] += (np.sin(2 * np.pi * 1318 * tt) + 0.5 * np.sin(2 * np.pi * 1976 * tt)) * np.exp(-tt * 4) * 0.08
    venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
    duck = 1 - 0.72 * np.clip(venv / 0.05, 0, 1)
    fade = np.clip(np.arange(n) / (0.4 * SR), 0, 1) * np.clip((TOTAL * SR - np.arange(n)) / (0.8 * SR), 0, 1)
    mix = voice + music * duck * fade * 0.9 + sfx
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.95
    sf.write(f"{outdir}/mix.wav", mix[:int(TOTAL * SR)].astype(np.float32), SR)
    # ---------------- video
    vid = f"{outdir}/{key}.mp4"; tmp = vid + ".tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{outdir}/mix.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp],
                          stdin=subprocess.PIPE)
    yy = np.arange(H); xx = np.arange(W)
    YG, XG = np.mgrid[0:H, 0:W]
    VIG = (1 - 0.42 * np.clip(((XG - W / 2) / (W * 0.72)) ** 2 + ((YG - H / 2) / (H * 0.68)) ** 2, 0, 1)).astype(np.float32)[..., None]
    del YG, XG
    def layer(si, t, fi):
        sc = scenes[si]; lt = t - starts[si]; dur = durs[si]
        arr = A.background(sc["env"], sc.get("props", [])).copy()
        A.animate(arr, sc["env"], t)
        bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
        who, wsi = speaker_at(t)
        amp = float(rms[min(fi, nfr - 1)])
        for ci, c in enumerate(sorted(sc["cast_p"], key=lambda c: c["y"])):
            p = pose_at(c, lt)
            spk = who is not None and wsi == si and c["n"] == who
            talk = amp if spk else 0.0
            if spk and p == "idle": p = "talk"
            wk = 1.0 if (c["walk"] and c["walk"][1] <= lt < c["walk"][2]) else 0.0
            if c["y"] < A.FEET - 40:   # hanging in a basket from the wall
                dd = ImageDraw.Draw(bg); bx = x_at(c, lt); by = c["y"] + 4 * math.sin(lt * 1.5)
                dd.line([(bx - 12, 0), (bx - 12, by - 8)], fill=(150, 120, 80), width=1); dd.line([(bx + 12, 0), (bx + 12, by - 8)], fill=(150, 120, 80), width=1)
                A.draw_char(bg, c["n"], bx, by, c["s"], p, t, lt, flip=c["flip"], talk=talk, seed=ci)
                dd.rectangle([bx - 16, by - 22, bx + 16, by + 2], fill=(170, 130, 70))
                for y_ in range(int(by) - 20, int(by) + 2, 4): dd.line([(bx - 16, y_), (bx + 16, y_)], fill=(140, 100, 50))
                continue
            A.draw_char(bg, c["n"], x_at(c, lt), c["y"], c["s"], p, t, lt, flip=c["flip"], talk=talk, seed=ci, walk=wk)
        arr = np.asarray(bg)
        mode = sc.get("cam", "push"); u = min(1.0, lt / max(0.5, dur))
        if mode == "snap": z = 1.0 + 0.12 * (1 - (1 - min(1, lt / 0.35)) ** 3) + 0.02 * u
        elif mode == "pull": z = 1.10 - 0.10 * u
        elif mode == "push2": z = 1.0 + 0.12 * u
        elif mode == "still": z = 1.0
        else: z = 1.0 + 0.06 * u
        fx_, fy_ = sc.get("focus", (90, 176))
        if fy_ > 200: fy_ = 176
        shx = shy = 0.0
        if sc.get("quake"):
            q0, q1 = sc["quake"]
            if q0 <= lt <= q1: k_ = 2.5 * (1 - (lt - q0) / max(0.01, q1 - q0)); shx = random.uniform(-k_, k_); shy = random.uniform(-k_, k_)
        cx = fx_ * K + shx * K; cy = fy_ * K + shy * K
        half_w = W / 2 / z; half_h = H / 2 / z
        cx = min(max(cx, half_w), W - half_w); cy = min(max(cy, half_h), H - half_h)
        sx = ((cx - half_w + xx / z) / K).astype(int).clip(0, A.PW - 1)
        sy = ((cy - half_h + yy / z) / K).astype(int).clip(0, A.PH - 1)
        big = arr[sy][:, sx]
        # bloom from a small copy (as in the original generator)
        small = Image.fromarray(arr).resize((90, 160), Image.BILINEAR).point(lambda v: int(max(0, v - 185) * 1.6)).filter(ImageFilter.GaussianBlur(2))
        bl = np.asarray(small.resize((W, H), Image.BICUBIC)).astype(np.float32)
        f = big.astype(np.float32) + bl * 0.55
        return f
    for fi in range(int(TOTAL * FPS)):
        t = fi / FPS
        si = max(i for i in range(len(scenes)) if starts[i] <= t + 1e-6)
        sc = scenes[si]; lt = t - starts[si]
        frame = layer(si, t, fi)
        if si > 0 and lt < 0.45:
            k = min(1.0, (lt + 0.05) / 0.5); k = 1 - (1 - k) ** 3
            frame = layer(si - 1, t, fi) * (1 - k) + frame * k
        frame = frame * VIG
        frame = (frame - 128) * 1.06 + 132
        if sc.get("cta"): frame *= 0.6
        fl = 0.0
        for ft in sc.get("flash", []):
            if ft <= lt < ft + 0.6: fl = max(fl, 0.85 * math.exp(-(lt - ft) * 6))
        if fl: frame = frame * (1 - fl) + 255 * fl
        im = Image.fromarray(frame.clip(0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        draw_title(d, sc, lt, si == len(scenes) - 1)
        draw_caption(d, t, words, chunks, chunk_t, set(k.upper() for k in sc.get("kw", [])))
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    assert ff.returncode == 0
    os.replace(tmp, vid)
    meta = dict(key=key, dur=TOTAL, scenes=[(round(s, 2), round(d_, 2)) for s, d_ in zip(starts, durs)])
    json.dump(meta, open(f"{outdir}/meta.json", "w"))
    return vid, TOTAL

def draw_title(d, sc, lt, is_cta):
    l1, l2 = sc["t"]
    def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
    pop = 1 + 0.22 * (1 - ease(lt / 0.4))
    if is_cta: pop *= 1 + 0.05 * math.sin(lt * 7)
    for txt, y, sz, col, a, dx in ((l1, 120, 84, (255, 255, 255), ease(lt / 0.35), int(60 * (1 - ease(lt / 0.5)))),
                                   (l2, 225, int(118 * pop), (255, 210, 90), ease((lt - 0.15) / 0.35), int(-60 * (1 - ease((lt - 0.1) / 0.5))))):
        if not txt or a <= 0: continue
        f = font(F_TITLE, sz)
        while d.textlength(txt, font=f) > W - 90 and sz > 20: sz -= 4; f = font(F_TITLE, sz)
        tw = d.textlength(txt, font=f)
        col2 = col if a >= 1 else tuple(int(10 + (c - 10) * a) for c in col)
        d.text(((W - tw) / 2 + dx, y + (1 - a) * 40), txt, font=f, fill=col2, stroke_width=7, stroke_fill=(10, 10, 32))

def draw_caption(d, t, words, chunks, chunk_t, kw):
    for ci, (a, b) in enumerate(chunk_t):
        if a - 0.03 <= t < b:
            c = chunks[ci]
            info = []
            for i in c:
                w = words[i]; key = (w["w"].strip(",.:?!;“”").upper() in kw) and not w["line"]
                act = w["t0"] <= t < w["t1"]
                k = min(1.0, (t - w["t0"]) / 0.14) if act else 1
                pop = 1 + 0.22 * math.sin(math.pi * k) if act and k < 1 else 1.0
                sz = int((90 if key else 84) * pop) if act else (78 if key else 74)
                info.append((w, sz, key, act))
            fonts = [font(F_CAP, s) for _, s, _, _ in info]
            ws = [d.textlength(w["w"], font=f) for (w, _, _, _), f in zip(info, fonts)]
            sp = 22; tot = sum(ws) + sp * (len(ws) - 1)
            if tot > W - 100:
                r = (W - 120) / tot; fonts = [font(F_CAP, int(s * r)) for _, s, _, _ in info]; ws = [d.textlength(w["w"], font=f) for (w, _, _, _), f in zip(info, fonts)]; tot = sum(ws) + sp * (len(ws) - 1)
            x = (W - tot) / 2; y0 = 540
            for (w, sz, key, act), f, wd in zip(info, fonts, ws):
                if w["line"]: col = (150, 225, 255) if (act or w["t0"] <= t) else (110, 160, 200)
                elif key: col = (255, 90, 60) if act else ((255, 150, 110) if w["t0"] <= t else (200, 170, 170))
                else: col = (255, 214, 72) if act else ((255, 255, 255) if w["t0"] <= t else (185, 185, 210))
                jx = random.Random(int(t * FPS) + int(wd)).uniform(-3, 3) if (key and act) else 0
                d.text((x + jx, y0 + 96 - f.size - (6 if act else 0)), w["w"], font=f, fill=col, stroke_width=7, stroke_fill=(8, 6, 24))
                x += wd + sp
            break

def make_music(n, mood):
    t = np.arange(n) / SR
    roots = {"warm": [220.0, 174.6, 196.0, 164.8], "tense": [146.8, 138.6, 155.6, 130.8], "hope": [261.6, 196.0, 220.0, 174.6]}[mood if mood in ("warm", "tense", "hope") else "warm"]
    bar = 3.2; out = np.zeros(n)
    for i, r in enumerate(roots * 30):
        a = int(i * bar * SR)
        if a >= n: break
        L = min(int(bar * 1.15 * SR), n - a); tt = np.arange(L) / SR
        env = np.minimum(1, tt / 0.6) * np.minimum(1, (bar * 1.15 - tt) / 0.8)
        third = 1.189 if mood == "tense" else 1.26
        for f, g in ((r, 0.05), (r * third, 0.035), (r * 1.5, 0.035), (r / 2, 0.04)):
            out[a:a + L] += np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt)) * env * g
        for k in range(4):
            b = a + int(k * bar / 4 * SR); Lb = min(int(0.9 * SR), n - b)
            if Lb <= 0: continue
            tb = np.arange(Lb) / SR; f = r * 2 * [1, 1.5, 1.26, 2][k]
            out[b:b + Lb] += np.sin(2 * np.pi * f * tb) * np.exp(-tb * 4.5) * 0.025
    from pedalboard import Pedalboard, Reverb, LowpassFilter
    return Pedalboard([LowpassFilter(3000), Reverb(room_size=0.8, wet_level=0.4, dry_level=0.7)])(out.astype(np.float32).reshape(1, -1), SR).reshape(-1)[:n]

if __name__ == "__main__":
    import stories8 as S
    key = sys.argv[1]
    st = S.STORIES[key]
    v, T = build(st, f"{ROOT}/out9/{key}")
    print("done", key, round(T, 1))
