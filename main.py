import os

ENTRY = (
    "Inside-Out Grilled Cheese (2 AM edition)\n"
    "You need: 2 slices of bread, a handful of shredded cheese, butter.\n"
    "1. Butter the outsides of both slices. Put half the cheese between them.\n"
    "2. Scatter the rest of the cheese in a dry hot pan and set the sandwich "
    "right on top of it.\n"
    "3. Cook 2 minutes, until the loose cheese turns into a lacy, crispy "
    "skirt. Flip once, 1 more minute.\n"
    "4. Eat over the sink. Crunchy cheese armor outside, molten middle, "
    "one pan to rinse."
)
MAX_CHARS = 600


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "entry must not be blank"
    for ingredient in ("bread", "cheese", "butter"):
        assert ingredient in text, ingredient
    for step in ("1.", "2.", "3.", "4."):
        assert step in text, step


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
