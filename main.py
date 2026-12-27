"""Monday Ate My Alarm: one funny excuse line (115 chars) for make.fun."""

ENTRY = (
    "Sorry I'm late: my 7:00 alarm rang, my cat sat on snooze for "
    "23 minutes, and he's now my emergency contact at work."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        try:
            with open("entry.txt", "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
