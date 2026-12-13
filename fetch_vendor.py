#!/usr/bin/env python3
"""Download local vendor/ assets matching the versions declared in index.html."""

from pathlib import Path
import re
import shutil
import urllib.request

CDN = "https://cdn.jsdelivr.net/npm/"
ROOT = Path(__file__).resolve().parent
VENDOR = ROOT / "vendor"
PYODIDE_EXTRAS = (
    "pyodide.asm.mjs",
    "pyodide.asm.wasm",
    "pyodide-lock.json",
    "python_stdlib.zip",
)


def download(cdn_path: str) -> Path:
    local_rel = re.sub(r"@[^/]+", "", cdn_path)
    dest = VENDOR / local_rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(CDN + cdn_path, dest)
    print(f"{dest.stat().st_size:>10}  vendor/{local_rel}")
    return dest


def main() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    paths = list(dict.fromkeys(re.findall(r'"([A-Za-z0-9._-]+@[^/"]+/[^"]+)"', html)))
    if not paths:
        raise SystemExit("No CDN asset paths found in index.html")

    for p in list(paths):
        if p.startswith("pyodide@") and p.endswith("/pyodide.mjs"):
            pkg_dir = p.rsplit("/", 1)[0]
            paths.extend(f"{pkg_dir}/{name}" for name in PYODIDE_EXTRAS)

    if VENDOR.exists():
        shutil.rmtree(VENDOR)

    for p in paths:
        dest = download(p)
        if p.endswith(".css"):
            css = dest.read_text(encoding="utf-8", errors="ignore")
            css_dir = p.rsplit("/", 1)[0]
            for ref in sorted(set(re.findall(r'url\(["\']?([^"\')]+)["\']?\)', css))):
                if not ref.startswith(("data:", "http://", "https://")):
                    download(f"{css_dir}/{ref}")


if __name__ == "__main__":
    main()
