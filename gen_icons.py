#!/usr/bin/env python3
"""Generate Minecraft-creeper PWA icons (PNG, stdlib only)."""
import zlib, struct

def write_png(path, grid, scale):
    h = len(grid) * scale
    w = len(grid[0]) * scale
    raw = bytearray()
    for row in grid:
        for _ in range(scale):
            raw.append(0)  # filter type 0 per scanline
            for (r, g, b, a) in row:
                raw += bytes((r, g, b, a)) * scale
    def chunk(typ, data):
        return (struct.pack(">I", len(data)) + typ + data +
                struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff))
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 9)
    with open(path, "wb") as f:
        f.write(sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b""))

# colors
G1 = (95, 160, 82, 255)   # creeper green
G2 = (77, 132, 67, 255)   # darker green patch
G3 = (110, 178, 96, 255)  # lighter green patch
DK = (26, 38, 22, 255)    # face dark

N = 16
# checker-ish green texture base (deterministic pattern)
patt = [
    "1121121121121121",
    "1211211223112112",
    "2112113112131121",
    "1131121121121131",
    "1211231121121211",
    "1121121131121121",
    "2112112112112112",
    "1121131121121121",
    "1211211213112112",
    "1131121121121131",
    "1121121121131121",
    "2112112112112112",
    "1121131121121121",
    "1211211221121211",
    "1121121121121131",
    "1121121121121121",
]
cmap = {"1": G1, "2": G2, "3": G3}
grid = [[cmap[patt[y][x]] for x in range(N)] for y in range(N)]

# classic creeper face (8x8) placed at offset (4,4)
face = [
    "........",
    ".XX..XX.",
    ".XX..XX.",
    "...XX...",
    "..XXXX..",
    "..X..X..",
    "........",
    "........",
]
ox, oy = 4, 4
for fy, frow in enumerate(face):
    for fx, ch in enumerate(frow):
        if ch == "X":
            grid[oy + fy][ox + fx] = DK

write_png("icon-512.png", grid, 32)  # 512x512
write_png("icon-192.png", grid, 12)  # 192x192
write_png("favicon-32.png", grid, 2) # 32x32
print("icons written")
