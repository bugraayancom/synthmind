"""Capture seven Streamlit screenshots at 1440×1100 @2x and downscale 50%.

This script needs Playwright. Install with::

    pip install playwright
    playwright install chromium

Run with the Streamlit app already running on localhost:

    streamlit run app/streamlit_app.py &
    python scripts/capture_screenshots.py
    pkill -f "streamlit run"

Outputs land in ``assets/screenshots/`` as compressed PNGs.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Tuple

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "screenshots"
ASSETS.mkdir(parents=True, exist_ok=True)

PAGES: list[Tuple[str, str]] = [
    ("home", "http://localhost:8520/"),
    ("cohort", "http://localhost:8520/Cohort_Builder"),
    ("therapy", "http://localhost:8520/Therapy_Simulator"),
    ("rct", "http://localhost:8520/RCT_Engine"),
    ("cases", "http://localhost:8520/Case_Studies"),
    ("about", "http://localhost:8520/About"),
    ("hero", "http://localhost:8520/"),  # captured with smaller viewport
]


def main() -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright not installed. Run: pip install playwright && playwright install chromium")
        sys.exit(1)

    try:
        from PIL import Image
    except ImportError:
        print("Pillow not installed. Run: pip install pillow")
        sys.exit(1)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for name, url in PAGES:
            viewport = {"width": 1440, "height": 1100}
            if name == "hero":
                viewport = {"width": 1440, "height": 600}
            ctx = browser.new_context(viewport=viewport, device_scale_factor=2)
            page = ctx.new_page()
            page.goto(url, wait_until="networkidle", timeout=60_000)
            page.wait_for_timeout(2_500)
            raw = ASSETS / f"{name}_raw.png"
            page.screenshot(path=str(raw), full_page=False)
            ctx.close()
            with Image.open(raw) as img:
                w, h = img.size
                img.thumbnail((w // 2, h // 2), Image.LANCZOS)
                img.save(ASSETS / f"{name}.png", optimize=True)
            raw.unlink(missing_ok=True)
            print(f"saved {name}.png")
        browser.close()


if __name__ == "__main__":
    main()
