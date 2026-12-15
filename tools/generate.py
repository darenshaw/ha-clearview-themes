"""Rebuild themes/clearview-themes.yaml from the shared palette and check
WCAG contrast. Run from the repository root: python3 tools/generate.py"""

import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "palette", ROOT / "tools" / "palette.py"
)
palette = importlib.util.module_from_spec(spec)
sys.modules["palette"] = palette
spec.loader.exec_module(palette)

themes, problems = palette.preset_themes()
if problems:
    print("\n".join(problems))
    sys.exit(1)
header = (ROOT / "tools" / "header.txt").read_text()
(ROOT / "themes" / "clearview-themes.yaml").write_text(palette.to_yaml(themes, header))
print(f"ALL CONTRAST CHECKS PASS ({len(themes)} themes)")
