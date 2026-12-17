import os

LINE = "I called it 'works on my machine' because after 214 restarts my laptop was the only witness still speaking to me, and even it was just being polite."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
