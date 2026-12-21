"""Genera og.jpg (1200x630) a partir de tools/og.html.

Ús:  CHROME=/opt/pw-browsers/chromium python3 tools/og_build.py
"""
import os
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent

with sync_playwright() as p:
    kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    browser = p.chromium.launch(**kw)
    page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    page.goto((ROOT / "tools" / "og.html").as_uri(), wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.screenshot(path=str(ROOT / "og.jpg"), type="jpeg", quality=90)
    browser.close()
print("og.jpg generat")
