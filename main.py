import os

PARTS = [
    "Sift dust from 100g coarse coffee (breadcrumb size); ",
    "add 800g cold filtered water (1:8), jar. ",
    "Stir 10s, cover, steep 16h room temp. ",
    "Paper-strain, never squeeze. ",
    "Dilute 1:1 over ice.",
]


def main():
    text = "".join(PARTS)
    assert 1 <= len(text) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
