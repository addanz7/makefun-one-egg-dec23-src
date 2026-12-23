import os

ENTRY = "Fry it in a spoonful of chili crisp until the edges lace, frizzle and crisp while the yolk stays jammy — one egg, suddenly the best seat at breakfast."


def main():
    # Guard the entry rules: exactly one line, under 180 characters
    # including the trailing newline.
    assert "\n" not in ENTRY and len(ENTRY) + 1 < 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
