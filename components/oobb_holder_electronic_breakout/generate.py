"""Generate editable OpenSCAD from external OOMP breakout records."""
import argparse
from pathlib import Path
import tempfile

import oobb
import opsc
import yaml

from .variants import FAMILIES, details_for


def generate(source, destination, *, only_family=None):
    source, destination = Path(source), Path(destination)
    if source.is_file():
        records = [source]
    elif (source/"working.yaml").is_file():
        records = [source/"working.yaml"]
    else:
        records = sorted(source.glob("*/working.yaml"))
    if not records:
        raise ValueError(f"No part records found in {source}")
    written = []
    for file in records:
        record = yaml.load(file.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        for details in details_for(record):
            family = details.get("oobb_name")
            if family not in FAMILIES or (only_family and family != only_family):
                continue
            settings = dict(record.get("kwargs") or {})
            settings.update(details)
            settings["wire_adapter"] = family == "mounting_plate_oobb"
            settings["shape"] = "oobb_holder_electronic_breakout"
            stem = details.get("scad_output") or FAMILIES[family][1]
            out = destination/file.parent.name/(stem+".scad")
            out.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
                candidate = Path(tmp)/out.name
                opsc.opsc_make_object(str(candidate), oobb.oe(**settings), mode="3dpr", save_type="none")
                candidate.replace(out)
            written.append(out)
    return written


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, help="One working.yaml, a record directory, or a parts directory")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(f"Wrote {len(generate(args.records, args.output))} SCAD files")
