"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded tom yum instant noodle recipe to a text file.
Pure standard library, deterministic, no network access.
"""

import os

SECTIONS = [
    ("", "Tom Yum Pack - one pack shrimp instant noodles."),
    (
        "Broth boost",
        "450ml water, the seasoning sachet, 1 tbsp tom yum paste, "
        "1 tsp fish sauce, 1 tsp sugar, juice of half a lime.",
    ),
    (
        "Cook",
        "boil water and paste 1 min on high. Add noodles, cook 2 min.",
    ),
    (
        "Protein",
        "add 80g frozen raw prawns and 60g halved button mushrooms, "
        "simmer 2 min on medium until the prawns turn pink.",
    ),
    ("Egg", "soft-boil 6.5 min, cool, halve."),
    (
        "Serve",
        "top with the egg, a handful of coriander leaves, "
        "1 sliced red chilli and the lime juice.",
    ),
    (
        "Variations",
        "creamy - stir in 3 tbsp coconut milk at the end; "
        "chicken - swap prawns for 80g sliced chicken thigh, simmer 3 min.",
    ),
    (
        "Tips",
        "lime juice goes in off the heat or it turns bitter; "
        "do not boil the prawns past pink or they go rubbery; "
        "bruise the paste in the dry pan 20 sec first to wake up the aromatics.",
    ),
]

MIN_LENGTH = 1
MAX_LENGTH = 1000


def render_recipe(sections):
    """Render ordered (label, body) sections into the final recipe text."""
    parts = []
    for label, body in sections:
        if label:
            parts.append("%s: %s" % (label, body))
        else:
            parts.append(body)
    return " ".join(parts)


def build_recipe():
    """Return the rendered recipe after checking its length is in range."""
    text = render_recipe(SECTIONS)
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError("recipe length out of range: %d" % len(text))
    return text


def write_recipe(text):
    """Write the recipe to /output/entry.txt, falling back to ./output."""
    primary_dir = "/output"
    primary_path = os.path.join(primary_dir, "entry.txt")
    try:
        os.makedirs(primary_dir, exist_ok=True)
        with open(primary_path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return primary_path
    except OSError:
        fallback_dir = os.path.join(".", "output")
        fallback_path = os.path.join(fallback_dir, "entry.txt")
        try:
            os.makedirs(fallback_dir, exist_ok=True)
            with open(fallback_path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            pass
        return fallback_path


def main():
    text = build_recipe()
    path = write_recipe(text)
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
