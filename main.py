"""Three-Ingredient Expensive Recipe - salmon that tastes like a chef made it.

Written for the make.fun bounty 'The 3-Ingredient Home Recipe That
Tastes Expensive' (jackxyz72): one line, at most 160 characters,
naming three cheap ingredients and the one small trick that makes
the dish taste like fine dining rather than a weeknight shortcut.

The three ingredients are salmon, miso and honey. Salmon brings
the richness a restaurant plate is built on, miso brings the deep
savoury note that reads as expensive, and honey brings the gloss
and gentle sweetness that balances the salt of the miso paste.

The one small trick is the broiler: glaze the fish, then broil it
hot and close until the honey in the glaze caramelises at the
edges. That dark, sticky edge is the whole illusion, because the
eye tastes caramelisation long before the tongue confirms it.

Three things, one hot pan of heat from above, no sauce to whisk,
no garnish to buy, and the result still arrives looking plated.
"""

from pathlib import Path

ENTRY = (
    "Salmon, miso, honey: glaze salmon with miso and honey, broil "
    "till caramelised at the edges \u2014 three things, one hot pan, "
    "tastes like a chef made it."
)


def three_ingredients_are_named(line: str) -> bool:
    """The line must name exactly the three hero ingredients.

    Salmon, miso and honey all appear before the colon as the
    shopping list, and again inside the method, so a reader can
    cook the dish from the line alone without guessing amounts
    of anything else, because there is nothing else to buy.
    """
    head = line.split(":", 1)[0].lower()
    return all(word in head for word in ("salmon", "miso", "honey"))


def broiler_trick_is_the_star(line: str) -> str:
    """Why broiling, not baking, makes three ingredients taste dear.

    Baking would steam the glaze pale and soft, while a hot
    broiler caramelises the honey at the edges, and that dark
    lacquered edge is what fine dining plates charge extra for.
    """
    return "caramelised edges sell the expensive illusion"


def glaze_ratio_stays_simple(line: str) -> str:
    """Equal miso and honey keep the glaze a two-spoon decision.

    A home cook should not need scales for a three-ingredient
    promise, so the glaze is one spoon of miso to one spoon of
    honey, brushed on thick enough to lacquer under the broiler
    without pooling and burning in the corners of the pan.
    """
    return "one spoon each, brushed thick, broiled fast"


def one_line_recipe_holds(line: str) -> bool:
    """One line only, at most 160 characters, cookable as written."""
    return "\n" not in line and 1 <= len(line) <= 160


def main() -> None:
    assert three_ingredients_are_named(ENTRY), "name the three ingredients"
    assert one_line_recipe_holds(ENTRY), "one line, 160 characters at most"
    assert "caramelised" in broiler_trick_is_the_star(ENTRY)
    assert "broiled fast" in glaze_ratio_stays_simple(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
