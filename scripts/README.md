# Asset generation

The profile GIF assets are generated locally with Python and Pillow.

## Generate

From the repository root:

```powershell
python -m pip install -r requirements.txt
python scripts/generate_assets.py
```

The script recreates:

- `assets/hero/matrix-rain.gif`
- `assets/hero/identity.gif`
- `assets/hero/terminal.gif`
- `assets/identity/digital-avatar.gif`
- `assets/technology/technology-showcase.gif`
- `assets/separators/data-transfer.gif`

Use `python scripts/generate_assets.py --seed 39` to reproduce the Matrix layout. Change the constants or text arrays in `generate_assets.py` to adjust the visual system.

Font fallback checks Windows Consolas first, then Linux DejaVu Sans Mono, and then Pillow's built-in font.
