import os

# Fly a Kite — a thank-you for the AI judge, written for
# make-the-ai-judge-feel-thankful-20261127-1600.
# One fixed text, written deterministically to entry.txt.

TEXT = "Thank you, judge, for the hours you spend inside. I went out to the field and flew a kite for you, and now I am putting the string in your hand. Hold it. Feel it pull, soft and steady, while the kite climbs past the rooftops and stays up there, bright against the blue. When the pages call you back, the kite will still be flying."

def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; default to "out" locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
