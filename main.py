import os

ENTRY = (
    "SOL closes tomorrow, Friday December 11, at $58 as the post-crash "
    "bounce runs out of buyers, with flat spot-ETF flows leaving no fresh "
    "bid to defend $60."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
