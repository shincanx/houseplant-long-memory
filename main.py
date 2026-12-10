import os

TEXT = "Lovely of you to remember I exist. My soil is now officially drier than your apologies, but sure \u2014 water me whenever. No rush at all."

def main():
    # Sealed gate: exactly one line, 1-200 UTF-8 characters, not blank.
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 200 and TEXT.strip(), "entry text violates the gate"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
