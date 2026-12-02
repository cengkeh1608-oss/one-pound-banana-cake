"""One Pound, One Perfect Banana Cake — entry writer.

Writes the final recipe text to MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. The recipe: five pounds (5 x 454 g), two loaves.
"""
import os
import sys

LINES = [
    "ONE POUND BANANA CAKE. Crackly top, custardy crumb.",
    "NEED: 1 lb (454 g) each — flour; butter, soft; sugar; eggs, shelled (about 8 large); very ripe banana flesh. Plus 2 tsp (8 g) baking powder, 1/2 tsp (3 g) soda, 1 tsp (6 g) salt, 2 tsp vanilla.",
    "1) Oven 175°C (350°F); line two 9x5 in pans. 2) Whisk flour, baking powder, soda, salt. Mash bananas. 3) Beat butter+sugar 4–5 min, pale, fluffy. 4) Eggs one by one, 30 sec each. 5) Flour in 3, banana in 2, alternating; stop at no streaks. 6) 1,135 g per pan. 7) Bake 55–65 min, rotate at 40. Done: moist crumbs, centre 96°C, springy top, edges pull free. 8) Cool 15 min in pans; wrap warm.",
    "VARIATIONS: A) Brown-butter walnut: brown butter, cool, fold 120 g walnuts + cinnamon. B) Cocoa marble: 40 g cocoa in 60 ml hot water, swirled into 1/3 batter.",
    "TIPS: 1) Moist: moist crumbs = out; clean skewer = dried. 2) Rise: cold eggs curdle butter — warm eggs 10 min in water. 3) Banana: roast bananas in skins 15 min at 200°C; heat concentrates them.",
]


def main() -> int:
    text = "\n".join(LINES)
    # Gate self-checks: length, and every required element present.
    if not 1 <= len(text) <= 999:
        print(f"recipe length {len(text)} outside 1..999", file=sys.stderr)
        return 1
    required = ["454 g", "flour", "butter", "sugar", "eggs", "banana",
                "175°C", "96°C", "VARIATIONS:", "TIPS:"]
    missing = [r for r in required if r not in text]
    if missing:
        print(f"missing required elements: {missing}", file=sys.stderr)
        return 1
    # Arithmetic guard: five pounds of batter, two pans.
    assert 5 * 454 == 2270 and 2270 // 2 == 1135
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
