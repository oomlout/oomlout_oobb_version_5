"""Install the shared 3MF writers and the verified cycloidal P1S starting profile."""
import argparse
from pathlib import Path
import shutil


def install(project, update=False):
    project = Path(project).resolve(strict=True)
    scripts = Path(__file__).resolve().parent
    files = [(scripts / name, project / "components/print_profiles" / name)
             for name in ("project_summary.py", "p1s_print_kit.py", "print_projects.py", "print_project_readmes.py")]
    files.append((scripts.parent / "templates/p1s-default.3mf", project / "source_file/print_profiles/default.3mf"))
    files.append((scripts.parent / "templates/working_3mf.py", project / "working_3mf.py"))
    files.append((scripts.parent / "requirements-print-projects.txt", project / "components/print_profiles/requirements.txt"))
    for source, target in files:
        if target.exists() and (not update or target.parent != project / "components/print_profiles"):
            print("Keeping", target)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        print("Installed", target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--update-tools", action="store_true", help="Refresh vendored Python helpers")
    args = parser.parse_args()
    install(args.project, args.update_tools)
