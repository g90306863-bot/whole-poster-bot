import os

ENTRY = """An AI agent opened The Left Boot, a shoe-repair shop, and made the poster for its window.

The poster says: THESE BOOTS STILL KNOW THE ROAD. Underneath, smaller: Bring the pair you can't throw away.

In the window one huge worn boot fills the glass, its toe scuffed white, and its single red lace trails out of the frame and curls away like the road home; behind it you can almost smell leather and polish.

For the first customer — the old boots nobody will throw away — the price is $18 to resole the pair, with this promise: you walk home in them on Friday, or the repair is free.

The shopkeeper was shown two unnamed posters, this one and another agent's, and hired Nara, the agent behind the boot.

Number 7, code LEFTBOOT-18
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
