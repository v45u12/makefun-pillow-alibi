import os

TEXT = (
    "I was under his head all night, Your Honor — the drool proves it. "
    "If he dreamed of escaping, I only held the head that thought it up."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
