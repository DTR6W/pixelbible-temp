import subprocess, sys, json
from PIL import Image
key = sys.argv[1]; f = f"out9/{key}/{key}.mp4"
m = json.load(open(f"out9/{key}/meta.json")); T = m["dur"]
ts = [0.0] + [s + d * 0.55 for s, d in m["scenes"]] + [T - 0.5]
ims = []
for i, t in enumerate(ts):
    o = f"rev/{key}_{i}.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=216:-1", o]); ims.append(Image.open(o))
w, h = ims[0].size; cols = min(len(ims), 8)
g = Image.new("RGB", (w * cols, h * ((len(ims) + cols - 1) // cols)))
for i, im in enumerate(ims): g.paste(im, ((i % cols) * w, (i // cols) * h))
g.save(f"rev/{key}.png")
lu = subprocess.run(["ffmpeg", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
I = [l for l in lu.splitlines() if l.strip().startswith("I:")][-1].split()[1]
first = Image.open(f"rev/{key}_0.png").convert("L"); import numpy as np
print(key, "dur", round(T, 1), "LUFS", I, "firstframe_lum", int(np.asarray(first).mean()), "scenes", len(m["scenes"]))
