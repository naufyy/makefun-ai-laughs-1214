import os

ENTRY = "I whisper to the speaker at night so I don't wake the baby; it replies at full volume: 'WHISPER MODE ON.'"


def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(ENTRY + '\n')


if __name__ == '__main__':
    main()
