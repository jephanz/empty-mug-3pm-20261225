import os

TEXT = "day 1 of being empty. it's 3pm, i've named the crumbs on this desk, and the crumbs have left. refill me before i elope with the espresso machine."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
