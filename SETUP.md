# Cài bộ skill BA cho dự án

Nếu chỉ cần phân tích nghiệp vụ và viết SRS, hoàn thành **bước 1**. Làm thêm **bước 2** khi lấy yêu cầu từ JIRA và **bước 3** khi tạo hoặc cập nhật PBI trên GitHub. Các ví dụ lệnh dùng Bash. Trên Windows, có thể chạy trong Git Bash tại thư mục gốc của dự án.

## 1. Cài skill cho agent

Nếu mở trực tiếp repo bộ skill, các thư mục đã đúng vị trí. Để sử dụng trên mã nguồn của một dự án khác, chép các thư mục theo bảng dưới đây vào **thư mục gốc của dự án đích**, rồi mở chính dự án đó trong agent.

| Agent | Thư mục cần chép từ repo này | Cách kiểm tra trong một phiên mới |
|---|---|---|
| Claude Code | Chạy script cài trực tiếp các thư mục từ `.agents/skills/` vào `.claude/skills/` của dự án đích. | Gõ `/ba-write-srs`, chọn skill và nhập “Liệt kê bốn mục chính của mẫu SRS”. [Tài liệu Claude Code](https://code.claude.com/docs/en/skills) |
| Codex | Chép 9 thư mục `ba-*` trong `.agents/skills/` vào `.agents/skills/` của dự án đích. | Nhập `$ba-write-srs Liệt kê bốn mục chính của mẫu SRS.` [Tài liệu Codex](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity | Dùng cùng thư mục `.agents/skills/` như Codex. Nếu đã cài cho Codex trong dự án này, mở luôn dự án bằng Antigravity. | Nhập `/ba-write-srs Liệt kê bốn mục chính của mẫu SRS.` [Tài liệu Antigravity](https://antigravity.google/docs/skills/) |

Ví dụ chép từ Git Bash. Chạy trong **dự án đích** và thay giá trị `BUNDLE` bằng đường dẫn đến bản tải về. Tùy chọn `-i` cho phép xem xét khi gặp file trùng tên.

```bash
BUNDLE='/c/duong-dan/ba-skills'
mkdir -p .agents/skills
cp -Ri "$BUNDLE"/.agents/skills/ba-* .agents/skills/
```

### Cài tự động từ URL GitHub

Mở dự án cần cài và dán một trong các câu sau vào khung chat của agent.

```text
Cài skill https://github.com/vietcuong2004/ba-skills.git cho Claude vào dự án này.
Cài skill https://github.com/vietcuong2004/ba-skills.git cho Codex vào dự án này.
Cài skill https://github.com/vietcuong2004/ba-skills.git cho Antigravity vào dự án này.
```

Agent tải repo nguồn vào thư mục tạm, đọc hướng dẫn cài đặt trong bản tải về và chạy script với thư mục gốc dự án đang mở làm đích. Nếu agent chưa biết quy trình, thêm câu “Clone repo vào thư mục tạm, rồi chạy `scripts/install-skills.py` với `--agent` tương ứng và `--target` trỏ tới dự án đang mở.”

Ví dụ chạy trực tiếp từ PowerShell trong thư mục gốc dự án đích, với Git và Python 3.9 trở lên.

```powershell
$bundle = Join-Path ([IO.Path]::GetTempPath()) ("ba-skills-" + [Guid]::NewGuid())
git clone --depth 1 https://github.com/vietcuong2004/ba-skills.git $bundle
if ($LASTEXITCODE -ne 0) { throw "Không tải được repo ba-skills." }
python (Join-Path $bundle 'scripts/install-skills.py') --agent claude --target .
```

Đổi `--agent claude` thành `--agent codex` hoặc `--agent antigravity` để cài vào `.agents/skills/`. Với Claude, script tạo `.claude/skills/`, chép các thư mục đầy đủ và cập nhật đường dẫn gọi chéo sang `.claude/skills/`. Chạy lại để chuyển các file dẫn từ bản cài cũ. Nếu dự án có bản đã chỉnh sửa, script báo các file trùng để bạn xem xét trước khi chạy lại với `--replace`.

Kết quả mong đợi khi gọi thử là bốn mục **Mục đích**, **Yêu cầu nghiệp vụ**, **Giải pháp phần mềm** và **Yêu cầu hiệu năng, bảo mật**. Nếu agent chưa nhận skill, kiểm tra `.claude/skills/ba-write-srs/SKILL.md` cho Claude Code hoặc `.agents/skills/ba-write-srs/SKILL.md` cho Codex và Antigravity. Sau đó mở phiên mới.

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

Dùng [luồng tự động bằng agent](#4-tự-động-cài-và-kết-nối-github-bằng-agent) để giao cho Codex, Antigravity hoặc Claude Code cài skill, kết nối Project có sẵn hoặc tạo Project và Issue mới.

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

## 4. Tự động cài và kết nối GitHub bằng agent

Mở **dự án đích** trong Codex, Antigravity hoặc Claude Code rồi dán một trong các prompt bên dưới vào khung chat. Nếu dự án chưa có bộ skill, đưa đường dẫn đến bản tải về của `ba-skills`. Agent cài theo mục 1 và kiểm tra các đường dẫn trước khi cấu hình GitHub. Nếu dự án đã có skill, agent dùng bản hiện có và giữ các tùy chỉnh của dự án.

### Đăng nhập trên máy hoặc tài khoản mới

Chạy trong terminal mà agent sử dụng. Lệnh đầu mở trình duyệt để đăng nhập, lệnh thứ hai kiểm tra tài khoản GitHub đang hoạt động.

```powershell
gh auth login --hostname github.com --web --scopes project
gh auth status --hostname github.com
```

### Luồng tự động gồm 6 bước

1. **Kiểm tra CLI và quyền.** Chạy `gh --version` và `gh auth status --hostname github.com`. Với phiên xác thực OAuth của GitHub CLI, kiểm tra scope `repo` và `project` cho luồng đầy đủ. Nếu thiếu `project`, dừng phần cấu hình GitHub và yêu cầu người dùng chạy `gh auth refresh -h github.com -s project`. Nếu dùng token do tổ chức cấp, kiểm tra quyền thực tế trên repository và Project đích. [Xác thực API Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects)
2. **Xác định repository và bật Issues.** Đọc `git remote -v` và đối chiếu `gh repo view OWNER/REPO --json nameWithOwner,hasIssuesEnabled`. Khi đã xác minh GitHub chuyển hướng do đổi tên, cập nhật `origin` về URL mới và giữ giao thức SSH hoặc HTTPS đang dùng. Nếu repo người dùng chỉ định khác remote hiện tại, hỏi trước khi đổi. Khi Issues đang tắt và tài khoản có quyền quản trị, bật bằng `gh repo edit OWNER/REPO --enable-issues`.
3. **Chọn hoặc tạo Project và kiểm tra trường.** Dùng `gh project list --owner OWNER` để tìm Project, hoặc `gh project view N --owner OWNER --format json` nếu đã biết số. Nếu có nhiều lựa chọn, hỏi người dùng chọn. Khi được yêu cầu tạo mới, chạy `gh project create --owner OWNER --title "Tên Project" --format json` và dùng số Project trả về. Chạy `gh project field-list N --owner OWNER --format json` để kiểm tra trường. Nếu thiếu `Iteration`, dùng GraphQL `createProjectV2Field` với `dataType: ITERATION` và `iterationConfiguration`. Truyền tên, ngày bắt đầu và thời lượng của từng sprint, ví dụ ba sprint 14 ngày có ngày bắt đầu lệch nhau 14 ngày. Kiểm tra schema của máy chủ trước khi gọi. Nếu máy chủ chưa hỗ trợ cấu hình này qua API, cung cấp link Project và hướng dẫn bổ sung trường trong giao diện theo mục 3. Giữ lịch đã có. Nếu thiếu `Priority`, tạo trường kiểu Number hoặc Single select theo quy ước đã chọn. Với Single select, đọc đúng option ID cho các mức, chẳng hạn `1 → High, 2 → Medium, 3/4 → Low` nếu đó là quy ước của dự án. [Lệnh tạo Project](https://cli.github.com/manual/gh_project_create) · [Schema GraphQL Projects](https://docs.github.com/en/graphql/reference/projects)
4. **Chuẩn bị nhãn và biểu mẫu Issue.** Dùng `gh label list --repo OWNER/REPO` và tạo nhãn còn thiếu bằng `gh label create`. Tạo `PBI`, `BA` và các nhãn khác khi dự án yêu cầu. Tạo hoặc bổ sung `.github/ISSUE_TEMPLATE/pbi.yml` với nhãn mặc định `PBI` và bốn ô `textarea` có ID riêng theo mẫu SRS, gồm **1. Mục đích**, **2. Yêu cầu nghiệp vụ**, **3. Giải pháp phần mềm và chức năng/nghiệp vụ bị ảnh hưởng**, **4. Yêu cầu hiệu năng, bảo mật**. Biểu mẫu xuất hiện trên GitHub sau khi file có mặt ở nhánh mặc định. [Cú pháp GitHub Issue Forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms)
5. **Lưu cấu hình trong ba skill cục bộ.** Cập nhật bộ skill đang dùng trong dự án đích, tại `.claude/skills/` cho Claude Code hoặc `.agents/skills/` cho Codex và Antigravity. Đặt `REPO`, `PROJECT_OWNER`, `PROJECT_NUMBER`, nhãn `PBI` và ánh xạ Priority trong `ba-insert-pbi/SKILL.md`. Gắn nhãn trong payload tạo Issue bằng `-f 'labels[]=PBI'` trong mảng `issue_fields`, vì Issue tạo bằng API dùng payload của skill. Đặt `REPO` mặc định trong `ba-update-pbi/SKILL.md` và `ba-full-pbi/SKILL.md` để xử lý đầu vào chỉ có số Issue. Nếu người dùng cung cấp URL hoặc `owner/repo#number`, dùng repository trong đầu vào đó. Hai skill này đọc hoặc cập nhật mô tả của Issue hiện có nên cấu hình Project và nhãn được dùng ở bước tạo.
6. **Xác minh đầu-cuối.** Kiểm tra lại `git remote -v`, `gh repo view`, `gh project field-list`, danh sách sprint, ánh xạ Priority và nhãn. Kiểm tra cú pháp biểu mẫu cùng giá trị mặc định trong ba skill. Nếu prompt yêu cầu tạo Issue, chạy luồng `ba-insert-pbi`, hiển thị bản xem trước rồi chờ xác nhận của BA. Sau khi tạo, đọc lại Issue và item của Project để xác nhận nhãn, Iteration và Priority. Nếu Issue đã tạo mà gán Project hoặc trường thất bại, dùng lại Issue đó để hoàn tất. Báo URL Project, URL Issue nếu có, các file đã sửa và bước còn thiếu nếu gặp lỗi.

### Prompt A — Kết nối Project đã biết

```text
Hãy đọc mục 4 trong SETUP.md của bộ ba-skills và thực hiện luồng 6 bước trong dự án đang mở. Nếu chưa có skill, cài từ <đường dẫn ba-skills> cho <Codex / Antigravity / Claude Code>.

Repository: <owner>/<repo>
GitHub Project: #<số> của <project-owner>
Iteration nếu thiếu: Sprint 01 bắt đầu <YYYY-MM-DD>, chu kỳ 14 ngày, tạo ba sprint.
Priority: 1 → High, 2 → Medium, 3/4 → Low với Single select, hoặc dùng số 1–4 với Number.

Chuẩn bị nhãn PBI, BA, biểu mẫu Issue bốn mục SRS và cấu hình mặc định cho ba skill PBI. Xác minh kết quả và trả link Project. Dừng sau khi hoàn tất cấu hình.
```

### Prompt B — Tự dò dự án

```text
Hãy đọc mục 4 trong SETUP.md của bộ ba-skills và tự dò repository từ git remote của dự án đang mở. Nếu chưa có skill, cài từ <đường dẫn ba-skills> cho agent đang dùng. Liệt kê các GitHub Project truy cập được và hỏi tôi chọn nếu có nhiều Project hoặc chưa có Project phù hợp. Khi đã xác định Project, hoàn tất luồng 6 bước, chuẩn bị nhãn PBI và biểu mẫu Issue, ghi cấu hình mặc định và báo kết quả. Hỏi tôi ngày bắt đầu nếu cần tạo lịch sprint mới.
```

### Prompt C — Tạo Project mới và Issue đầu tiên

```text
Hãy đọc mục 4 trong SETUP.md của bộ ba-skills. Nếu chưa có skill, cài từ <đường dẫn ba-skills> cho agent đang dùng. Thiết lập GitHub cho <owner>/<repo> và tạo một Project mới tên <tên Project> thuộc <project-owner>.

Tạo trường Iteration với ba sprint 14 ngày, bắt đầu từ <YYYY-MM-DD>, đặt tên Sprint 01 đến Sprint 03. Tạo Priority kiểu Number và nhãn PBI, BA. Lưu cấu hình Project mới vào các skill theo luồng 6 bước.

Sau khi thiết lập xong, dùng ba-insert-pbi chuẩn bị Issue <tiêu đề>, lấy mô tả từ <đường dẫn file SRS hoặc nội dung yêu cầu>, gán Sprint 01 và ưu tiên 2. Hiển thị bản xem trước để tôi xác nhận. Sau khi tạo Issue, kiểm tra nó đã nằm trong đúng Project và gửi lại hai URL.
```
