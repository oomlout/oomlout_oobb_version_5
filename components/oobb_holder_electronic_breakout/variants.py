"""Expand holder declarations in an OOMP working.yaml record."""
import copy

from .geometry import normalize_kwargs
from .layouts import LAYOUTS, plan

FAMILIES = {'mounting_plate_default': ('Standard', '3dpr'),
            'mounting_plate_oobb': ('Wire-holder', 'working_oobb')}
GEOMETRY_KEYS = ('board_size', 'breakout_pcb_width', 'breakout_pcb_height',
                 'mounting_holes', 'mounting_hole_radius_name', 'mounting_hole_radius_names',
                 'mounting_hole_details', 'mounting_lift')


def details_for(record):
    """Expand declared families once; undefined/empty patterns schedule no holder.

    A board with holes and no family declaration gets standard plates. Existing
    wire-holder declarations are retained; research promotion does not add them.
    """
    details = copy.deepcopy(record.get('oobb_details', []))
    if isinstance(details, dict):
        details = [details]
    details = [d for d in details if isinstance(d, dict)] if isinstance(details, list) else []
    other = [d for d in details if d.get('oobb_name') not in FAMILIES]
    seeds = {}
    for d in details:
        family = d.get('oobb_name')
        if family in FAMILIES and (family not in seeds or d.get('mounting_layout', 'full_wrap') == 'full_wrap'):
            seeds[family] = d
    if not seeds and record.get('mounting_holes'):
        seeds['mounting_plate_default'] = dict(oobb_name='mounting_plate_default')
    for family, seed in seeds.items():
        params = copy.deepcopy(seed)
        for key in GEOMETRY_KEYS:
            if key in record:
                params[key] = copy.deepcopy(record[key])
        if not params.get('mounting_holes') or record.get('mounting_geometry_ready') is False:
            continue
        params = normalize_kwargs(params)
        if not all(params.get(k, 0) > 0 for k in ('breakout_pcb_width', 'breakout_pcb_height')):
            raise ValueError('Mounting plates need positive PCB width and height')
        for layout in LAYOUTS:
            item = dict(copy.deepcopy(params), oobb_name=family, mounting_layout=layout)
            stem = FAMILIES[family][1]
            if layout != 'full_wrap':
                stem += '_' + layout
            # Keep the canonical working.yaml / thing.yaml for the standard full wrap.
            item.pop('scad_output', None)
            if stem != '3dpr':
                item['scad_output'] = stem
            plan(**dict(item, wire_adapter=family == 'mounting_plate_oobb'))
            other.append(item)
    return other
