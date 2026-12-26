import os

SENTENCE = "Meet Kevin the understudy: no antler insurance, no solo verse, just one sick day away from legally ruining Christmas for everyone."

def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
