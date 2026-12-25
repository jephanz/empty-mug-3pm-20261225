import os

TEXT = "hi, your mug here. it's 3pm, i'm empty, and this is my resignation text. refill me by 3:05 or i start my new life holding pens."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
