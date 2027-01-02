"""
Publish output files to docs/ folder for multi-version support.

Steps:
1. Create docs/patch_{version}/ directory
2. Copy HTML files from output/ with nav patching (patch selector + comparison link)
3. Generate data.js and changes.js, which the comparison page loads
4. Generate docs/patches.js (shared by all pages)
5. Generate docs/index.html (redirect to latest chart)
6. Generate docs/comparison.html
7. Write snapshots/
"""

import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

from output.comparison import generate_comparison
from pipeline.model import Model
from pipeline.neutral import Neutrals
from report.neutral import write_neutral_snapshot
from report.snapshots import write_snapshots

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
OUTPUT_PATH = PROJECT_ROOT / "output"
DOCS_PATH = PROJECT_ROOT / "docs"

# Files to copy from output/ to docs/patch_{version}/
PUBLISH_FILES = [
    "axioms_table.html",
    "items_table.html",
    "interactive_chart.html",
    "neutral_items.html",
]

# CSS added to pages with patch selector
PATCH_SELECT_CSS = """
.nav-right { margin-left: auto; display: flex; gap: 15px; align-items: center; }
#patchSelect {
    background: rgba(45, 52, 54, 0.8);
    color: #5dade2;
    border: 1px solid #555;
    padding: 8px 12px;
    border-radius: 5px;
    font-size: 0.95em;
    cursor: pointer;
}
#patchSelect:hover { background: rgba(93, 173, 226, 0.2); }
#patchSelect option { background: #2d3436; color: #eee; }
"""

# HTML injected into nav bar (right side)
NAV_RIGHT_HTML = """<div class="nav-right"><select id="patchSelect" autocomplete="off"></select><a href="../comparison.html">Comparison</a></div>"""

# JS injected before </body> to populate patch selector
PATCH_SELECT_JS = """
<script src="../patches.js"></script>
<script>
(function() {
    var sel = document.getElementById('patchSelect');
    if (!sel || typeof PATCHES_LIST === 'undefined') return;
    var currentPatch = document.body.getAttribute('data-patch');
    var page = location.pathname.split('/').pop() || 'interactive_chart.html';
    for (var i = PATCHES_LIST.length - 1; i >= 0; i--) {
        var opt = document.createElement('option');
        opt.value = PATCHES_LIST[i];
        opt.textContent = 'Patch ' + PATCHES_LIST[i];
        if (PATCHES_LIST[i] === currentPatch) opt.selected = true;
        sel.appendChild(opt);
    }
    sel.addEventListener('change', function() {
        // Old patches have no page of neutral items.
        if (page === 'neutral_items.html' && PATCHES_NEUTRAL.indexOf(this.value) < 0) page = 'items_table.html';
        location.href = '../patch_' + this.value + '/' + page;
    });
})();
</script>"""


def patch_nav(html: str, patch: str) -> str:
    """Inject patch selector dropdown and comparison link into nav bar."""
    import re

    # Insert nav-right before closing </div> of nav
    html = re.sub(
        r'(<div class="nav">)(.*?)(</div>)',
        r"\1\2" + NAV_RIGHT_HTML + r"\3",
        html,
        count=1,
        flags=re.DOTALL,
    )

    # Add patch-select CSS to existing <style> block
    html = html.replace("</style>", PATCH_SELECT_CSS + "</style>", 1)

    # Add data-patch attribute to <body>
    html = html.replace("<body>", f'<body data-patch="{patch}">', 1)

    # Add patches.js and patch-select JS before </body>
    html = html.replace("</body>", PATCH_SELECT_JS + "\n</body>", 1)

    return html


def generate_data_js(patch: str) -> str:
    """Generate data.js content from effective_costs.json."""
    costs_path = OUTPUT_PATH / "effective_costs.json"
    with open(costs_path, "r", encoding="utf-8") as f:
        costs = json.load(f)

    items = []
    for item in costs:
        items.append(
            {
                "id": item["id"],
                "name": item["name"],
                "real_cost": item["real_cost"],
                "effective_cost": item["effective_cost"],
                "difference_pct": item["difference_pct"],
                "part_without_price": item["ability_not_evaluated"],
            }
        )

    data = {
        "patch": patch,
        "items": items,
    }

    return f"// Patch {patch} effective costs data\nvar PATCH_DATA = {json.dumps(data, indent=2, ensure_ascii=False)};\n"


def load_patches_data() -> dict[str, Any]:
    """Load existing patches data or return default."""
    patches_path = DOCS_PATH / "patches.json"
    if patches_path.is_file():
        with open(patches_path, "r", encoding="utf-8") as f:
            result: dict[str, Any] = json.load(f)
            return result
    return {"latest": "", "patches": []}


def save_patches_data(data: dict):
    """Save patches.json and generate patches.js."""
    # Save JSON (machine-readable)
    patches_path = DOCS_PATH / "patches.json"
    with open(patches_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    # Generate JS (loaded by all HTML pages via <script src>)
    patches_js_path = DOCS_PATH / "patches.js"
    patches_list = json.dumps(data["patches"])
    latest = json.dumps(data["latest"])
    with open(patches_js_path, "w", encoding="utf-8") as f:
        f.write("// Auto-generated by publish.py\n")
        f.write(f"var PATCHES_LIST = {patches_list};\n")
        f.write(f"var PATCHES_LATEST = {latest};\n")
        f.write(f"var PATCHES_NEUTRAL = {json.dumps(data['neutral'])};\n")
        f.write(f"var PATCHES_REPORTS = {json.dumps(data['reports'])};\n")


def generate_index_html() -> str:
    """Generate index.html that redirects to latest patch chart."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Dota 2 Item Analysis</title>
<script src="patches.js"></script>
<script>
location.replace('patch_' + PATCHES_LATEST + '/interactive_chart.html');
</script>
</head>
<body style="background:#1a1a2e;color:#eee;font-family:sans-serif;padding:40px;">
<p>Redirecting to latest patch...</p>
</body>
</html>"""


def publish(model: Model, neutrals: Neutrals) -> None:
    patch = model.window.current.patch
    patch_dir = DOCS_PATH / f"patch_{patch}"
    patch_dir.mkdir(parents=True, exist_ok=True)
    logger.info("Output directory: docs/patch_%s/", patch)

    # Copy and patch HTML files
    for filename in PUBLISH_FILES:
        src = OUTPUT_PATH / filename
        dst = patch_dir / filename
        if not src.is_file():
            logger.warning("  WARNING: %s not found in output/, skipping", filename)
            continue
        with open(src, "r", encoding="utf-8") as f:
            html = f.read()
        html = patch_nav(html, patch)
        with open(dst, "w", encoding="utf-8") as f:
            f.write(html)
        logger.info("  Copied: %s", filename)

    # Generate data.js
    data_js = generate_data_js(patch)
    data_js_path = patch_dir / "data.js"
    with open(data_js_path, "w", encoding="utf-8") as f:
        f.write(data_js)
    changes = json.loads((OUTPUT_PATH / "changes.json").read_text("utf-8"))
    text = json.dumps(changes, indent=1, ensure_ascii=False)
    (patch_dir / "changes.js").write_text(f"var PATCH_CHANGES = {text};\n", encoding="utf-8")
    logger.info("  Generated: data.js, changes.js")

    # Update patches.json + patches.js
    patches_data = load_patches_data()
    if patch not in patches_data["patches"]:
        patches_data["patches"].append(patch)
    patches_data["latest"] = patch
    # The report of a pair stays on the site after the window moves.
    patches_data.setdefault("reports", {})[patch] = changes["previous"]
    with_neutral = patches_data.setdefault("neutral", [])
    if patch not in with_neutral:
        with_neutral.append(patch)
    save_patches_data(patches_data)
    logger.info("  Updated: patches.js (patches: %s)", patches_data["patches"])

    # Generate index.html (redirect to latest)
    index_html = generate_index_html()
    index_path = DOCS_PATH / "index.html"
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(index_html)
    logger.info("  Generated: index.html (redirect to patch_%s/interactive_chart.html)", patch)

    # Generate comparison.html
    (DOCS_PATH / "comparison.html").write_text(generate_comparison(), encoding="utf-8")
    logger.info("  Generated: comparison.html")

    # Costs of both patches, to see what an edit moved
    write_snapshots(model, PROJECT_ROOT / "snapshots")
    write_neutral_snapshot(neutrals, PROJECT_ROOT / "snapshots" / "neutral")
    logger.info("  Generated: snapshots/")

    logger.info("\nDone! Published patch %s to docs/", patch)
    logger.info("View: cd docs && python -m http.server 8080")
