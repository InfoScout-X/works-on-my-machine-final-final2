"""It Works on My Machine: One Line Excuse.

One line, at most 200 characters: the excuse that comes right after
"it works on my machine", as a specific confession -- admin login,
localhost, a file that only exists in Downloads, and a button that
was never wired up, discovered by the worst possible person.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: the confession escalates detail by detail to the dead button.
"""

import os

TEXT = "It works on my machine — I tested it as admin, on localhost, with final_FINAL2.csv from my Downloads, five minutes before the CEO clicked the button I never wired up."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
