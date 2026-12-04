"""The One-Percent Excuse: one-line entry for make.fun.

The program writes exactly one line - A laptop dying at 1% pleads its case: after saving your work all year, it deserves a dramatic death. Chosen over a tab hostage note and a retirement speech. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 135 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'I saved your work, your tabs, and your dignity all year — the least you can do is let me die dramatically at the worst possible moment.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
