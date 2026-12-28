# The story clock (see clock.js). Works out where every land and part falls in real time.
import json
TITLE = [2, 8, 15, 22, 28]; APPS = [4, 5, 5, 4, 2]; HIT = 33; END = 36.75; CUTS = [7.35, 14.3, 21.35, 27.35, 32.25]
FPB = 60  # frames per bar
def counts(plan): return [len(l['apps']) for l in plan['lands']]
def shift(n, bar):  # real minus story, for a story bar that is outside the app stops
    return sum(n[k] - APPS[k] for k in range(len(n)) if bar >= TITLE[k] + 1 + APPS[k])
def sections(n):  # real frame ranges of the parts
    e = [0] + [round((c + shift(n, c)) * FPB) for c in CUTS] + [round((END + shift(n, END)) * FPB)]
    return list(zip(e, e[1:]))
def bars(n):  # the reference bar whose music each real bar plays; extra apps reprise the middle of their land's tune
    out = [0, 1]
    for k, c in enumerate(n):
        r = [TITLE[k] + 1 + i for i in range(APPS[k])]; mid = r[1:-1] or r[:1]
        body = r[:-1] + [mid[j % len(mid)] for j in range(c - APPS[k])] + r[-1:] if c >= APPS[k] else r[:max(0, c - 1)] + r[-1:]
        nxt = TITLE[k + 1] if k + 1 < len(n) else HIT
        out += [TITLE[k]] + body + list(range(TITLE[k] + 1 + APPS[k], nxt))
    return out + [33, 34, 35]
