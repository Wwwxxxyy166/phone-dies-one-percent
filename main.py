import os

ENTRY = "At 1% my phone becomes a tiny hospice: every app says goodbye, the flashlight begs for mercy, and I type 'omw' like it is a last will."

MAX_CHARS = 140


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry is {len(text)} chars, limit is {MAX_CHARS}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
