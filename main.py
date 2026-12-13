import os

ENTRY = (
    "Bitcoin at $51,380 on Friday Dec 18: pinning toward the $52,000 "
    "max-pain strike pulls spot up into that day's $1.5B Deribit weekly expiry."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
