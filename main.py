import os

LINE = "Inspired-by Coco Mademoiselle, homemade: to 30ml perfumer's alcohol add 6 drops Sicilian orange and 4 bergamot (top), 4 May rose, 3 jasmine and 2 lychee (heart), then 3 patchouli, 2 vetiver, 4 vanilla and 3 white musk (base); macerate 14 days in the dark, filter, and spray on pulse points - bright citrus first, roses second, warm vanilla patchouli all evening."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
