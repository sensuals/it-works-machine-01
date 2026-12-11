import os


ENTRY = (
    "My machine counted Sanne's family emoji as one passenger; at 6:08 "
    "p.m. production's old emoji font split it into four people and "
    "booked the toddler into first class."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
