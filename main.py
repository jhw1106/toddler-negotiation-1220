"""Write the one-line toddler-negotiation entry to /output/entry.txt."""
import os

LINE = "Broccoli is little trees and I'm not a giraffe, but I'll eat two if the story has the dinosaur page again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
