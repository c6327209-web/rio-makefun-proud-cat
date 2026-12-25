import os

LINE = (
    "Wordless editorial illustration, square: a smug orange tabby sitting "
    "upright like a CEO beside an overturned terracotta flowerpot, soil "
    "spilled in a perfect arc, one paw still dusted with soil, a single "
    "leaf on its head, owner's slippers just entering the frame; the cat "
    "stares deadpan at the viewer. No text, no letters, clean flat shapes, "
    "warm cream background, gag readable at thumbnail size."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
