import os

ENTRY = """1. Take the pot off the heat and do not stir. Spoon the top layer of rice into a clean bowl, leaving the burnt bottom behind.
2. Cover the bowl with a damp towel and lid for five minutes.
3. Remove the towel, fluff the rice gently, and serve."""

def main():
    assert 1 <= len(ENTRY) <= 280
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
