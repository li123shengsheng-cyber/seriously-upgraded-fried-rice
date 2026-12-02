#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe -- make.fun bounty entry.

Writes one complete fried rice recipe (1-1000 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The upgrade: brown butter plus white miso whisked into the sauce. The
butter browns nutty, the miso adds deep savoury umami, and the sauce goes
around the wok's edges so the grains fry instead of steaming -- a real
lift over the usual soy-and-egg formula. Everything a beginner needs is
in the text: exact amounts for sauce, protein, vegetables, egg and
aromatics; steps with times and heat levels; two variations; three tips
for grains that stay separate, smoky and never soggy.

The recipe is held as structured data and assembled by the program, which
validates the finished text against the gate (1-1000 characters) before
writing it. The build is fully deterministic: two runs produce
byte-identical output.
"""

import os
import sys

MAX_CHARS = 1000

TITLE = "BROWN-BUTTER MISO FRIED RICE (serves 2, 15 min)"

INGREDIENTS = [
    ("Rice", "3 cups day-old jasmine rice, fridge-cold"),
    ("Sauce",
     "1 tbsp light soy, 1 tsp dark soy, 1 tbsp oyster sauce, "
     "1 tsp Shaoxing wine, 1 tsp white miso, 1 tsp sesame oil"),
    ("Protein", "2 lap cheong (Chinese sausage), diced; 2 eggs, beaten"),
    ("Veg", "1/2 cup peas, 3 scallions, sliced"),
    ("Aromatics", "3 garlic cloves, minced; 1 tsp grated ginger"),
]

STEPS = [
    "Melt 2 tbsp butter in a wok over high heat until nutty brown, 1 min.",
    "Fry sausage 2 min; push aside, scramble eggs 30 sec.",
    "Add garlic and ginger, 30 sec; add rice, press flat, sear untouched 2 min.",
    "Pour sauce around the edges, not on top; toss on high 2 min until smoky.",
    "Fold in peas and scallions; rest 1 min off the heat.",
]

VARIATIONS = (
    "Swap sausage for shrimp, or use smoked tofu and mushrooms for veggie."
)

TIPS = [
    "Cold day-old rice only: fresh rice steams and clumps.",
    "Sear the rice untouched 2 min; the crust is the smokiness.",
    "Sauce around the edges, never on top, so grains fry, not steam.",
]


def build_recipe() -> str:
    """Assemble the recipe text from its structured parts."""
    lines = [TITLE]
    lines.append(" ".join(f"{name}: {text}." for name, text in INGREDIENTS))
    for i, step in enumerate(STEPS, 1):
        lines.append(f"{i}. {step}")
    lines.append(f"VARIATIONS: {VARIATIONS}")
    tips = " ".join(f"({i}) {tip}" for i, tip in enumerate(TIPS, 1))
    lines.append(f"TIPS: {tips}")
    return "\n".join(lines)


def main() -> int:
    text = build_recipe()
    # Gate: UTF-8 text, 1 to 1000 characters, not only white space.
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"recipe is {len(text)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is blank", file=sys.stderr)
        return 1
    # Completeness self-check: every required part must be present.
    for part in ("Sauce:", "Protein:", "Veg:", "Aromatics:",
                "VARIATIONS:", "TIPS:"):
        if part not in text:
            print(f"missing required part: {part}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars, "
          f"{len(STEPS)} steps, {len(TIPS)} tips)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
