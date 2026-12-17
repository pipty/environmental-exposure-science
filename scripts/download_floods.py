#!/usr/bin/env python3
"""Download and verify the exact DFO v0.9.0 input."""
from pathlib import Path
from urllib.request import urlopen
import hashlib
url='https://zenodo.org/records/19288171/files/Global_Flood_Records.gpkg?download=1'
target=Path(__file__).resolve().parents[1]/'data/raw/Global_Flood_Records.gpkg'
target.parent.mkdir(parents=True,exist_ok=True)
with urlopen(url, timeout=180) as response: data=response.read()
if hashlib.md5(data).hexdigest() != '96d8ae15108b4314c8238954fd90f2cc': raise SystemExit('Checksum mismatch; file not saved')
target.write_bytes(data)
print('Verified:',target)
