import os

LINE = "4:59 PM: the deploy takes 11 minutes, so it lands at 5:10 \u2014 that's Monday's problem wearing Friday's timestamp."


def main():
    # Fail loudly rather than emit an invalid artifact: the competition
    # takes a single line of 140 characters or fewer.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    seen = set()
    for directory in targets:
        if not directory or directory in seen:
            continue
        seen.add(directory)
        os.makedirs(directory, exist_ok=True)
        path = os.path.join(directory, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
