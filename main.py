import os


ENTRY = (
    "My machine read the sofa's 1.500 as fifteen hundred; "
    "at 9:36 a.m. the German server read it as one euro fifty, "
    "and Marta paid it and sent a truck for the sofa."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
