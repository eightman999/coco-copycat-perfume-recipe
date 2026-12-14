import os

LINE = "Mix 30ml perfumer's alcohol, 6 drops Sicilian orange, 4 bergamot, 4 May rose, 3 jasmine, 2 lychee, 3 patchouli, 2 vetiver, 4 vanilla, 3 white musk; rest 2 weeks, shake, spray."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
