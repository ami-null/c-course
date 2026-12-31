#!/usr/bin/env python3
"""
Regenerates the lecture download-links table inside readme.md.

Crawls the repo root for folders named `xx_<slug>` (xx = lecture number),
or `xx-yy_<slug>` for a folder that covers a range of lectures (e.g. 13-15),
reads the lecture title out of `xx_<slug>.tex` (\title{...}) inside each
folder, and writes a Markdown table with raw-GitHub download links for the
slide deck PDF. The table is written between the
<!-- LECTURES:START --> / <!-- LECTURES:END --> markers in readme.md;
everything else in the file is left untouched.

Run from the repo root:
    python update_readme.py
"""

import re
from pathlib import Path

# --- Repo identity, used to build raw.githubusercontent.com download links ---
GITHUB_USERNAME = "ami-null"
GITHUB_REPO = "c-course"

BRANCH = "main"
REPO_ROOT = Path(__file__).resolve().parent
README_PATH = REPO_ROOT / "readme.md"

# Matches `xx_<slug>` and range folders like `13-15_<slug>`.
FOLDER_PATTERN = re.compile(r"^(\d+(?:-\d+)?)_(.+)$")
TITLE_PATTERN = re.compile(r"\\title\{(.*?)\}", re.DOTALL)

TABLE_START_MARKER = "<!-- LECTURES:START -->"
TABLE_END_MARKER = "<!-- LECTURES:END -->"


def raw_url(relative_path: str) -> str:
    """Build a raw.githubusercontent.com download link for a file in the repo."""
    return f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{GITHUB_REPO}/{BRANCH}/{relative_path}"


def find_title(folder: Path) -> str:
    """Read the lecture title out of the folder's <folder name>.tex file."""
    tex_path = folder / f"{folder.name}.tex"
    if not tex_path.exists():
        raise FileNotFoundError(f"No {tex_path.name} file found")

    match = TITLE_PATTERN.search(tex_path.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"No \\title{{...}} found in {tex_path.name}")

    # Collapse any internal newlines/extra whitespace from a multi-line \title{...}
    return " ".join(match.group(1).split())


def collect_lectures():
    """Find every xx_<slug> folder in the repo root and gather its data."""
    lectures = []

    for entry in REPO_ROOT.iterdir():
        if not entry.is_dir():
            continue

        match = FOLDER_PATTERN.match(entry.name)
        if not match:
            continue  # doesn't match xx_*** naming, skip

        number_str, _slug = match.groups()
        folder_name = entry.name

        try:
            title = find_title(entry)
        except (FileNotFoundError, ValueError) as e:
            print(f"Skipping {folder_name}: {e}")
            continue

        slides_rel = f"{folder_name}/{folder_name}.pdf"

        lectures.append({
            "number": int(number_str.split("-")[0]),
            "number_str": number_str,
            "title": title,
            "slides_url": raw_url(slides_rel),
        })

    lectures.sort(key=lambda lec: lec["number"])
    return lectures


def build_table(lectures) -> str:
    header = "| # | Title | Slides |\n|---|---|---|"
    rows = [
        f"| {lec['number_str']} | {lec['title']} | [Download]({lec['slides_url']}) |"
        for lec in lectures
    ]
    return "\n".join([header, *rows])


def update_readme(table_markdown: str):
    if not README_PATH.exists():
        raise FileNotFoundError(f"readme.md not found at {README_PATH}")

    readme_text = README_PATH.read_text(encoding="utf-8")

    if TABLE_START_MARKER not in readme_text or TABLE_END_MARKER not in readme_text:
        raise ValueError(
            f"readme.md is missing the {TABLE_START_MARKER} / {TABLE_END_MARKER} markers"
        )

    pattern = re.compile(
        re.escape(TABLE_START_MARKER) + r".*?" + re.escape(TABLE_END_MARKER),
        re.DOTALL,
    )
    replacement = f"{TABLE_START_MARKER}\n\n{table_markdown}\n\n{TABLE_END_MARKER}"
    new_readme_text = pattern.sub(lambda _: replacement, readme_text)

    README_PATH.write_text(new_readme_text, encoding="utf-8")


def main():
    lectures = collect_lectures()
    if not lectures:
        print("No lecture folders found — README lecture table left empty.")
    table_markdown = build_table(lectures)
    update_readme(table_markdown)
    print(f"Updated {README_PATH} with {len(lectures)} lecture(s).")


if __name__ == "__main__":
    main()
