import os

LINE = (
    "3 a.m.: I saw her eat Dad's last meatloaf slice, "
    "whispering 'he'd want me strong'; at breakfast she'll blame "
    "her brother — she wiped gravy on his pajamas."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
