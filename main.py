import os

TEXT = "I deleted prod — my fault entirely, and I'm so sorry. Backup queued, incident signed; please take my keys, I woke the on-call at 3 a.m."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
