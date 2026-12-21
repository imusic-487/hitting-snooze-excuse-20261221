"""Write one snooze excuse to the competition output file.

The joke is a negotiation with the alarm clock: the person who set it
last night was ambitious, but the person hearing it now refuses to obey
that earlier, overconfident version of themselves.
"""

import os


# One sentence, ending in a single newline. Keeping the line as a plain
# constant makes the output deterministic: every run writes identical bytes.
LINE = (
    "Five more minutes, please \u2014 last-night me set you in a fit "
    "of ambition, and I don't take orders from that guy.\n"
)


def candidate_paths():
    """Return output paths in priority order, without duplicates.

    The harness may point MAKEFUN_OUTPUT_DIR at the real output folder.
    If it does not, /output/entry.txt is the documented default. The
    repo-relative output/entry.txt is always kept as a last resort so
    a local run still produces the entry somewhere sensible.
    """
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    else:
        paths.append(os.path.join("/output", "entry.txt"))
    paths.append(os.path.join("output", "entry.txt"))

    unique = []
    for path in paths:
        if path not in unique:
            unique.append(path)
    return unique


def write_entry():
    """Write LINE to the first candidate path that accepts it.

    Each candidate is tried in turn: create its parent directory if
    needed, then write the exact same bytes. Only an OSError moves on
    to the next candidate; if every candidate fails, the last error
    is re-raised so the failure is loud instead of silent.
    """
    # Normalize to exactly one trailing newline, so a future edit to
    # LINE can never accidentally add a blank line or drop the ending.
    payload = LINE.rstrip("\n") + "\n"
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload)
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    write_entry()
