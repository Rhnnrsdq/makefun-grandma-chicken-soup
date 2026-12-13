import os

LINE = "Grandma's chicken soup: one whole onion, skin on, simmered three slow hours until the broth turns gold, and Grandma will still swear the recipe is \"just chicken.\""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
