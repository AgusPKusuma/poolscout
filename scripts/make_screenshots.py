"""Generate the README screenshots in docs/.

- screenshot-brief.png: headless-Chromium render of output/report.html
  (requires playwright:  pip install playwright && playwright install chromium)
- screenshot-terminal.png: the demo-mode terminal brief rendered with PIL.

Usage:  python scripts/make_screenshots.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"


def terminal_png() -> None:
    """Render the terminal brief to PNG.

    Rendering-only adaptations (the CLI output itself is unchanged):
    emoji status icons become ASCII tags, long memo lines are wrapped, and
    CJK characters fall back to a CJK font — headless environments rarely
    ship a monospace font with emoji/CJK coverage.
    """
    import textwrap

    from PIL import Image, ImageDraw, ImageFont

    out = subprocess.run([sys.executable, "-m", "poolscout", "--mode", "demo"],
                         capture_output=True, text=True, cwd=ROOT).stdout
    for emoji, tag in [("🟢", "[SCOUT]"), ("🟡", "[WATCH]"), ("🔴", "[AVOID]"),
                       ("✅", "[PASS]"), ("⚠️", "[FLAG]"), ("⛔", "[FAIL]"),
                       ("🔭", "")]:
        out = out.replace(emoji, tag)
    lines: list[str] = []
    for raw in out.splitlines()[:40]:
        lines.extend(textwrap.wrap(raw, 148) or [""])
    try:
        font = ImageFont.truetype("DejaVuSansMono.ttf", 17)
        cjk = ImageFont.truetype(
            "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc", 17)
    except OSError:
        font = ImageFont.load_default()
        cjk = font
    cell = font.getlength("M")

    def draw_line(draw, x, y, line):
        cx = x
        for ch in line:
            use = cjk if ord(ch) > 0x2E7F else font
            draw.text((cx, y), ch, fill=(212, 222, 218), font=use)
            cx += cell * (2 if ord(ch) > 0x2E7F else 1)
        return cx

    width = 0
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    for line in lines:
        w = sum(cell * (2 if ord(c) > 0x2E7F else 1) for c in line)
        width = max(width, w)
    img = Image.new("RGB", (int(width) + 32, len(lines) * 24 + 28), (12, 14, 17))
    draw = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        draw_line(draw, 16, 14 + i * 24, line)
    img.save(DOCS / "screenshot-terminal.png")
    print("wrote docs/screenshot-terminal.png")


def brief_png() -> None:
    from playwright.sync_api import sync_playwright

    html_path = (ROOT / "output" / "report.html").resolve()
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1000, "height": 1250})
        page.goto(html_path.as_uri())
        page.screenshot(path=str(DOCS / "screenshot-brief.png"))
        browser.close()
    print("wrote docs/screenshot-brief.png")


if __name__ == "__main__":
    DOCS.mkdir(exist_ok=True)
    terminal_png()
    try:
        brief_png()
    except Exception as exc:
        print(f"brief screenshot skipped ({exc}); install playwright to enable it")
