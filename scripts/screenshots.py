#!/usr/bin/env python3
"""Bring each app's App Store screenshots into the site, captions and all: the sets uploaded to the store, from
../apps/<App>/AppStore/screenshots, as JPEG in public/apps/<slug>/ at two sizes (the strip and the full-screen
view), and their alt text in src/data/screenshots.json.

Run it when a store set changes:  python3 scripts/screenshots.py
The file name carries a hash of the picture, so a changed shot gets a new address.
"""
import hashlib, json, pathlib
from PIL import Image

SITE = pathlib.Path(__file__).resolve().parent.parent
APPS = SITE.parent / "apps"
SIZES = {"phone": ("6.3", (480, 1044), (828, 1800)), "duo": ("duo-open", (1044, 734), (1800, 1266))}

# slug: (folder of the store set, [(shot, what it says and shows)])
SETS = {
    "watch-setter": ("WatchSetter/AppStore/screenshots/1.1", [
        ("1-main", "Every complication, one screen: the countdown to the next minute, the time to set, date, day, month, year, GMT hour and moon phase."),
        ("2-gmt-moon", "GMT hand and moonphase: the GMT tile on New York, and the moon in clicks from full and from new."),
        ("3-quickset", "Flags the quickset danger zone: at 9:56 PM the date quickset line reads Avoid until 3 AM, in red."),
        ("4-now", "Crown in, on the minute: the dial reads Now."),
        ("5-dark", "Light or dark, like your phone: the same screen in dark mode, the midnight dial."),
    ]),
    "string-setter": ("StringSetter/AppStore/screenshots", [
        ("1-tighter", "It says which way to turn: the low E string reads flat, and Tighter is lit."),
        ("2-in-tune", "Green means you’re done: the A string in tune, its note and the needle in green."),
        ("3-tunings", "Nine tunings built in: the tuning menu open, Drop D ticked."),
        ("4-chromatic", "Chromatic for anything else: chromatic mode naming the note it hears, G3."),
        ("5-dark", "Light or dark, like your phone: the high E string in tune, in dark mode."),
    ]),
    "adding-calculator": ("AddingCalculator/AppStore/screenshots/1.1/captioned", [
        ("1-column", "See every price, stay under budget: six prices in a column, the total under the rule."),
        ("2-doubled", "Spot the one you doubled: the same price twice in the column, one of them picked out."),
        ("3-squeeze", "Need to squeeze? Take one out: one line of the column picked out, ready to remove."),
        ("4-split", "Split it in one tap: a total split four ways, with one share under it."),
        ("5-dark", "Light or dark, like your phone: a column in dark mode."),
    ]),
    "bare-page": ("BarePage/AppStore/screenshots/1.1/captioned", [
        ("1-page", "The quickest way to take a note: one page of short lines, a fine rule between each."),
        ("2-add", "Tap + and type: a new last line being typed, the keyboard up."),
        ("3-actions", "Tap and call, write, find or schedule: the cursor on a line with a phone number, the context button lit."),
        ("4-paste", "Tap and your clipboard becomes a new line: an address pasted as the last line of the page."),
        ("5-bar", "Tap and copy, share or delete a line or the page: one line outlined while writing, the whole page outlined while reading."),
        ("6-dark", "Dark mode available: the page in dark mode."),
    ]),
    "timer-rack": ("TimerRack/AppStore/screenshots/captioned", [
        ("1-rack", "A timer for each pot: three glasses running, the time left above each, and a fourth set to 5 minutes."),
        ("2-finished", "See which one is done: the red glass finished at 9:38 AM while two others keep running."),
        ("3-empty", "Set it with one drag: four glasses set to 1 minute, 5 minutes, 15 minutes and 1 hour."),
        ("4-light", "Light or dark, like your phone: the rack in light mode."),
    ]),
}


def main():
    data = {}
    for slug, (folder, shots) in SETS.items():
        out = SITE / "public" / "apps" / slug
        for old in out.glob("*.jpg"):
            old.unlink()
        data[slug] = {}
        for kind, (device, small, large) in SIZES.items():
            data[slug][kind] = []
            for n, (shot, alt) in enumerate(shots, 1):
                picture = Image.open(APPS / folder / f"{shot}-{device}.png").convert("RGB")
                stem = f"{'shot' if kind == 'phone' else 'duo'}-{n}-{hashlib.sha1(picture.tobytes()).hexdigest()[:8]}"
                picture.resize(small, Image.LANCZOS).save(out / f"{stem}.jpg", quality=86, optimize=True)
                picture.resize(large, Image.LANCZOS).save(out / f"{stem}-lg.jpg", quality=86, optimize=True)
                data[slug][kind].append({
                    "src": f"/apps/{slug}/{stem}.jpg", "large": f"/apps/{slug}/{stem}-lg.jpg",
                    "alt": alt if kind == "phone" else f"iPhone Duo opened out. {alt}"})
        print(slug, len(shots), "shots", sum(f.stat().st_size for f in out.glob("*.jpg")) // 1024, "KB")
    (SITE / "src" / "data" / "screenshots.json").write_text(json.dumps(data, indent="\t", ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
