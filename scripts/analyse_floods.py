#!/usr/bin/env python3
"""Reproduce Australian DFO event summaries and an event-boundary map."""
from pathlib import Path
import csv, hashlib, sqlite3, struct, sys
from collections import Counter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'data/raw/Global_Flood_Records.gpkg'
expected = '96d8ae15108b4314c8238954fd90f2cc'
if hashlib.md5(source.read_bytes()).hexdigest() != expected:
    raise SystemExit('Input differs from the documented DFO v0.9.0 GeoPackage')
conn = sqlite3.connect(f'file:{source.resolve()}?mode=ro', uri=True)
rows = conn.execute("SELECT ReportNumber, Country, BeginDate, EndDate, MainCause, Severity, geom FROM combined_floods WHERE Country LIKE '%Australia%' ORDER BY BeginDate, ReportNumber").fetchall()
assert len(rows) == 152
out = ROOT / 'data/processed/australia_events.csv'
with out.open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f); writer.writerow(['report_number','country','begin_date','end_date','main_cause','severity']); writer.writerows(r[:6] for r in rows)
counts = Counter(r[2][:4] for r in rows if r[2] and len(r[2]) >= 4)
years = list(range(1985, 2024)); vals = [counts[str(y)] for y in years]
plt.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
fig, ax = plt.subplots(figsize=(10,3.7),layout='constrained');fig.patch.set_facecolor('#fffdf8');ax.set_facecolor('#fffdf8')
ax.bar(years, vals, color='#188579', width=.8);ax.set(xlabel='Event start year', ylabel='Number of catalogue records', title='Australian DFO event records by start year, 1985–2023');ax.grid(axis='y', alpha=.18);ax.set_axisbelow(True)
fig.savefig(ROOT/'figures/australia_flood_counts.svg',metadata={'Date':None});plt.close(fig)
# GeoPackage header, then OGC WKB (little or big endian). MultiPolygon geometry.
def read_wkb(buf, offset):
    order = '<' if buf[offset] == 1 else '>'; typ = struct.unpack_from(order+'I',buf,offset+1)[0]; offset += 5
    if typ == 3:
        nr, = struct.unpack_from(order+'I',buf,offset);offset += 4;rings=[]
        for _ in range(nr):
            n, = struct.unpack_from(order+'I',buf,offset);offset+=4; coords=[]
            for _ in range(n):
                coords.append(struct.unpack_from(order+'dd',buf,offset));offset+=16
            rings.append(coords)
        return [rings], offset
    if typ == 6:
        n,=struct.unpack_from(order+'I',buf,offset);offset+=4;polys=[]
        for _ in range(n):
            p,offset=read_wkb(buf,offset);polys.extend(p)
        return polys,offset
    raise ValueError(f'Unexpected WKB geometry type {typ}')
def geometry(blob):
    flags=blob[3]; env=(flags>>1)&7; sizes={0:0,1:32,2:48,3:48,4:64}
    return read_wkb(blob,8+sizes[env])[0]
event=next(r for r in rows if r[0]=='5494')
polys=geometry(event[6]);fig,ax=plt.subplots(figsize=(6.6,5),layout='constrained');fig.patch.set_facecolor('#fffdf8');ax.set_facecolor('#f3f7f4')
for p in polys:
    if p: ax.add_patch(Polygon(p[0],closed=True,facecolor='#15998a',edgecolor='#0c524c',alpha=.7))
ax.autoscale_view();ax.set_aspect('equal',adjustable='box');ax.set(xlabel='Longitude (degrees)',ylabel='Latitude (degrees)',title='DFO event 5494: north Queensland, December 2023');ax.grid(alpha=.2)
fig.savefig(ROOT/'figures/dfo_5494.svg',metadata={'Date':None});plt.close(fig)
print(f'{len(rows)} event records; {len(polys)} event 5494 polygons; {event[2]} to {event[3]}')
