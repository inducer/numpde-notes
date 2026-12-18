"""Check that demo links in the notes point to notebooks under demos/."""

from pathlib import Path
import re
import sys


DEMO_LINK = re.compile(r"\\demolink\s*\{([^{}\n]*)\}\s*\{([^{}\n]*)\}")


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    notes = Path("notes/notes.org")
    demos = root / "demos"
    text = (root / notes).read_text(encoding="utf-8")
    checked = missing = 0

    for match in DEMO_LINK.finditer(text):
        section, title = match.groups()
        relative_target = Path(section) / f"{title}.ipynb"
        target = demos / relative_target
        checked += 1
        if (not relative_target.is_absolute()
                and target.resolve().is_relative_to(demos.resolve())
                and target.is_file()):
            continue

        line = text.count("\n", 0, match.start()) + 1
        print(f"{notes}:{line}: no notebook under demos/ for {relative_target}",
              file=sys.stderr)
        missing += 1

    if not checked:
        print(f"{notes}: no demo links found", file=sys.stderr)
        return 1
    if missing:
        return 1

    print(f"Checked {checked} demo links in {notes}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
