# FDM Models

A running log of parametric, support-free 3D printable FDM models generated with [build123d](https://github.com/gumyr/build123d) (sized for a Bambu Lab H2D).

Each model lives in `models/<slug>/` with its parametric Python source (`.py`), printable mesh (`.stl`), CAD solid (`.step`), preview render (`_preview.png`), and a model card (`README.md`).

## Model Log

| Date | Model | Preview | Dimensions (W × D × H) | Supports | Files |
| --- | --- | --- | --- | --- | --- |
| 2026-12-19 | [Desktop Organizer](models/desktop-organizer/) | <img src="models/desktop-organizer/desktop-organizer_preview.png" width="160" alt="Desktop Organizer preview" /> | 194 × 118 × 108 mm | None (0%) | [STL](models/desktop-organizer/desktop-organizer.stl) · [STEP](models/desktop-organizer/desktop-organizer.step) · [build123d](models/desktop-organizer/desktop-organizer.py) |

## Repository Structure

```text
fdm-models/
├── README.md                  # Running catalog / model log
├── .gitignore                 # Excludes raw .gcode / .gcode.3mf files
└── models/
    └── <model-slug>/
        ├── README.md          # Model details, dimensions, print settings
        ├── <model-slug>.py    # Parametric build123d source
        ├── <model-slug>.stl   # Ready-to-slice mesh (flat bottom at Z=0)
        ├── <model-slug>.step  # Editable CAD solid
        └── <model-slug>_preview.png
```

## Conventions

- **Print orientation:** Models are exported ready to print with their flattest face at `Z = 0`.
- **Support-free by design:** Overhangs are kept at or below 45° so parts print cleanly with slicer supports disabled.
- **No raw G-code:** Machine-specific `.gcode` and `.gcode.3mf` files are excluded via `.gitignore`; slice from the `.stl` or `.step` for your printer and filament.
