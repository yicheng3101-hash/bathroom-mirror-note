"""Write the one-line note entry to the make.fun output directory.

The grader reads ``entry.txt`` from ``$MAKEFUN_OUTPUT_DIR`` (falling back
to ``/output`` when the variable is unset), so the file is explicitly
chmodded to 0o644 below to stay world-readable regardless of umask.
"""

import os

NOTE = "I warmed your towel on the radiator. Luxury tax: one hug, payable tonight."


def main():
    # Respect the harness-provided output dir; default matches the kit spec.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
