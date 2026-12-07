#!/usr/bin/env python3
"""Rebuild dist/<skill>.zip for every folder in skills/ (for uploading to Claude apps)."""
import pathlib, zipfile
root = pathlib.Path(__file__).parent
out = root / "dist"; out.mkdir(exist_ok=True)
for skill in sorted(p for p in (root / "skills").iterdir() if (p / "SKILL.md").exists()):
    z = out / f"{skill.name}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for file in sorted(skill.rglob("*")):
            if file.is_file():
                info = zipfile.ZipInfo(str(file.relative_to(skill.parent)), date_time=(2026, 1, 1, 0, 0, 0))
                f.writestr(info, file.read_bytes(), zipfile.ZIP_DEFLATED)
    print("built", z.relative_to(root))
