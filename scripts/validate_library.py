#!/usr/bin/env python3
from pathlib import Path
from xml.etree import ElementTree as ET
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
REQ={'manufacturer','model','name','units','tool_position','overall_length_mm','overall_width_mm','trace_method','estimated_accuracy_mm','contributor','source_license'}
MM=re.compile(r'^\s*([0-9]+(?:\.[0-9]+)?)mm\s*$',re.I)
errors=[]; count=0
for maker in sorted((ROOT/'brands').iterdir()):
    if not maker.is_dir() or maker.name.startswith('_'): continue
    for entry in sorted(maker.iterdir()):
        if not entry.is_dir(): continue
        count+=1; mp=entry/'metadata.json'; sp=entry/'outline.svg'
        if not mp.exists() or not sp.exists(): errors.append(f'{entry.relative_to(ROOT)}: missing metadata.json or outline.svg'); continue
        try: m=json.loads(mp.read_text())
        except Exception as e: errors.append(f'{mp.relative_to(ROOT)}: invalid JSON: {e}'); continue
        missing=REQ-set(m)
        if missing: errors.append(f'{mp.relative_to(ROOT)}: missing {sorted(missing)}')
        if m.get('units')!='mm': errors.append(f'{mp.relative_to(ROOT)}: units must be mm')
        if m.get('source_license')!='CC0-1.0': errors.append(f'{mp.relative_to(ROOT)}: source_license must be CC0-1.0')
        try: r=ET.parse(sp).getroot()
        except Exception as e: errors.append(f'{sp.relative_to(ROOT)}: invalid SVG: {e}'); continue
        wm=MM.match(r.get('width','')); hm=MM.match(r.get('height','')); vb=r.get('viewBox','').split()
        if not wm or not hm: errors.append(f'{sp.relative_to(ROOT)}: width and height must use mm')
        if len(vb)!=4: errors.append(f'{sp.relative_to(ROOT)}: viewBox must contain four numbers')
        elif wm and hm:
            try:
                if abs(float(wm.group(1))-float(vb[2]))>.01 or abs(float(hm.group(1))-float(vb[3]))>.01:
                    errors.append(f'{sp.relative_to(ROOT)}: viewBox dimensions must match width and height')
            except ValueError: errors.append(f'{sp.relative_to(ROOT)}: invalid viewBox')
if count==0: errors.append('No tool entries found')
if errors:
    print('Validation failed:'); [print(' - '+e) for e in errors]; sys.exit(1)
print(f'Validated {count} tool entr{"y" if count==1 else "ies"}.')
