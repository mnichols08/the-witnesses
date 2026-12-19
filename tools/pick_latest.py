"""Print the newest download of each sprite: 'x (2).webp' beats 'x (1).webp' beats 'x.webp'."""
import os
import re
import sys

folder = sys.argv[1]
best = {}
for f in os.listdir(folder):
    m = re.fullmatch(r"(sprite-[a-z-]+)(?: \((\d+)\))?\.webp", f)
    if m:
        n = int(m.group(2) or 0)
        if n >= best.get(m.group(1), (-1, ""))[0]:
            best[m.group(1)] = (n, f)
for _, f in sorted(best.values(), key=lambda v: v[1]):
    print(os.path.join(folder, f))
