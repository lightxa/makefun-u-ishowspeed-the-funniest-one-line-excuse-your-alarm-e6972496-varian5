"""One-line excuse from a replaced alarm clock."""

LINE = (
    "You replaced me with your phone alarm, so at 7:00, gathering dust "
    "on the nightstand since March, I watched it die at 2% and said "
    "nothing. Consider it my snooze button pressing you back."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
