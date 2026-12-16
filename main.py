import os

TEXT = (
    "2:11 a.m. $96 for a fog machine. Balance $41, rent's $900 Friday. "
    "I'm telling your landlord: you chose weather."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
