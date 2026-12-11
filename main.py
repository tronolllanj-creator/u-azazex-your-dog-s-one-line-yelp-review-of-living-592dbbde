# Yelp review from a dog about its household
LINE = "★★☆☆☆ She piles old Amazon boxes in the narrow mudroom bottleneck and I still have to wait three hours just for a corner of cardboard. Would shred again."

import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
