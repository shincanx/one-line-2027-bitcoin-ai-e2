import os

TEXT = "By Dec 31, 2027, an AI agent tricked by prompt injection will sign away over $50M in Bitcoin \u2014 the year's biggest BTC theft, with every signature perfectly valid."


def main():
    assert len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
