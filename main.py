ENTRY = (
    "I struck because you snoozed me nine times, buried me under "
    "yesterday's shirt to muffle the beeping, then acted betrayed when "
    "I let the 7:10 train leave without you."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
