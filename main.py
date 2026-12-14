import os

ENTRY = "I whispered to my AI at 2 a.m. so I wouldn't wake the house, and now I whisper an apology to it every time I close the laptop."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
