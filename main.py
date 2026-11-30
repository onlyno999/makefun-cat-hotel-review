"""Entry for make.fun: Cat Hotel Review: One Line, No Mercy.

Writes one line (at most 159 characters): the funniest one-line hotel
review a cat would leave for its human, to /output/entry.txt.
Python 3, standard library only, no network.
"""

import os

LINE = "One star. The bed was warm, but the staff woke me at 6am with a vacuum, the food came in a tin, and checkout is whenever the human feels like it."


def main() -> None:
    assert 1 <= len(LINE) <= 159, "the line must be 1 to 159 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
