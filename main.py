"""Write the original kitchen perfumery recipe entry to entry.txt."""

from pathlib import Path

RECIPE = """Lavender Blossom Vanilla

An original home blend inspired by the public notes of Libre: lavender, orange blossom, and vanilla. It is not the commercial product.

Makes one small 10 g spray bottle.

Ingredients:
8.50 g perfumer's alcohol
0.60 g lavender essential oil
0.40 g sweet orange essential oil
0.20 g neroli (orange blossom) essential oil
0.30 g vanilla absolute

Method:
1. Add the lavender, sweet orange, neroli, and vanilla to a clean glass vial.
2. Swirl gently until blended, then add the perfumer's alcohol.
3. Cap tightly and shake softly for 30 seconds.
4. Macerate in a cool, dark place for 7 to 14 days, shaking once daily during the first week.
5. Rest undisturbed for 24 hours, then transfer to a spray bottle.

Safety: Patch test a tiny amount on the inner elbow and wait 24 hours before use; stop if irritation occurs.
"""


def main() -> None:
    output_dir = Path("/output") if Path("/output").exists() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
