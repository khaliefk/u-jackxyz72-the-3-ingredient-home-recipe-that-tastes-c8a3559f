import os

ENTRY = (
    "Bone-in chicken thighs, lemon, garlic: cold pan, skin-down, press flat, "
    "don't touch 12 minutes — shattering skin, juicy meat; sizzle garlic in fat, lemon over."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
