from pathlib import Path

# A one-line recipe for rich ramen, from simmering broth to the final slurp.
SENTENCE = "Simmer rich broth, cook noodles al dente, top with ajitama, chashu, nori, scallions and chili oil, then slurp immediately."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
