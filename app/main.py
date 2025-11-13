from readchar import readkey
from app.counter import Counter


def main():
    counter = Counter()
    print("任意のキーでカウント, Rキーでリセット, Qキーで終了")

    while True:
        print(f"\r{counter.format_count()}", end="", flush=True)
        k = readkey()
        if k == "r":
            counter.reset()
        elif k == "q":
            break
        else:
            counter.count_up()

    print("\n終了")


if __name__ == "__main__":
    main()
