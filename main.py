"""Entry for The Product Photo Prompt Formula.

Choice: every photographic decision becomes a named slot with a concrete
default in the example, so swapping only product and background keeps a
whole catalog visually consistent. The negative slot blocks the usual
failure modes (hands, text, watermarks) before they appear.
"""

import os

ENTRY = '''FORMULA: "[PRODUCT: material+color+detail] on [BACKGROUND: seamless __], [LIGHTING: __ softbox, __K, __ o'clock, __ fill, soft shadow __], [CAMERA: __° angle, __mm lens, f/__, ISO __, __m away, __ aspect], [STYLE: __], ultra-sharp, true color. Negative: no hands, no text, no watermark, no clutter, no distortion."
EXAMPLE: "Matte sage ceramic mug with speckled glaze on seamless warm-white, large softbox 5500K at 10 o'clock, white bounce fill right, soft shadow under base, 45° angle, 85mm lens, f/8, ISO100, 1m away, 4:5 aspect, minimalist e-commerce, ultra-sharp, true color. Negative: no hands, no text, no watermark, no clutter, no distortion. Swap only product+background; keep every other slot fixed."'''

# Gate: 1-780 characters, under 120 words.
assert 1 <= len(ENTRY) <= 780, len(ENTRY)
assert len(ENTRY.split()) < 120, len(ENTRY.split())


def main() -> None:
    # Prefer the platform output dir; fall back to a local one.
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
