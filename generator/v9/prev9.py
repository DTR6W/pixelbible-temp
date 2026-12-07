import sys; sys.path.insert(0,'.')
from PIL import Image
import numpy as np, gen9 as G, old_art as A, stories8 as S
keys = sys.argv[1:] or list(S.STORIES)
for key in keys:
    st = S.STORIES[key]; ims = []
    for sc in st["scenes"]:
        cast = G.parse_cast(sc["cast"]); G.spread(cast)
        arr = A.background(sc["env"], sc.get("props", [])).copy(); A.animate(arr, sc["env"], 2.0)
        bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        for ci, c in enumerate(sorted(cast, key=lambda c: c["y"])):
            lt = 2.0; p = G.pose_at(c, lt)
            if c["y"] < A.FEET - 40:
                A.draw_char(bg, c["n"], c["x"], c["y"], c["s"], p, 2.0, lt, flip=c["flip"]); continue
            A.draw_char(bg, c["n"], G.x_at(c, lt), c["y"], c["s"], p, 2.0, lt, flip=c["flip"], seed=ci)
        ims.append(bg.resize((180, 320)))
    g = Image.new("RGB", (180 * len(ims), 320))
    for i, im in enumerate(ims): g.paste(im, (i * 180, 0))
    g.save(f"rev/p_{key}.png")
