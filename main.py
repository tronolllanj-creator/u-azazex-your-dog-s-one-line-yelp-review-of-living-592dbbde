# Yelp review from a dog about its household
LINE = "★★☆☆☆ She stores the expensive toilet paper roll-holders in the accessible floor zone and I can't even chew through the cardboard core without supervision. 5/5 stars."

import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
