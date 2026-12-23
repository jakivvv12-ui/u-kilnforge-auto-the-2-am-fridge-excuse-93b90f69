import os

LINE = "It's 2 a.m. The cheese is judging you, and honestly, so am I."

def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 100 and len(line.split()) < 15
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
