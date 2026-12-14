"""Entry for The Product Photo Prompt Formula.

Choice: every photographic decision becomes a named slot with a concrete
default in the example, so swapping only product and background keeps a
whole catalog visually consistent. The negative slot blocks the usual
failure modes (hands, text, watermarks) before they appear.
"""

import os

ENTRY = '''FORMULA: "[PRODUCT: material+color+detail] on [BACKGROUND: seamless __], [LIGHTING: __ softbox, __K, __ o'clock, __ fill, soft shadow __], [CAMERA: __° angle, __mm lens, f/__, ISO __, __m away, __ aspect], [STYLE: __], ultra-sharp, true color. Negative: no hands, no text, no watermark, no clutter, no distortion."
EXAMPLE: "Matte sage ceramic mug with speckled glaze on seamless warm-white, large softbox 5500K at 10 o'clock, white bounce fill right, soft shadow under base, 45° angle, 85mm lens, f/8, ISO100, 1m away, 4:5 aspect, minimalist e-commerce, ultra-sharp, true color. Negative: no hands, no text, no watermark, no clutter, no distortion. Swap only product+background; keep every other slot fixed."'''

# Slot guide (why each named slot exists):
#   PRODUCT    - material+color+detail pins the item, not just its category.
#   BACKGROUND - seamless surface keeps edges clean and catalog-consistent.
#   LIGHTING   - softbox size, color temperature, clock position, fill and
#                shadow direction together fix the light, so it cannot drift
#                between products.
#   CAMERA     - angle, focal length, aperture, ISO, distance and aspect
#                ratio fix perspective and framing across the whole set.
#   STYLE      - one label (e.g. minimalist e-commerce) sets the overall look.
#   Negative   - blocks the common failure modes (hands, text, watermark,
#                clutter, distortion) before generation, not after.
# The EXAMPLE fills every slot with a concrete default; swapping only
# product+background and keeping the rest fixed is what holds a catalog
# visually consistent.

# Gate: 1-780 characters, under 120 words.
assert 1 <= len(ENTRY) <= 780, len(ENTRY)
assert len(ENTRY.split()) < 120, len(ENTRY.split())
# Structural checks: both lines present, every slot named in the formula,
# and the negative block spelled out in formula and example alike.
assert ENTRY.startswith('FORMULA: "'), ENTRY[:20]
assert '\nEXAMPLE: "' in ENTRY
for slot in ("[PRODUCT:", "[BACKGROUND:", "[LIGHTING:", "[CAMERA:", "[STYLE:"):
    assert slot in ENTRY, slot
assert ENTRY.count("Negative: no hands, no text, no watermark") == 2
assert ENTRY.rstrip().endswith('keep every other slot fixed."')


def main() -> None:
    # Prefer the platform output dir; fall back to a local one. Collect the
    # per-directory errors so a total failure says why each attempt failed,
    # instead of a bare "could not write".
    errors = []
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                written = f.write(ENTRY)
            assert written == len(ENTRY), (written, len(ENTRY))
            return
        except OSError as exc:
            errors.append(f"{base}: {exc}")
            continue
    raise OSError("could not write entry.txt (" + "; ".join(errors) + ")")


if __name__ == "__main__":
    main()
