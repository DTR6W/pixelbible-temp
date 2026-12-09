# usage: revgrid.sh OUTNAME key1 key2 ...
out=$1; shift
for k in "$@"; do python3 review.py $k; done
python3 - "$out" "$@" <<'P'
import sys
from PIL import Image
out, ks = sys.argv[1], sys.argv[2:]
for n in range(0, len(ks), 4):
    ims = [Image.open(f'rev/{k}.png') for k in ks[n:n+4]]
    g = Image.new('RGB', (max(i.width for i in ims), sum(i.height for i in ims))); y = 0
    for i in ims: g.paste(i, (0, y)); y += i.height
    g.save(f'rev/{out}_{n//4}.png')
P
