import os

LINE = 'I watched you finish the last 2 slices of pepperoni pizza at 3 a.m., "saving them from going bad"; blame Dave at breakfast \u2014 I am the bad they feared.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
