from pathlib import Path

# Last-cookie contingency, different cluster from the houseplant
# will: the fridge itself has confessed on the cookie's behalf,
# and house law is house law, so the cookie had to go.
LINE = (
    "The fridge light flickered twice. In this house, that is a "
    "signed confession from the cookie."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line length out of range")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "confession" not in LINE or "cookie" not in LINE:
        raise ValueError("the confession is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
