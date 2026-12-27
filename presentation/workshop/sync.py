"""Distribute a local copy of the shared generator and templates to each project."""
import argparse
from pathlib import Path
import subprocess
import sys

SOURCE = Path(__file__).resolve().parent


def sync(project, *, check=False):
    project = Path(project).resolve()
    if not (project/"working_ai.yaml").is_file():
        raise ValueError(f"Set up working_ai.yaml in {project} first")
    files = [SOURCE/"working_showcase.py", SOURCE/"requirements.txt", *sorted((SOURCE/"templates").glob("*.j2"))]
    for src in files:
        dst = (project if src.name == "working_showcase.py" else project/"showcase") / src.relative_to(SOURCE)
        text = src.read_text(encoding="utf8")
        if dst.is_file() and dst.read_text(encoding="utf8") == text:
            continue
        if check:
            raise ValueError(f"Outdated copy {dst}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projects", nargs="+", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for project in args.projects:
        sync(project, check=args.check)
        subprocess.run([sys.executable, "-B", "working_showcase.py",
                        *(["--check"] if args.check else [])], cwd=project, check=True)
