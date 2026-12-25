"""Load BA project settings and optionally run a command with those settings."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys


PROJECT_KEYS = frozenset("""
    JIRA_URL JIRA_KIND JIRA_WEB_URL JIRA_CRED JIRA_PAT JIRA_TOKEN JIRA_JQL
    JIRA_FILTER_ID JIRA_NOTES_FIELD JIRA_TFS_FIELD JIRA_DESCRIPTION_FIELD JIRA_AC_FIELD
    REPO PROJECT_OWNER PROJECT_NUMBER PBI_TYPE PBI_LABELS PBI_DEFAULT_PRIORITY
    PBI_PRIORITY_OPTION_1 PBI_PRIORITY_OPTION_2 PBI_PRIORITY_OPTION_3 PBI_PRIORITY_OPTION_4
    YCPT_PROJECT_OWNER YCPT_PROJECT_NUMBER YCPT_QUERY BA_QUALITY_RULES_FILE
""".split())


def read_settings(path):
    settings = {}
    if path is None:
        return settings
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        assignment = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=(.*)$", line)
        if assignment and assignment[1] in PROJECT_KEYS:
            value = assignment[2].strip()
            if len(value) >= 2 and value[0] in "\"'" and value[0] == value[-1]:
                value = value[1:-1]
            settings[assignment[1]] = value
    return settings


def project_environment(*legacy_paths):
    path = next((path for path in (Path(".env"), *legacy_paths) if path.is_file()), None)
    return {**read_settings(path), **os.environ}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--legacy-file", type=Path, help="Configuration to read if .env is absent")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("Provide a command after --")
    legacy_paths = [args.legacy_file] if args.legacy_file else []
    try:
        return subprocess.run(command, env=project_environment(*legacy_paths)).returncode
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    sys.exit(main())
