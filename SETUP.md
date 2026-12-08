# Cài bộ skill BA cho dự án

Nếu chỉ cần phân tích nghiệp vụ và viết SRS, hoàn thành **bước 1**. Làm thêm **bước 2** khi lấy yêu cầu từ JIRA và **bước 3** khi tạo hoặc cập nhật PBI trên GitHub. Các ví dụ lệnh dùng Bash. Trên Windows, có thể chạy trong Git Bash tại thư mục gốc của dự án.

## 1. Cài skill cho agent

Nếu mở trực tiếp repo bộ skill, các thư mục đã đúng vị trí. Để sử dụng trên mã nguồn của một dự án khác, chép các thư mục theo bảng dưới đây vào **thư mục gốc của dự án đích**, rồi mở chính dự án đó trong agent.

| Agent | Thư mục cần chép từ repo này | Cách kiểm tra trong một phiên mới |
|---|---|---|
| Claude Code | Chép 9 thư mục `ba-*` trong `.agents/skills/` **và** 9 thư mục cùng tên trong `.claude/skills/`. Giữ nguyên hai đường dẫn vì các file của Claude dẫn về bản đầy đủ. | Gõ `/ba-write-srs`, chọn skill và nhập “Liệt kê bốn mục chính của mẫu SRS”. [Tài liệu Claude Code](https://code.claude.com/docs/en/skills) |
| Codex | Chép 9 thư mục `ba-*` trong `.agents/skills/` vào `.agents/skills/` của dự án đích. | Nhập `$ba-write-srs Liệt kê bốn mục chính của mẫu SRS.` [Tài liệu Codex](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity | Dùng cùng thư mục `.agents/skills/` như Codex. Nếu đã cài cho Codex trong dự án này, mở luôn dự án bằng Antigravity. | Nhập `/ba-write-srs Liệt kê bốn mục chính của mẫu SRS.` [Tài liệu Antigravity](https://antigravity.google/docs/skills/) |

Ví dụ chép từ Git Bash. Chạy trong **dự án đích** và thay giá trị `BUNDLE` bằng đường dẫn đến bản tải về. Tùy chọn `-i` cho phép xem xét khi gặp file trùng tên.

```bash
BUNDLE='/c/duong-dan/ba-skills'
mkdir -p .agents/skills
cp -Ri "$BUNDLE"/.agents/skills/ba-* .agents/skills/

# Chạy thêm nếu dùng Claude Code
mkdir -p .claude/skills
cp -Ri "$BUNDLE"/.claude/skills/ba-* .claude/skills/
```

Kết quả mong đợi khi gọi thử là bốn mục **Mục đích**, **Yêu cầu nghiệp vụ**, **Giải pháp phần mềm** và **Yêu cầu hiệu năng, bảo mật**. Nếu agent chưa nhận skill, kiểm tra dự án đang mở có file `.agents/skills/ba-write-srs/SKILL.md`; với Claude Code kiểm tra thêm `.claude/skills/ba-write-srs/SKILL.md`. Sau đó mở phiên mới.

## 2. Kết nối JIRA cho `ba-jira`

### Chọn endpoint và thông tin đăng nhập

| Môi trường | Cấu hình trong dự án đích |
|---|---|
| Jira Data Center | Skill đang gọi `GET /rest/api/2/search`. Dùng URL gốc của Jira, gồm cả tiền tố như `/jira` nếu có. Cấu hình hiện tại dùng Basic Auth với `tên-đăng-nhập:mật-khẩu` khi quản trị viên cho phép. Nếu tổ chức chỉ cấp PAT dạng Bearer, cần đổi phần xác thực trong hai lệnh curl của skill sang Bearer. [Xác thực Jira Data Center](https://developer.atlassian.com/server/jira/platform/basic-authentication/) |
| Jira Cloud | Dùng `email-Atlassian:API-token`. Với token không có scope, dùng URL site dạng `https://ten-site.atlassian.net`. Với token có scope, dùng `https://api.atlassian.com/ex/jira/<cloudId>` và cấp quyền đọc cho các API sử dụng. Trong bản skill của **dự án đích**, đổi các URL tìm kiếm từ `/rest/api/2/search?` sang `/rest/api/2/search/jql?`, gồm cả lệnh thử lại. Các link để BA mở trên trình duyệt vẫn dùng URL site. [API token của Atlassian](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) · [API tìm kiếm Jira Cloud](https://developer.atlassian.com/cloud/jira/platform/rest/v2/api-group-issue-search/) |

### Khai báo cấu hình

1. Dùng tài khoản có quyền xem bộ lọc đã lưu, dự án và các issue cần đọc. Mở bộ lọc trong Jira bằng chính tài khoản đó để lấy ID và xác nhận kết quả.
2. Skill hiện dùng filter `29384` và trường ghi chú `customfield_10206`. Nếu dự án dùng giá trị khác, thay các lần xuất hiện tương ứng trong [ba-jira/SKILL.md](.agents/skills/ba-jira/SKILL.md). Có thể tra ID trường qua `GET /rest/api/2/field`. Khi trường ghi chú rỗng, skill đọc bình luận cuối.
3. Trong dự án đích, thêm dòng `/.agents/jira.env` vào `.gitignore` trước khi lưu thông tin đăng nhập. Tạo `.agents/jira.env` ở dạng UTF-8 với xuống dòng LF, mỗi biến một dòng như ví dụ. Điền giá trị thật cục bộ. Skill cũng chấp nhận hai biến này từ môi trường của tiến trình agent.

```dotenv
JIRA_URL='https://jira.example.org'
JIRA_CRED='tai-khoan:thong-tin-xac-thuc'
```

### Kiểm tra bằng truy vấn đọc

Chạy ở gốc dự án. Đổi đường dẫn tìm kiếm theo bảng trên, cùng ID filter và trường ghi chú theo dự án. Phép thử đầu xác nhận tài khoản đã đăng nhập; phép thử sau xác nhận filter truy cập được.

```bash
source .agents/jira.env
curl -fsS -u "$JIRA_CRED" "$JIRA_URL/rest/api/2/myself"

SEARCH_PATH='/rest/api/2/search'  # Jira Cloud: /rest/api/2/search/jql
curl -fsS -u "$JIRA_CRED" --get "$JIRA_URL$SEARCH_PATH" \
  --data-urlencode 'jql=filter=29384' \
  --data-urlencode 'fields=key,summary,customfield_10206,comment,status' \
  --data-urlencode 'maxResults=1'
```

Kết quả tìm kiếm có mảng `issues`. Mảng rỗng có thể do bộ lọc chưa có kết quả đối với tài khoản này. Với lỗi `401`, kiểm tra cặp tài khoản và thông tin xác thực. Với lỗi filter, kiểm tra ID và quyền chia sẻ. Khi truy vấn đã chạy được, gọi `ba-jira` với yêu cầu “Lấy danh sách yêu cầu và chờ tôi chọn mã”.

## 3. Kết nối GitHub Issues và GitHub Projects

### Chuẩn bị repository và Project

1. Trong repository sẽ chứa PBI, vào **Settings → General → Features**, bật **Issues**. Tài khoản chạy agent cần xem được repository và có quyền tạo, bình luận hoặc sửa Issue theo thao tác muốn dùng. Khi cập nhật PBI có sẵn, lấy số từ URL `github.com/OWNER/REPO/issues/42`, ví dụ `OWNER/REPO#42`.
2. Để dùng `ba-insert-pbi`, mở **Projects** của tổ chức hoặc tài khoản cá nhân, chọn một Project hiện có hoặc **New project** để tạo. Cấp tài khoản chạy agent quyền ghi trên Project đó. Ghi lại chủ sở hữu và số cuối URL Project. Ví dụ `github.com/orgs/example-team/projects/7` có chủ sở hữu `example-team` và số `7`. [Tạo GitHub Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project)
3. Trong bảng của Project, dùng nút **+** ở cuối hàng tiêu đề để tạo hoặc chọn hai trường dưới đây. [Trường Iteration của GitHub](https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-iteration-fields)

| Trường | Kiểu và giá trị cần có |
|---|---|
| `Iteration` | Chọn kiểu **Iteration**, tạo sprint có tên và ngày bắt đầu, ví dụ `Sprint 01`. BA dùng đúng tên này khi tạo PBI. |
| `Priority` | Chọn **Number** để dùng trực tiếp mức 1–4 hoặc **Single select** với các lựa chọn tương ứng. Nếu đang dùng nhãn riêng, cung cấp ánh xạ các mức cho agent. Skill mặc định dùng mức 2. |

### Đăng nhập và chọn đúng đích

Cài GitHub CLI (`gh`) trong môi trường mà agent dùng để chạy lệnh. Đăng nhập bằng trình duyệt. Tùy chọn `project` cho phép CLI thao tác với Project trong phạm vi quyền của tài khoản. Nếu đã đăng nhập, dùng `gh auth refresh -h github.com -s project` để bổ sung scope khi cần. [Cài GitHub CLI](https://cli.github.com/) · [Xác thực để quản lý Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects)

```bash
gh auth login --hostname github.com --web --scopes project
gh auth status --hostname github.com
```

Thay ba giá trị ví dụ bằng thông tin thật. Nếu agent được mở từ IDE và không kế thừa biến của terminal, cung cấp **repository, chủ sở hữu Project và số Project** ngay trong prompt. Skill tra ID nội bộ của Project, trường và sprint khi chạy.

```bash
export REPO='example-team/example-app'
export PROJECT_OWNER='example-team'
export PROJECT_NUMBER='7'

gh repo view "$REPO" --json nameWithOwner,hasIssuesEnabled
gh issue list --repo "$REPO" --limit 1
gh project view "$PROJECT_NUMBER" --owner "$PROJECT_OWNER" --format json
gh project field-list "$PROJECT_NUMBER" --owner "$PROJECT_OWNER"
```

Kiểm tra `hasIssuesEnabled` là `true`, Project có đúng tên và danh sách trường có `Iteration`, `Priority`. Repository mới có thể chưa có Issue nào. Các lệnh trên kiểm tra quyền đọc; quyền ghi được kiểm tra khi thực hiện thao tác tạo hoặc cập nhật đã xác nhận.

### Dùng thử từ agent

| Nhu cầu | Prompt mẫu sau tên skill | Kết quả cần thấy |
|---|---|---|
| Tạo PBI với `ba-insert-pbi` | “Tạo PBI ‘Bổ sung bộ lọc’ trong `example-team/example-app`, Project 7 của `example-team`, sprint `Sprint 01`, ưu tiên 2. Dùng file SRS tôi cung cấp. Cho tôi xem trước.” | Kiểm tra repository, Project và sprint trên bản xem trước. Chọn **N** để dừng thử hoặc **Y** để tạo Issue và thêm vào Project. |
| Cập nhật PBI với `ba-update-pbi` | “Cập nhật mô tả `example-team/example-app#42` từ file SRS tôi cung cấp. Hiển thị nội dung trước khi ghi.” | Agent đọc đúng Issue và hiển thị mô tả mới để BA xác nhận. Luồng này chỉ cần quyền thích hợp trên Issue. |

Nếu CLI đọc được Issue nhưng không thấy Project, kiểm tra riêng `PROJECT_OWNER`, `PROJECT_NUMBER`, scope và quyền trên Project. Nếu Issue đã tạo nhưng chưa gán được sprint hoặc ưu tiên, dùng lại số Issue đã trả về để hoàn tất phần còn thiếu.
