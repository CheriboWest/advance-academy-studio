"""Self-check for the timeline logic in render.py: python3 tools/test_render.py"""
from render import tighten, mapper

segs = tighten([[0, 10]], [(2, 3), (5, 5.2)], max_pause=0.3, pad=0.1)
assert segs == [[0, 2.1], [2.9, 10]], segs          # long pause trimmed, short one kept
m = mapper(segs)
assert m(1) == 1 and abs(m(3) - 2.2) < 1e-9         # times after a cut shift left
assert abs(m(2.5) - 2.1) < 1e-9                     # time inside a cut snaps to next kept edge
assert m(20) == sum(b - a for a, b in segs)         # past the end clamps to total
assert tighten([[0, 10]], [(8, 10.5)], 0.3, 0.1) == [[0, 10]]  # closing silence (ending tail) is kept
print("ok")
