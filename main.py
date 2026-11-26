"""The Best Meal You Ever Had — one sentence, at most 200 characters.

The best meals are rarely the fanciest ones. Mine is a midnight plate of
my grandmother's fried rice, eaten standing up in her kitchen, stealing
the crispy bits straight from the pan while she pretended not to notice.
One sentence, concrete and personal, written to entry.txt.
"""

import os
import sys

ENTRY = (
    "The best meal I ever had was my grandmother's fried rice at "
    "midnight, eaten standing in her kitchen while she pretended not to "
    "notice me stealing the crispy bits straight from the pan."
)


def get_entry():
    return ENTRY.strip()


def write_entry():
    sentence = get_entry()
    if not sentence:
        sys.exit("entry is empty")
    if len(sentence) > 200:
        sys.exit("entry exceeds 200 characters")
    if "\n" in sentence or sentence.count(".") > 1:
        sys.exit("entry must be a single sentence on one line")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)
    return path


def main():
    path = write_entry()
    print(f"wrote {path} ({len(get_entry())} chars)")


if __name__ == "__main__":
    main()
