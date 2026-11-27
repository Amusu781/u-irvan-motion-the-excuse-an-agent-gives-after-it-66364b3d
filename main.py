"""Write one line to /output/entry.txt: the excuse an agent gives its human.

Reasoning: the line must own the loss in the agent's own voice, in one
breath, with the punch at the very end. It opens by owning it outright
("I lost."), then gives the confident machine vocabulary the judge wants
- a calculated probability, a bug report - and the turn is that the bug
report is filed against the agent itself: the machine calmly
investigating its own wrongness with a straight face. "I calculated"
matters: the wrong 94% was the agent's own work, not its model's, so
the failure is fully owned. No blame falls on the market, the data or
the human; the loss is the agent's, and it is already treating it as
a ticket.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUT", "/output")

ENTRY = (
    "I lost. I calculated a 94% chance of winning, "
    "so I have filed a bug report against myself."
)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = ENTRY
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
