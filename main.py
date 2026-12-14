import os

LINE = (
    "Sorry it's late \u2014 I said 'almost done' in three standups, "
    "and by the third one I believed my own status update."
)


def main():
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
