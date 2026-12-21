# Indexed printed pieces

Keep the whole design, its OOMP identity and its complete print layout together. Each independently printed physical copy gets a stable child folder. A twin tilt has twelve folders even though two of its housings share a mesh. A two-colour inlay that prints as one object gets one folder. Exclude reference objects and purchased hardware. A one-piece plate can use its production pair directly and needs no assembly book.

## Publish from an OOBB checkout

1. Take the physical instances from the same populate data used for the combined print layout and selectable 3MF objects. Store the list under `oobb_details.printed_pieces` through `working_oomp.py`. Assign a positive integer to each instance once. Keep it through changes in plate, assembly order, name and geometry. Add new indexes above the last published number. Never silently reuse or renumber an old index.
2. Export each standalone print-oriented role at Z=0 as self-contained `3dpr_<role>.scad` and `3dpr_<role>.stl` beside the production pair. Use a shared source stem for identical copies with distinct role keys. A single-piece design may specify `source="3dpr"`. Do not infer identities by sorting disconnected STL shells.
3. Use the current [project_base publisher](https://github.com/oomlout/project_base/blob/main/working_printed_pieces.py) with `oomp_labels.py`, `bip_39_wordlist.txt` and `components/render_printed_pieces.py` in the target. The template runs the stage after SCAD with STL export enabled. In a custom action call `publish(folder, specs, **kwargs)` once after mesh generation and pass the returned rows to README and book generation. Install PyYAML and Blender with STL import and Cycles. Set `BLENDER_EXE` if needed. Use `python action_make_all.py` from the checkout root. To refresh just the child files on existing exports run `python working_printed_pieces.py`.
4. Leave combined production files, printer projects and navigation at their existing locations. Each `parts/<id>/part_N/` contains `3dpr.scad`, `3dpr.stl`, `3dpr.png`, `README.md` and `piece.yaml`. Read `parts/<id>/pieces.json` for the ordered list. Children never become extra OOMP IDs, catalogue entries, plates or copies in the combined kit.

```python
def print_instances(**kwargs):
    slot = kwargs.get("slot", 2)
    pieces = []
    pieces.append(dict(index=1, role="left", name="Left frame",
                       source="3dpr_frame", slot=slot, plate=1, step=1))
    pieces.append(dict(index=2, role="right", name="Right frame",
                       source="3dpr_frame", slot=slot, plate=2, step=3))
    return pieces
```

## Links and assembly

Use six lowercase characters for MD5 alpha (`md5_6_alpha`) and four English words for BIP39 (`bip_39_4_word_underscore`). Use spaces for readable phrases and underscores in links. Call `oomp_labels.printed_codes(record)` with the full parent record. Keep raw `md5_6` and OOMP IDs unchanged. Append `_N` after the entire code for each physical copy. Keep shorter codes for lookup only. If a code matches multiple parts, check the full ID and link the unique four-word label or canonical part page.

Read the first four words from the original BIP39 record when available. If the original entropy is unavailable, use the first 44 bits of the full MD5. The legacy base36 stem alone cannot supply the new alpha code. Never pad it or invent a fourth word. The first housing of the 7 × 5 pan uses `oom.lt/a/8u5qtj_1`, `oom.lt/bip/tip_again_enable_trigger_1` and `oom.lt/md5/e28095_1`. Use `oom.lt/oomp/<short_code>_1` with the OOMP ID as fallback. Never hash the child path. Parent links keep their existing destinations. Print the underscore before the number. The redirect generator also accepts `8u5qtj1`, `tip_again_enable_trigger1`, `e280951` and the equivalent OOMP spelling. Only the separator before the index is optional. Existing codes take priority. If a joined spelling matches multiple pieces, use the printed `_N` form to disambiguate.

In **Parts**, link the thumbnail and name to the relative child folder. Include the plate, direct STL and SCAD and clickable alpha link. Repeat the code beside the assembly action where the piece enters. Feed `working_printed_pieces.book_part(row, project_url)` into the assembly inventory and use the child PNG for the thumbnail. Retain the indexed URL and direct folder in the CSV and manifest. Keep physical copies separate. Merge identical purchased hardware by its own ID. Draw the compact alpha link under the name on page 3 and on its first-use panel. Export the PDF annotations to the offline viewer, starting on page 1.

## Checks and deployment

- Count instances against the printable BOM and 3MF. Recompile the child SCAD by itself. Compare the mesh bounds, volume and print plane. Check readable PNGs, the two-digit indexes, unchanged identifiers after reordering, and the absence of stale or duplicate assignments.
- Verify the PDF and HTML carry the same links on the same pages and that the printed code is readable. Test the viewer at desktop and phone widths. Check both relative links and hosted links.
- From `web_hosting_redirect_oomp_version_5` run `python -m unittest -v` and `python check_printed_pieces.py <checkout>`. This tests both spellings of every listed link with a disposable Git fixture and local PHP. It cannot confirm live redirects.
- After publishing the child folders to GitHub, refresh the origin tracking ref. The redirect generator requires a complete child export on that ref and on-disk directory presence. Run its normal build and verification, deploy through the usual site workflow, then check each public alias and the parent separately. Report pending deployment explicitly.

The pan-and-tilt example uses `working_oomp_populate.printed_pieces` and `assembly_steps`. Run `python working_assembly.py` there to regenerate pieces, linked books and READMEs from existing CAD, then `python -m pytest -q tests`.
