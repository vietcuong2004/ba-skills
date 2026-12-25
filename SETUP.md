# Cài bộ skill BA cho dự án

Nếu chỉ cần phân tích nghiệp vụ và viết SRS, hoàn thành **mục 1**. Nếu dùng Jira cho YCPT, xem **mục 2**. Nếu dùng GitHub để theo dõi PBI, xem **mục 3** hoặc dùng prompt tự động ở **mục 4**. Nếu tạm dùng GitHub thay Jira cho cả luồng YCPT → PBI, xem [mục 5 để cấu hình hai Project](#5-thiết-lập-và-vận-hành-hai-project-ycpt-và-ba-pbi). Các ví dụ Bash có thể chạy bằng Git Bash trên Windows.

## 1. Cài skill cho agent

Nếu mở trực tiếp repo bộ skill, các thư mục đã đúng vị trí. Để sử dụng trên mã nguồn của một dự án khác, chép các thư mục theo bảng dưới đây vào **thư mục gốc của dự án đích**, rồi mở chính dự án đó trong agent.

| Agent | Thư mục cần chép từ repo này | Cách kiểm tra trong một phiên mới |
|---|---|---|
| Claude Code | Chạy script cài trực tiếp các thư mục từ `.agents/skills/` vào `.claude/skills/` của dự án đích. | Gõ `/ba-write-srs`, chọn skill và nhập “Liệt kê bốn mục chính của mẫu SRS”. [Tài liệu Claude Code](https://code.claude.com/docs/en/skills) |
| Codex | Chép các thư mục `ba-*`, `misa-jira` và `_shared` trong `.agents/skills/` vào `.agents/skills/` của dự án đích. | Nhập `$ba-write-srs Liệt kê bốn mục chính của mẫu SRS.` [Tài liệu Codex](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity | Dùng cùng thư mục `.agents/skills/` như Codex. Nếu đã cài cho Codex trong dự án này, mở luôn dự án bằng Antigravity. | Nhập `/ba-write-srs Liệt kê bốn mục chính của mẫu SRS.` [Tài liệu Antigravity](https://antigravity.google/docs/skills/) |

Ví dụ chép từ Git Bash. Chạy trong **dự án đích** và thay giá trị `BUNDLE` bằng đường dẫn đến bản tải về. Tùy chọn `-i` cho phép xem xét khi gặp file trùng tên.

```bash
BUNDLE='/c/duong-dan/ba-skills'
mkdir -p .agents/skills
cp -Ri "$BUNDLE"/.agents/skills/{ba-*,misa-jira,_shared} .agents/skills/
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

### Cấu hình dùng chung trong `.env`

Tạo `.env` ở gốc dự án đích từ [`.env.example`](.env.example), giữ các giá trị dự án đã có và thêm `/.env` vào `.gitignore` trước khi điền thông tin xác thực. Dùng UTF-8, mỗi dòng một khai báo `KEY=value`. Đặt ghi chú trên dòng riêng bắt đầu bằng `#`. Các biến đã đặt trong môi trường chạy được ưu tiên. Với dự án từng dùng `jira-tfs.env` hoặc `.agents/jira.env`, chuyển các key Jira cần dùng sang `.env`.

`misa-jira` tự đọc `.env`. Các ví dụ Bash của skill Jira và GitHub có thể chạy trong shell mở bằng `python .agents/skills/_shared/project_env.py -- bash`. Với Claude Code, dùng `.claude/skills/_shared/project_env.py`. GitHub CLI tiếp tục dùng phiên `gh auth login` đã có.

## 2. Kết nối Jira cho `ba-jira`

Dùng cùng một bản [ba-jira](.agents/skills/ba-jira/SKILL.md) cho các dự án. Mỗi dự án khai báo kết nối, tiêu chí lọc và trường ghi chú riêng trong `.env` ở gốc dự án hoặc môi trường chạy.

### Chọn loại Jira và cách xác thực

| Môi trường | Cấu hình |
|---|---|
| Jira Cloud | Đặt `JIRA_KIND=cloud` và dùng `JIRA_CRED='email-Atlassian:API-token'`. Với token không có scope, dùng URL site làm `JIRA_URL`. Với token có scope, dùng `JIRA_URL='https://api.atlassian.com/ex/jira/<cloudId>'` và đặt `JIRA_WEB_URL` thành URL site. Tài khoản/token cần quyền đọc các yêu cầu, bộ lọc và trường được dùng. [API token Atlassian](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) · [API tìm kiếm Jira Cloud](https://developer.atlassian.com/cloud/jira/platform/rest/v2/api-group-issue-search/) |
| Jira Data Center | Đặt `JIRA_KIND=data-center` và dùng URL Jira, gồm cả tiền tố như `/jira` nếu có. Dùng `JIRA_PAT` cho PAT Bearer hoặc `JIRA_CRED='tài-khoản:mật-khẩu'` nếu quản trị viên cho phép Basic Auth. Khi có cả hai biến, skill dùng PAT. Tên cũ `JIRA_TOKEN` vẫn được hỗ trợ. [Xác thực Jira Data Center](https://developer.atlassian.com/server/jira/platform/basic-authentication/) |

### Cấu hình bộ lọc, ghi chú và quy tắc review

1. Dùng tài khoản có quyền xem Issue và bộ lọc. Mở bộ lọc bằng tài khoản đó để xác nhận kết quả và lấy ID. Có thể dùng JQL của dự án thay bộ lọc đã lưu. Chọn tiêu chí thể hiện **YCPT đã làm rõ nhưng chưa có giải pháp**.
2. Trong `.env` tại gốc dự án đích, điền các biến Jira theo môi trường đang dùng. Giữ thông tin xác thực tại máy chạy agent.
3. Dùng `JIRA_NOTES_FIELD` nếu dự án có trường ghi chú riêng. Tra ID trong Jira hoặc qua `GET /rest/api/2/field`. Khi chưa khai báo trường hoặc giá trị rỗng, skill đọc mô tả Issue, rồi tới bình luận cuối khi cần. Đặt `BA_QUALITY_RULES_FILE` nếu dự án có quy tắc review riêng.

Ví dụ cho Jira Cloud dùng token không có scope. Thay các giá trị bằng cấu hình của dự án.

```dotenv
JIRA_KIND='cloud'
JIRA_URL='https://example-team.atlassian.net'
JIRA_CRED='ba@example.org:YOUR_API_TOKEN'
JIRA_FILTER_ID='12345'
# JIRA_JQL='project = DEMO AND status = "Đã làm rõ" AND (labels IS EMPTY OR labels NOT IN ("co-giai-phap"))'
# JIRA_NOTES_FIELD='customfield_12345'
# BA_QUALITY_RULES_FILE='docs/ba-quality-rules.md'
```

Với Data Center dùng PAT, đặt `JIRA_KIND='data-center'`, URL tương ứng và `JIRA_PAT='YOUR_PAT'`. Với Cloud dùng token có scope, giữ Basic Auth qua `JIRA_CRED` và điền URL API Gateway cùng URL site như bảng trên. Nếu đặt cả `JIRA_JQL` và `JIRA_FILTER_ID`, skill dùng JQL. Khi cần đổi tiêu chí cho một lần chạy, cung cấp JQL hoặc ID bộ lọc ngay trong prompt.

### Kiểm tra từ agent

Gọi `/ba-jira` trong Claude Code hoặc Antigravity, hoặc `$ba-jira` trong Codex, rồi nhập “Dùng cấu hình Jira của dự án, lấy danh sách YCPT đã làm rõ và chưa có giải pháp. Hiển thị danh sách và chờ tôi chọn mã.”

Skill chọn endpoint theo `JIRA_KIND` và đọc đủ các trang trước khi báo tổng số. Đối chiếu kết quả với bộ lọc chạy trên Jira bằng cùng tài khoản. Nếu gặp `401` hoặc `403`, kiểm tra xác thực và quyền truy cập. Nếu Jira trả mảng `issues` rỗng, kiểm tra tiêu chí JQL và quyền xem dự án.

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

Các prompt A–C trong mục này cấu hình **Project BA-PBI**. Nếu cần tạo thêm Project **YCPT** để thay Jira, dùng prompt ở mục 5.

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
5. **Lưu cấu hình dự án trong `.env`.** Điền `REPO`, `PROJECT_OWNER`, `PROJECT_NUMBER` và `PBI_LABELS=PBI`. Với Priority kiểu Single Select, điền tên option theo từng mức vào `PBI_PRIORITY_OPTION_1` đến `PBI_PRIORITY_OPTION_4`. Đặt `PBI_DEFAULT_PRIORITY` theo quy ước dự án. `ba-update-pbi` và `ba-full-pbi` dùng `REPO` khi đầu vào chỉ có số Issue.
6. **Xác minh đầu-cuối.** Kiểm tra lại `git remote -v`, `gh repo view`, `gh project field-list`, danh sách sprint, ánh xạ Priority và nhãn. Kiểm tra cú pháp biểu mẫu cùng cấu hình `.env`. Nếu prompt yêu cầu tạo Issue, chạy luồng `ba-insert-pbi`, hiển thị bản xem trước rồi chờ xác nhận của BA. Sau khi tạo, đọc lại Issue và item của Project để xác nhận nhãn, Iteration và Priority. Nếu Issue đã tạo mà gán Project hoặc trường thất bại, dùng lại Issue đó để hoàn tất. Báo URL Project, URL Issue nếu có, các file đã sửa và bước còn thiếu nếu gặp lỗi.

### Prompt A — Kết nối Project đã biết

```text
Hãy đọc mục 4 trong SETUP.md của bộ ba-skills và thực hiện luồng 6 bước trong dự án đang mở. Nếu chưa có skill, cài từ <đường dẫn ba-skills> cho <Codex / Antigravity / Claude Code>.

Repository: <owner>/<repo>
GitHub Project: #<số> của <project-owner>
Iteration nếu thiếu: Sprint 01 bắt đầu <YYYY-MM-DD>, chu kỳ 14 ngày, tạo ba sprint.
Priority: 1 → High, 2 → Medium, 3/4 → Low với Single select, hoặc dùng số 1–4 với Number.

Chuẩn bị nhãn PBI, BA, biểu mẫu Issue bốn mục SRS và lưu cấu hình PBI trong .env. Xác minh kết quả và trả link Project. Dừng sau khi hoàn tất cấu hình.
```

### Prompt B — Tự dò dự án

```text
Hãy đọc mục 4 trong SETUP.md của bộ ba-skills và tự dò repository từ git remote của dự án đang mở. Nếu chưa có skill, cài từ <đường dẫn ba-skills> cho agent đang dùng. Liệt kê các GitHub Project truy cập được và hỏi tôi chọn nếu có nhiều Project hoặc chưa có Project phù hợp. Khi đã xác định Project, hoàn tất luồng 6 bước, chuẩn bị nhãn PBI và biểu mẫu Issue, ghi cấu hình mặc định và báo kết quả. Hỏi tôi ngày bắt đầu nếu cần tạo lịch sprint mới.
```

### Prompt C — Tạo Project mới và Issue đầu tiên

```text
Hãy đọc mục 4 trong SETUP.md của bộ ba-skills. Nếu chưa có skill, cài từ <đường dẫn ba-skills> cho agent đang dùng. Thiết lập GitHub cho <owner>/<repo> và tạo một Project mới tên <tên Project> thuộc <project-owner>.

Tạo trường Iteration với ba sprint 14 ngày, bắt đầu từ <YYYY-MM-DD>, đặt tên Sprint 01 đến Sprint 03. Tạo Priority kiểu Number và nhãn PBI, BA. Lưu cấu hình Project mới vào .env theo luồng 6 bước.

Sau khi thiết lập xong, dùng ba-insert-pbi chuẩn bị Issue <tiêu đề>, lấy mô tả từ <đường dẫn file SRS hoặc nội dung yêu cầu>, gán Sprint 01 và ưu tiên 2. Hiển thị bản xem trước để tôi xác nhận. Sau khi tạo Issue, kiểm tra nó đã nằm trong đúng Project và gửi lại hai URL.
```

## 5. Trường hợp không có tài khoản JIRA: Thay bằng Github Project - Thiết lập và vận hành hai Project "YCPT" và "BA-PBI"

### 5.1. Tạo hoặc chọn hai Project

1. Cài bộ skill theo mục 1. Kiểm tra dự án đích có `ba-github-ycpt/SKILL.md` trong thư mục skill của agent. Bật Issues trên repository sẽ chứa YCPT và PBI, rồi xác thực `gh` theo mục 3. Agent cần quyền đọc Project YCPT và repository để phân tích yêu cầu. Tài khoản tạo PBI cần thêm quyền tạo Issue và ghi vào BA-PBI.
2. Trong **Projects** của tài khoản hoặc tổ chức sở hữu repository, tạo hai Project **YCPT** và **BA-PBI** hoặc dùng lại hai Project đã có. Có thể tạo bằng nút **New project** hoặc lệnh ở dưới. Ghi lại URL và số thực tế của từng Project. [Tạo GitHub Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project)
3. Vào **Projects → Link a project** ở repository để thêm hai Project vào danh sách của repo. Trong **Settings** của mỗi Project, chọn cùng repository ở **Default repository** nếu muốn Issues tạo từ giao diện Project tự vào repo đó. Người dùng vẫn cần quyền xem từng Project. [Liên kết và chọn repository mặc định](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-your-project/adding-your-project-to-a-repository)

```bash
PROJECT_OWNER='example-team'
gh project list --owner "$PROJECT_OWNER"

# Chỉ chạy lệnh tạo tương ứng khi chưa có Project dùng được.
gh project create --owner "$PROJECT_OWNER" --title 'YCPT' --format json
gh project create --owner "$PROJECT_OWNER" --title 'BA-PBI' --format json
```

### 5.2. Cấu hình trường, nhãn và view

Tạo nhãn `YCPT`, `Đã có giải pháp` và `PBI` trong repository qua **Issues → Labels**. Dùng nhãn `YCPT` trên Issue yêu cầu gốc và `PBI` trên Issue triển khai. Các trạng thái dưới đây là quy ước mẫu. Nếu team đã có cách đặt tên riêng, dùng tên thực tế trong view và prompt.

| Project | Trường và trạng thái mẫu | View cần lưu |
|---|---|---|
| **YCPT** | `Status` gồm `Mới`, `Cần làm rõ`, `Đã làm rõ`, `Đã bàn giao`. Dùng nhãn `Đã có giải pháp` sau khi BA duyệt giải pháp. | **Chờ phân tích** lọc `is:issue is:open label:YCPT status:"Đã làm rõ" -label:"Đã có giải pháp"`. **Toàn bộ YCPT** lọc `label:YCPT` và nhóm theo `Status`. |
| **BA-PBI** | `Status` gồm `Todo`, `In Progress`, `Done`. Thêm `Iteration` kiểu **Iteration** để tạo `Round 01`, `Round 02` theo lịch của nhóm. Dùng `Priority` kiểu **Number** với mức 1–4 hoặc **Single select** với ánh xạ đã thống nhất. Hiển thị thêm `Assignees`. | **Backlog** lọc `label:PBI no:iteration`. **Round hiện tại** lọc `label:PBI iteration:@current` và nhóm theo `Status`. **Theo Round** dùng bảng nhóm theo `Iteration`. |

Trong mỗi Project, mở view dạng bảng hoặc board, nhập bộ lọc ở thanh lọc và lưu view. Có thể thêm `repo:OWNER/REPO` vào bộ lọc nếu Project chứa Issues từ nhiều repository. [Bộ lọc Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects)

Nếu muốn YCPT tự vào Project, mở **Workflows → Auto-add to project** của YCPT, chọn repository và dùng `is:issue label:YCPT`. Với YCPT đã tồn tại, thêm các Issue vào Project một lần. Skill `ba-insert-pbi` tự thêm PBI vào Project đích, còn PBI tạo thủ công có thể được thêm từ **Projects** trên chính Issue. [Tự động thêm item](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically)

### 5.3. Gọi skill với đúng Project

Nếu nhóm chọn dùng một Project, dùng cùng URL cho nguồn YCPT và đích PBI. Lưu hai nhóm view với nhãn riêng và giữ các trường `Iteration`, `Priority` để theo dõi PBI.

| Thao tác | Cấu hình dùng khi gọi |
|---|---|
| Đọc đầu vào với `ba-github-ycpt` | Đặt `YCPT_PROJECT_OWNER`, `YCPT_PROJECT_NUMBER` và `YCPT_QUERY` trong `.env`, hoặc truyền **URL Project YCPT** và tiêu chí cho lần chạy. |
| Tạo PBI với `ba-insert-pbi` | Trong `.env`, đặt `REPO` là repository chứa Issues. Đặt `PROJECT_OWNER` và `PROJECT_NUMBER` theo **BA-PBI**, cùng `PBI_LABELS=PBI`. Dùng Round BA chọn trong trường `Iteration`. |
| Đọc hoặc cập nhật PBI với `ba-full-pbi` hoặc `ba-update-pbi` | Truyền URL Issue PBI hoặc mã đầy đủ như `example-team/example-app#51`. |

Xác minh bằng lệnh đọc. Thay các giá trị ví dụ bằng thông tin của dự án.

```bash
REPO='example-team/example-app'
PROJECT_OWNER='example-team'
YCPT_PROJECT_NUMBER=12
PBI_PROJECT_NUMBER=13
YCPT_QUERY='is:issue is:open label:YCPT status:"Đã làm rõ" -label:"Đã có giải pháp"'

gh repo view "$REPO" --json nameWithOwner,hasIssuesEnabled
gh project view "$YCPT_PROJECT_NUMBER" --owner "$PROJECT_OWNER" --format json
gh project field-list "$PBI_PROJECT_NUMBER" --owner "$PROJECT_OWNER" --format json
gh project item-list "$YCPT_PROJECT_NUMBER" --owner "$PROJECT_OWNER" --query "$YCPT_QUERY" --limit 20 --format json
```

Kiểm tra Project đầu tiên có tên **YCPT** và BA-PBI có đủ `Iteration` và `Priority`. So sánh kết quả truy vấn thử với các Issue đang hiện trong view **Chờ phân tích**. Nếu CLI hoặc máy chủ chưa hỗ trợ `--query`, dùng view trên GitHub để đối chiếu và dùng cách đọc qua GraphQL trong skill. [Lệnh liệt kê item của Project](https://cli.github.com/manual/gh_project_item-list)

### 5.4. Theo dõi từ yêu cầu đến Round

| Giai đoạn | Người thực hiện và thao tác | Theo dõi ở đâu |
|---|---|---|
| Tiếp nhận | Người gửi tạo Issue có nhãn `YCPT`, mô tả vấn đề, đối tượng và kết quả mong muốn. BA kiểm tra Issue đã vào Project. | **YCPT → Toàn bộ YCPT** |
| Làm rõ | BA ghi nội dung xác nhận vào mô tả hoặc bình luận và đặt trạng thái `Đã làm rõ` khi đủ thông tin. | **YCPT → Chờ phân tích** |
| Phân tích và duyệt | BA chạy `ba-github-ycpt`, chọn mã, đọc giải pháp sơ bộ tại `.agents/ycpt/` và tiếp tục đến SRS nếu cần. Khi đã duyệt giải pháp, BA gắn nhãn `Đã có giải pháp` để Issue rời view **Chờ phân tích**. | **YCPT**, Issue nguồn và file giải pháp hoặc SRS |
| Bàn giao | Sau khi xác nhận, tạo PBI trong **BA-PBI** với SRS, ưu tiên, người thực hiện nếu đã có và Round triển khai. PBI chứa link về YCPT nguồn. BA có thể ghi lại các link PBI trong YCPT và chuyển `Đã bàn giao` khi đã tạo đủ hạng mục. | **YCPT** và **BA-PBI** |
| Triển khai và chốt Round | Đội phát triển cập nhật `Status` và người thực hiện trên PBI. Cuối Round, đối chiếu các PBI đã hoàn tất và thống nhất Round mới cho phần còn lại. BA kiểm tra các PBI liên quan trước khi đóng YCPT nguồn. | **BA-PBI → Round hiện tại** và **Theo Round** |

### Prompt tự động cho mô hình hai Project

```text
Cài bộ ba-skills cho <Claude Code / Codex / Antigravity> vào dự án đang mở nếu chưa có. Dùng SETUP.md mục 5 để cấu hình repository <owner>/<repo> và hai GitHub Project cùng owner <owner>.

Dùng lại hoặc tạo Project YCPT và BA-PBI, liên kết cả hai vào repository. Tạo nhãn YCPT, Đã có giải pháp và PBI nếu thiếu. Cấu hình Status và các view theo mục 5.2. Với BA-PBI, tạo Round 01 và Round 02 theo chu kỳ <số ngày>, bắt đầu từ <YYYY-MM-DD>, và dùng Priority kiểu Number.

Dùng Project YCPT làm nguồn cho ba-github-ycpt và BA-PBI làm đích mặc định cho ba-insert-pbi. Kiểm tra cấu hình rồi báo URL của từng Project, bộ lọc YCPT và lệnh gọi skill mẫu. Chỉ thực hiện phần cài đặt, cấu hình và kiểm tra.
```

Sau khi cài xong, có thể dùng mẫu sau. Trong Codex, đổi `/ba-github-ycpt` thành `$ba-github-ycpt`.

```text
/ba-github-ycpt Dùng Project YCPT <URL YCPT>, lọc Issue mở có nhãn YCPT, Status “Đã làm rõ” và chưa có nhãn “Đã có giải pháp”. Hiển thị danh sách và chờ tôi chọn mã. Nếu tôi xác nhận tạo PBI sau review, tạo trong BA-PBI <URL BA-PBI>, dùng Round tôi chọn và dẫn về Issue YCPT nguồn.
```
