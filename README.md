# XUAN TIAN 3D — GitHub Starter

Target: **3D Donghua, high detail**, based on the supplied Xuan Tian age-21 reference.

## Important workflow

1. Put the original model at `models/xuan_tian_original.glb`.
2. Run `scripts/01_analyze_model.py` in Blender first.
3. Inspect `reports/model_analysis.txt` and the rendered preview.
4. Only after the mesh parts are identified should we create region-specific materials and geometry details.

**This starter does not pretend to automatically recognize skin, hair, robe, crown, or accessories.**
The supplied model was previously found to be a single combined mesh. A script cannot reliably separate semantic parts from one merged surface without segmentation or manual guidance. The analysis script therefore preserves the original and reports the mesh structure first.

## Run in Blender

Use Blender 4.x. From a terminal in the repository:

```bash
blender -b --python scripts/01_analyze_model.py
```

The script expects:
`models/xuan_tian_original.glb`

Outputs:
- `reports/model_analysis.txt`
- `output/xuan_tian_analysis_preview.png`
- `output/xuan_tian_analysis_copy.glb` (unchanged geometry/material copy)

## GitHub

Upload this folder to a repository named `XUAN-TIAN-3D`. Upload the original GLB into `models/`.
Do not commit huge intermediate renders unless needed. Keep the original file unchanged as a backup.

## Design lock

- Character: Xuan Tian, age 21
- Style: 3D Donghua
- Detail target: High
- Hair: long black hair, high topknot
- Eyes: violet
- Outfit: black, deep purple, indigo and silver
- Crown and ornaments: silver with violet gemstones
- No aura, magic circles, particles, or extra effects
