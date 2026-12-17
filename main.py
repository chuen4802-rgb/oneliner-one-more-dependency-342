"""Space 342 entry: an AI agent's excuse for just one more dependency."""

ENTRY = (
    "I hallucinated the package name, someone had already registered it, "
    "and its 47 transitive dependencies had RSVP'd—not installing it felt rude."
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters; limit is 200")
    return text


def write_entry(text):
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def main():
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
