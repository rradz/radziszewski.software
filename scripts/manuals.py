#!/usr/bin/env python3
"""Bring each app's manual into the site: the slides from ../apps/<App>/AppStore/walkthrough, as WebP in
public/apps/<slug>/, and their words in src/data/manuals.json (the alt text of each slide).

Run it after a walkthrough's build.py has rendered its slides:  python3 scripts/manuals.py
The file name carries a hash of the picture, so a changed slide gets a new address.
"""
import hashlib, html, importlib.util, json, pathlib, re
from PIL import Image

SITE = pathlib.Path(__file__).resolve().parent.parent
APPS = SITE.parent / "apps"
MANUALS = {"watch-setter": "WatchSetter", "string-setter": "StringSetter", "adding-calculator": "AddingCalculator",
           "bare-page": "BarePage", "timer-rack": "TimerRack"}


def words(fragment):
    """The text of a piece of a slide's HTML, on one line."""
    text = re.sub(r"<br\s*/?>|</(div|b|span|p|h1)>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text))).strip()


def alt(page):
    """Section, headline and text of a slide, then its small things if it lists any."""
    parts = []
    for pattern in [r"<div class='kicker'>(.*?)</div>", r"<h1[^>]*>(.*?)</h1>", r"<p class='sub'>(.*?)</p>"]:
        found = re.search(pattern, page, re.S)
        if found:
            parts.append(words(found.group(1)))
    parts += [words(t) for t in re.findall(r"<div class='touch'>.*?</div><div>(.*?)</div></div>", page, re.S)]
    section, rest = parts[0], [p if p[-1] in ".?!" else p + "." for p in parts[1:]]
    return f"{section}: {' '.join(rest)}"


def main():
    data = {}
    for slug, app in MANUALS.items():
        folder = APPS / app / "AppStore" / "walkthrough"
        spec = importlib.util.spec_from_file_location(f"walkthrough_{slug.replace('-', '_')}", folder / "build.py")
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        out = SITE / "public" / "apps" / slug
        for old in out.glob("manual-*.webp"):
            old.unlink()
        slides = []
        for n in sorted(build.SLIDES):
            picture = Image.open(folder / f"slide-{n}.png").convert("RGB")
            name = f"manual-{n:02d}-{hashlib.sha1(picture.tobytes()).hexdigest()[:8]}.webp"
            picture.save(out / name, "WEBP", quality=90, method=6)
            slides.append({"src": f"/apps/{slug}/{name}", "alt": alt(build.SLIDES[n])})
        data[slug] = slides
        print(slug, len(slides), "slides", sum((out / s["src"].rsplit("/", 1)[1]).stat().st_size for s in slides) // 1024, "KB")
    (SITE / "src" / "data" / "manuals.json").write_text(json.dumps(data, indent="\t", ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
