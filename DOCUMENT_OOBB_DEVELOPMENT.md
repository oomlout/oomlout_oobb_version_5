# Recording OOBB development

Recording defaults to **off**. Set `document_oobb_development=True` in the design's populate options to opt in. Give the next build a short `development_note` explaining what changed and why. Make one small change at a time and run the SCAD stage after each change. A change that never reaches the exporter cannot be captured.

The shared [recorder](document_oobb_development.py) saves the previous file before replacement, then records each different generated `3dpr.scad`, even a one-byte change. The first snapshot is `history/3dpr/3dpr_1.scad`. Later numbers increase within the same full-ID folder. Rebuilding identical content adds nothing. CRLF and LF are treated as equivalent. Returning to an earlier design creates a new revision. Named piece exports and other modes are excluded.

## Generated files

Keep one `history/` under the full part ID. Archive only SCAD files in the three numbered directories. Use a common revision number N.

| Location under history | Contents |
| --- | --- |
| `3dpr/3dpr_N.scad` | Complete printable layout |
| `assembled/assembled_N.scad` | Assembled design including reference hardware |
| `exploded/exploded_N.scad` | Separated pieces and hardware |
| `development.json`, `DEVELOPMENT.md` | Source hashes, provenance, change notes and links |
| `make_animation.py` | Double-click launcher |
| `source_files/` | Editable style, scene code, views, encoder, optional story and motion assets, three generated Blender files |
| `stl/`, `png/`, `source_files/frames/` | Regenerable caches outside the archives |
| `development_3dpr.mp4`, `development_assembled.mp4`, `development_exploded.mp4` | Separate captioned H.264 films |

Vendor [the recorder](document_oobb_development.py) and the entire [development template](development) together. First capture copies missing helper files into history. Keep edited scene files when rebuilding. Update existing copies explicitly when adopting template improvements.

Wrap the canonical print export only. Write self-contained SCAD for each view with modules and dimensions embedded. Keep external hardware out of the print layout. Use one writer per part folder. Run the paired view stage on every design iteration, including quick SCAD builds. Make-all should finish with all three films when recording is enabled.

```python
from document_oobb_development import recording, save_views
import subprocess
import sys

enabled = kwargs.get("document_oobb_development", False)
note = kwargs.get("development_note", "")
with recording(folder, document_oobb_development=enabled, development_note=note):
    export_print_scad()
export_assembly_and_exploded_scad()
if enabled:
    save_views(folder, document_oobb_development=True, note=note)
    subprocess.run([sys.executable, str(folder / "history/make_animation.py"), "--build"], check=True)
```

`save_views` reads the current `assembly.scad` and `exploded.scad`. A change to either one alone creates another complete set with the same print layout. Use `save_assembly` with explicit `revision`, `source`, `origin` and `view` when adding historical views. Leave genuinely missing sources identified in the index until they can be recovered or reconstructed.

## Animation

The [launcher guide](development/source_files/README.md) covers dependencies and options. Use a single continuous Blender studio shot with a fixed perspective camera, a matte teal workbench and real STL geometry. Stage the previous revision at back left, the current revision front and centre and the next at back right. Let perspective make the rear models smaller. Slide the retiring model off the left edge and bring the new model in from the right. Leave the final design alone in front. Slide the caption and counter out of frame together. Once the text has gone, zoom in over one second and pause for a quarter second. Rotate the complete model exactly 360 degrees around the vertical axis without any overlays. Keep all pieces together during the turn, including the hardware in the exploded film. Keep earlier revisions still between slides.

Angle the camera across a rounded, white landscape A2 mat (594 × 420 mm). Use black 1 cm grid lines with heavier lines every 5 cm and no numbers. Omit millimetre ticks and the protractor. Always use the wordless black symbol with two cutouts. Leave out lettering, URLs and coloured fills. Place the symbol at the top of the grid. Use a narrow, even border. Frame the shot from above at a slight angle. Keep the mat free of all text and numerals. Keep the parts on the measuring grid. While visible, the captions and counter sit on the teal desk. Reserve yellow for the pencil. Preserve the actual print colours in the manufacturing files and archive stills. Match the mat grid to the model units. Keep one physical scale per film across all revisions and keep the models fully on the measuring grid. Pack the mat texture into the Blender file. Keep the artwork source and the original logo alongside the scene scripts. Keep all desk props out of the CAD and bills of materials.

Render all three archived views separately. Generate three separate movies in make-all and from the double-click launcher. Keep the print layout, assembled model and exploded view in their own films for the entire history. Match the revision numbers, timing, notes and slide paths across the three. Never substitute a different view for a missing one. Pin the revision counter at bottom left. Keep the slash and total stationary and fully opaque, changing only the current number when the models cross. Slide the title and note to the left together, with the next pair entering from the right above the counter. Check the transition from single to double digits. Check the still poses, the middle of a slide, caption legibility and the last frame before publishing. Review all three movies at playback size.

## Reconstructing an existing design

1. Inspect the Git history for the actual part and its recipes. Look for saved SCAD, build definitions, archived exports and source records. Preserve original bytes when available.
2. Replay known settings in a scratch directory. Keep each recovered revision self-contained, with the correct number and orientation of pieces. Compare dimensions, geometry and hashes to any retained outputs. Label replays **Reconstructed** and identify any inferred steps. Record the capture date without backdating it.
3. Import revisions oldest first via `snapshot(folder, source=path, document_oobb_development=True, origin="Reconstructed", note=description)`. Capture today's actual production file last. Keep known defects visible in notes and direct builders to the current file.
4. Run the same build twice. Confirm an unchanged rebuild produces no revision. Verify hashes and test the released meshes and editable printer projects independently of the historical record.

The recorder stores designs and engineering notes only. It does not commit, push or upload anything.

