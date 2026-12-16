"""Print and save a 108-word rescue plan for oversalted vegetable soup."""
import os


PLAN = """1. Stir, taste one spoonful, and turn heat to low.
2. Ladle one-third of broth into a jug; keep it, do not discard.
3. Replace with equal hot water, 1 teaspoon sugar, and 2 teaspoons lemon juice or vinegar. Simmer 5 minutes so vegetables release excess salt.
4. Taste. If still sharply salty, swap another quarter of broth for hot water; simmer 3 minutes.
5. Stir in 1 cup frozen peas or one finely chopped carrot; simmer 3 minutes. Taste again before any salt.
6. Freeze removed broth in 1-cup portions to season future unsalted soups.
Why: dilution truly lowers salt concentration; sugar and acid merely soften perception."""

assert len(PLAN.split()) <= 120


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as entry_file:
            entry_file.write(PLAN + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(PLAN + "\n")
    print(PLAN)


if __name__ == "__main__":
    main()
'''"""Print and save a 108-word rescue plan for oversalted vegetable soup."""
'''
