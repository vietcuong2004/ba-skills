"""Install the full BA skill folders into a project."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("claude", "codex", "antigravity"), default="claude",
                        help="Agent that will load the skills (default: claude)")
    parser.add_argument("--target", type=Path, default=Path.cwd(),
                        help="Existing project directory (default: current directory)")
    parser.add_argument("--replace", action="store_true",
                        help="Replace modified destination files for this bundle")
    args = parser.parse_args()
    project = args.target.resolve()
    if not project.is_dir():
        parser.error(f"Project directory does not exist: {project}")

    source = Path(__file__).resolve().parents[1] / ".agents" / "skills"
    destination = project / (".claude" if args.agent == "claude" else ".agents") / "skills"
    skill_folders = sorted(p.parent for p in source.glob("ba-*/SKILL.md"))
    if not skill_folders:
        parser.error(f"No BA skills found in {source}")
    misa_jira = source / "misa-jira"
    if (misa_jira / "SKILL.md").is_file():
        skill_folders.append(misa_jira)

    copies = {}
    for folder in [*skill_folders, source / "_shared"]:
        for path in sorted(folder.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            content = path.read_bytes()
            if args.agent == "claude" and path.suffix == ".md":
                content = content.replace(b".agents/skills/", b".claude/skills/")
            copies[destination / path.relative_to(source)] = content

    conflicts = []
    for path, content in copies.items():
        if not path.resolve().is_relative_to(project):
            parser.error(f"Destination resolves outside the project: {path}")
        if not path.exists():
            continue
        current = path.read_bytes()
        skill = path.parent.name
        legacy_link = f"](../../../.agents/skills/{skill}/SKILL.md)".encode()
        legacy_wrapper = path.name == "SKILL.md" and legacy_link in current
        if current != content and not legacy_wrapper and not args.replace:
            conflicts.append(str(path))
    if conflicts:
        parser.error("Review existing files before using --replace:\n" + "\n".join(conflicts))

    for path, content in copies.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_bytes() != content:
            path.write_bytes(content)
    print(f"Installed {len(skill_folders)} full BA skills in {destination}")


if __name__ == "__main__":
    main()
