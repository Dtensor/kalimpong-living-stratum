#!/usr/bin/env python3.11
"""Bake real Kalimpong elevation into a base64 PNG for index.html.

Pulls AWS terrarium terrain tiles (SRTM-derived, public, no key) for the
22x18 km canonical frame centered on Kalimpong bazaar, resamples to a
256x256 grid, encodes meters into PNG R/G (h = R*256+G), prints stats.
"""
import base64
import io
import math
import sys
import urllib.request

from PIL import Image

LAT0, LON0 = 27.0594, 88.4695          # bazaar ridge anchor
HALF_X_KM, HALF_Z_KM = 11.0, 9.0       # canonical frame half-extents
Z = 12                                  # tile zoom (~34 m/px here)
GRID = 256

km_per_deg_lat = 110.9
km_per_deg_lon = 111.32 * math.cos(math.radians(LAT0))
dlat = HALF_Z_KM / km_per_deg_lat
dlon = HALF_X_KM / km_per_deg_lon
lat_min, lat_max = LAT0 - dlat, LAT0 + dlat
lon_min, lon_max = LON0 - dlon, LON0 + dlon

def tile_xy(lat, lon, z):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    r = math.radians(lat)
    y = (1.0 - math.log(math.tan(r) + 1/math.cos(r)) / math.pi) / 2.0 * n
    return x, y

x0f, y1f = tile_xy(lat_min, lon_min, Z)   # note: y grows southward
x1f, y0f = tile_xy(lat_max, lon_max, Z)
tx0, tx1 = int(x0f), int(x1f)
ty0, ty1 = int(y0f), int(y1f)

mosaic = Image.new('RGB', ((tx1-tx0+1)*256, (ty1-ty0+1)*256))
for tx in range(tx0, tx1+1):
    for ty in range(ty0, ty1+1):
        url = f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{tx}/{ty}.png'
        req = urllib.request.Request(url, headers={'User-Agent': 'living-stratum-dem/1.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            tile = Image.open(io.BytesIO(r.read())).convert('RGB')
        mosaic.paste(tile, ((tx-tx0)*256, (ty-ty0)*256))
        print(f'tile {Z}/{tx}/{ty} ok', file=sys.stderr)

# crop mosaic to exact bbox (pixel coords within mosaic)
px0 = (x0f - tx0) * 256; px1 = (x1f - tx0) * 256
py0 = (y0f - ty0) * 256; py1 = (y1f - ty0) * 256
crop = mosaic.crop((int(px0), int(py0), int(math.ceil(px1)), int(math.ceil(py1))))
crop = crop.resize((GRID, GRID), Image.BILINEAR)

# decode terrarium -> meters, re-encode R=hi G=lo (clamped 0..65535)
out = Image.new('RGB', (GRID, GRID))
src, dst = crop.load(), out.load()
hmin, hmax = 1e9, -1e9
for j in range(GRID):
    for i in range(GRID):
        r, g, b = src[i, j]
        h = (r * 256 + g + b / 256.0) - 32768.0
        h = max(0.0, min(65535.0, h))
        hmin, hmax = min(hmin, h), max(hmax, h)
        e = int(round(h))
        # north-up flip: row 0 of PNG = north edge; shader v=0 = south (z=-9)
        dst[i, GRID - 1 - j] = (e >> 8, e & 255, 0)

buf = io.BytesIO()
out.save(buf, format='PNG', optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
with open('dem.b64', 'w') as f:
    f.write(b64)
print(f'bbox lon [{lon_min:.4f},{lon_max:.4f}] lat [{lat_min:.4f},{lat_max:.4f}]')
print(f'elevation range {hmin:.0f}..{hmax:.0f} m, png {len(buf.getvalue())//1024} KB, b64 {len(b64)//1024} KB')
