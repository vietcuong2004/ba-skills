"""Fetch one MISA Jira issue and its latest comments as JSON."""

import argparse
from base64 import b64encode
import json
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "_shared"))
from project_env import project_environment


ISSUE_KEY = re.compile(r"[A-Z]{2,10}-[0-9]+")
LEGACY_CONFIG_PATHS = (Path(".agents/jira-tfs.env"), Path(".claude/jira-tfs.env"))
RECENT_LIMIT = 10


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def issue_key(argument, base_url):
    if ISSUE_KEY.fullmatch(argument):
        return argument
    url = urlsplit(argument)
    base = urlsplit(base_url)
    prefix = f"{base.path.rstrip('/')}/browse/"
    key = url.path.removeprefix(prefix).removesuffix("/")
    if (url.scheme == base.scheme and url.netloc.casefold() == base.netloc.casefold()
            and url.path.startswith(prefix) and ISSUE_KEY.fullmatch(key)):
        return key
    raise ValueError("Nhập mã issue hợp lệ hoặc URL /browse/ thuộc JIRA_URL đã cấu hình.")


def jira_auth(config):
    token = config.get("JIRA_PAT") or config.get("JIRA_TOKEN")
    if token:
        return f"Bearer {token}", (token,)
    credentials = config.get("JIRA_CRED", "")
    username, separator, password = credentials.partition(":")
    if not (username and separator and password):
        raise ValueError("Cấu hình JIRA_PAT hoặc JIRA_CRED theo dạng username:password trong .env hoặc môi trường.")
    encoded = b64encode(credentials.encode("utf-8")).decode("ascii")
    return f"Basic {encoded}", (credentials, password, encoded)


def fetch_json(opener, url, auth):
    authorization, secrets = auth
    request = Request(url, headers={"Accept": "application/json", "Authorization": authorization})
    try:
        with opener.open(request, timeout=30) as response:
            data = json.load(response)
    except HTTPError as error:
        with error:
            try:
                payload = json.load(error)
            except (ValueError, UnicodeError):
                payload = {}
        detail = {}
        if isinstance(payload, dict):
            detail = {key: payload[key] for key in ("errorMessages", "errors", "message") if payload.get(key)}
        message = f"Jira trả HTTP {error.code}"
        if detail:
            sanitized = json.dumps(detail, ensure_ascii=False)
            for secret in secrets:
                sanitized = sanitized.replace(json.dumps(secret, ensure_ascii=False)[1:-1], "[đã ẩn]")
            message += f" — {sanitized[:500]}"
        raise ValueError(message) from None
    except (URLError, TimeoutError):
        raise ValueError("Không kết nối được Jira. Kiểm tra URL, mạng hoặc VPN của dự án.") from None
    except (ValueError, UnicodeError):
        raise ValueError("Phản hồi từ Jira không phải JSON hợp lệ.") from None
    if not isinstance(data, dict):
        raise ValueError("Cấu trúc JSON Jira không hợp lệ.")
    return data


def resolve_field(fields, names, configured, labels, warnings):
    if configured in fields:
        return configured
    targets = {configured.casefold()} if configured else {label.casefold() for label in labels}
    matches = [key for key, name in names.items()
               if key in fields and key.startswith("customfield_") and name.casefold() in targets]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        warnings.append(f"Nhiều trường khớp {configured or labels[0]}. Hãy cấu hình theo ID trường.")
    elif configured:
        warnings.append(f"Issue thiếu trường đã cấu hình {configured}.")
    return None


def sprint_names(value):
    values = value if isinstance(value, list) else [value]
    result = []
    for item in values:
        if isinstance(item, dict):
            name = item.get("name")
        elif isinstance(item, str):
            match = re.search(r"(?:\[|,)\s*name=(.*?)(?:,\w+=|\]$)", item)
            name = match.group(1) if match else item
        else:
            name = None
        if name:
            result.append(name)
    return result


def display_name(value):
    return (value or {}).get("displayName") or (value or {}).get("name")


def read_issue(args, config):
    base_url = config.get("JIRA_URL", "").rstrip("/")
    if not base_url:
        raise ValueError("Thiếu JIRA_URL. Cấu hình trong .env hoặc môi trường.")
    base = urlsplit(base_url)
    if base.scheme != "https" or not base.hostname or base.username is not None or base.query or base.fragment:
        raise ValueError("JIRA_URL phải là URL HTTPS gốc của Jira.")

    key = issue_key(args.issue.strip(), base_url)
    auth = jira_auth(config)
    opener = build_opener(NoRedirect())
    issue_endpoint = f"{base_url}/rest/api/2/issue"
    issue = fetch_json(opener, f"{issue_endpoint}/{key}?expand=names&fields=*all,-comment", auth)
    key = issue.get("key", "")
    fields = issue.get("fields")
    if not isinstance(key, str) or not ISSUE_KEY.fullmatch(key) or not isinstance(fields, dict):
        raise ValueError("Phản hồi Jira thiếu mã issue hoặc danh sách trường.")

    names = issue.get("names") or {}
    warnings = []
    tfs = resolve_field(fields, names, config.get("JIRA_TFS_FIELD") or args.tfs_field,
                        ("TFS ID", "TFS Work Item ID"), warnings)
    description = resolve_field(fields, names, config.get("JIRA_DESCRIPTION_FIELD") or args.description_field,
                                ("Mô tả nghiệp vụ chi tiết", "Mô tả chi tiết", "Business Description"), warnings)
    ac = resolve_field(fields, names, config.get("JIRA_AC_FIELD", ""),
                       ("Acceptance Criteria", "Tiêu chí chấp nhận", "AC"), warnings)
    sprint = resolve_field(fields, names, "", ("Sprint",), warnings)
    points = resolve_field(fields, names, "", ("Story Points", "Story point estimate"), warnings)

    result = {
        "key": key,
        "type": display_name(fields.get("issuetype")),
        "summary": fields.get("summary"),
        "status": display_name(fields.get("status")),
        "priority": display_name(fields.get("priority")),
        "story_points": fields.get(points),
        "sprint": sprint_names(fields.get(sprint)),
        "assignee": display_name(fields.get("assignee")),
        "reporter": display_name(fields.get("reporter")),
        "tfs_id": fields.get(tfs),
        "url": f"{base_url}/browse/{key}",
        "description": fields.get("description"),
        "description_field": names.get(description, description),
        "custom_description": fields.get(description),
        "acceptance_criteria": fields.get(ac),
        "field_warnings": warnings,
    }

    try:
        page = fetch_json(opener, f"{issue_endpoint}/{key}/comment?orderBy=-created&maxResults={RECENT_LIMIT}", auth)
        comments = page.get("comments")
        if not isinstance(comments, list):
            raise ValueError("Phản hồi Jira thiếu danh sách bình luận.")
        result["comments"] = [
            {"author": display_name(comment.get("author")), "created": comment.get("created"), "body": comment.get("body")}
            for comment in comments[:RECENT_LIMIT]
        ]
    except ValueError as error:
        result["comments_error"] = str(error)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue", help="Jira issue key or browse URL")
    parser.add_argument("--tfs-field", default="", help="TFS ID field from the project config")
    parser.add_argument("--description-field", default="", help="Business description field from the project config")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        result = read_issue(args, project_environment(*LEGACY_CONFIG_PATHS))
    except (OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
