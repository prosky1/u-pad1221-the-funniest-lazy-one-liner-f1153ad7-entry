import os

LINE = (
    "I pretended my Wi-Fi was down to skip one video call; "
    "two years later my boss still mails me printed screenshots every Friday."
)


def checked(line):
    cleaned = " ".join(line.split())
    if not cleaned or len(cleaned) > 200 or "\n" in cleaned:
        raise ValueError("entry must be one non-empty line of at most 200 characters")
    return cleaned


def main():
    line = checked(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
