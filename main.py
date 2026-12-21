import os


LINE = "Five more minutes, please \u2014 last-night me set you feeling ambitious, and I don't take orders from that guy.\n"


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    else:
        candidates.append("/output/entry.txt")
    candidates.append(os.path.join("output", "entry.txt"))

    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE)
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    write_entry()
