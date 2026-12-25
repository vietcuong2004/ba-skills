---
name: ba-insert-pbi
description: Tạo mới PBI trên GitHub Issues và thêm vào GitHub Projects với thông tin do BA cung cấp. Dùng repository và Project mặc định của dự án, yêu cầu BA nhập sprint cho trường Iteration.
trigger: insert pbi|tạo pbi|tạo mới pbi|thêm pbi|create pbi|new pbi|ba insert|ba tạo pbi
metadata:
  trigger: insert pbi|tạo pbi|tạo mới pbi|thêm pbi|create pbi|new pbi|ba insert|ba tạo pbi
---

# BA Insert PBI – Tạo Mới PBI trên GitHub Issues

## Mục tiêu

Thu thập thông tin từ BA, điền các giá trị mặc định, rồi tạo mới một PBI (Product Backlog Item) dưới dạng GitHub Issue và thêm vào GitHub Project.

---

## Giá trị mặc định

| Field | Giá trị mặc định |
|-------|-----------------|
| Loại công việc | `Product Backlog Item`, biểu diễn bằng một Issue. Nếu tổ chức đã cấu hình Issue type cho PBI, dùng tên type đó. |
| Repository và Project | `REPO` (`owner/repo`), `PROJECT_OWNER` và `PROJECT_NUMBER` của dự án |
| Loại Issue và nhãn | `PBI_TYPE` và `PBI_LABELS` (tên nhãn cách nhau bằng dấu phẩy, ví dụ `PBI,BA`), tùy chọn |
| Độ ưu tiên | `PBI_DEFAULT_PRIORITY` và `PBI_PRIORITY_OPTION_1` đến `PBI_PRIORITY_OPTION_4` nếu Project dùng Single Select |
| Iteration trong Project | Sprint do BA nhập |

Từ gốc dự án, nạp `.env` bằng `python .agents/skills/_shared/project_env.py -- bash` rồi chạy các lệnh mẫu trong shell đó. Các biến đã đặt trong môi trường chạy được ưu tiên. Ưu tiên Repository và Project do BA chỉ định cho lần chạy.

---

## Input

Lấy từ tham số `$ARGUMENTS` hoặc hỏi người dùng từng bước.

---

## Quy trình thực thi

### Bước 0 – Thu thập thông tin

Hỏi lần lượt các thông tin sau. Nếu `$ARGUMENTS` đã chứa một số trường, ưu tiên dùng luôn không hỏi lại.

#### Thông tin bắt buộc

**[1] Tiêu đề PBI** (`title`):
```
📋 Nhập tiêu đề PBI:
→
```
Không được để trống. Nếu trống → hỏi lại.

**[2] Sprint / Iteration** (trường Iteration của GitHub Project):
```
🔄 Nhập tên Sprint (ví dụ: Sprint 42, R70_S1):
   → Iteration sẽ là: [sprint đã chọn trong Project]
→
```
Không được để trống. Nếu trống → hỏi lại.

#### Thông tin tùy chọn (nhấn Enter để bỏ qua)

**[3] Mô tả** (`body` của Issue):
```
📝 Nhập mô tả PBI (Enter để bỏ qua):
→
```

**[4] Người thực hiện** (`assignees` – username GitHub):
```
👤 Nhập username GitHub người thực hiện (Enter để bỏ qua):
→
```

**[5] Độ ưu tiên** (trường Priority của Project – 1/2/3/4):
```
⚡ Nhập độ ưu tiên 1-4:
→
```
Nếu bỏ qua, dùng `PBI_DEFAULT_PRIORITY` khi đã cấu hình. Nếu thiếu giá trị mặc định, yêu cầu BA chọn mức độ ưu tiên.

**[6] Acceptance Criteria** (comment riêng trên cùng Issue):
```
✅ Nhập Acceptance Criteria (Enter để bỏ qua):
→
```

---

### Bước 1 – Chuẩn bị nội dung Markdown

Với Description và Acceptance Criteria (nếu có), chuẩn bị plain text / Markdown để GitHub hiển thị đúng định dạng:

| Định dạng gốc | Nội dung gửi lên GitHub Issues |
|---------------|-------------------|
| Đoạn văn thường | Giữ nguyên văn bản |
| Dòng trống giữa đoạn | Giữ nguyên dòng trống |
| `**text**` hoặc `__text__` | Giữ nguyên cú pháp in đậm |
| `*text*` hoặc `_text_` | Giữ nguyên cú pháp in nghiêng |
| Danh sách `- item` hoặc `* item` | Giữ nguyên ký hiệu và thụt dòng |
| Danh sách `1. item` | Giữ nguyên số thứ tự và thụt dòng |
| `## Heading` / `# Heading` | Giữ nguyên cấp tiêu đề |
| Ký tự `<`, `>`, `&` trong nội dung | Giữ nguyên nội dung nguồn, kể cả trong ví dụ mã |

Nếu BA đã cung cấp HTML sẵn → dùng nguyên, không convert lại.

Dùng GitHub CLI (`gh`) đã xác thực và có quyền ghi Issues và Project. Nếu thiếu repository hoặc Project mặc định, lấy từ ngữ cảnh dự án hoặc hỏi BA. Trước khi preview, đọc cấu hình Project để đối chiếu sprint và độ ưu tiên:

```bash
PROJECT_ID=$(gh project view "$PROJECT_NUMBER" --owner "$PROJECT_OWNER" --format json --jq '.id')
gh api graphql --paginate -f id="$PROJECT_ID" -f query='
  query($id: ID!, $endCursor: String) {
    node(id: $id) { ... on ProjectV2 {
      fields(first: 100, after: $endCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          ... on ProjectV2FieldCommon { id name dataType }
          ... on ProjectV2IterationField { configuration {
            iterations { id title } completedIterations { id title }
          } }
          ... on ProjectV2SingleSelectField { options { id name } }
        }
      }
    } }
  }'
```

Lấy `ITERATION_FIELD_ID` và `ITERATION_ID` ứng với sprint BA nhập. Lấy `PRIORITY_FIELD_ID` và `PRIORITY_KIND` từ trường Priority của Project. Với `NUMBER`, dùng mức 1–4 trực tiếp. Với `SINGLE_SELECT`, dùng tên option từ `PBI_PRIORITY_OPTION_1` đến `PBI_PRIORITY_OPTION_4` để lấy `PRIORITY_OPTION_ID` trong đúng Project. Nếu thiếu trường, không khớp sprint hoặc chưa rõ ánh xạ mức ưu tiên, làm rõ trước khi tạo.

---

### Bước 2 – Hiển thị preview và xác nhận

Hiển thị toàn bộ thông tin sẽ gửi lên GitHub:

```
────────────────────────────────────
📋 THÔNG TIN PBI SẼ TẠO
────────────────────────────────────
📌 Tiêu đề:     [title]
📁 Repository / Project: [owner/repo] / [chủ sở hữu Project] #[số Project]
🏷️ Nhãn:        [các nhãn đã chọn hoặc "(không có)"]
🔄 Iteration:   [sprint]
👤 Giao cho:    [GitHub login hoặc "(chưa gán)"]
⚡ Ưu tiên:     [Priority]
📝 Mô tả:       [preview plain text hoặc "(không có)"]
✅ Acceptance:  [preview plain text hoặc "(không có)"]
────────────────────────────────────
❓ Xác nhận tạo PBI này?

  [Y] Có – tiến hành tạo
  [N] Không – hủy

→ Nhập Y hoặc N:
────────────────────────────────────
```

---

### Bước 3 – Tạo GitHub Issue và thêm vào Project

**Chỉ thực hiện khi người dùng xác nhận Y ở Bước 2.**

Tạo JSON của Issue từ các field đã thu thập. Chỉ gửi field có giá trị. Iteration và Priority được ghi vào item của Project sau khi tạo Issue.

**Lưu Description và Acceptance Criteria đã duyệt vào hai file UTF-8 riêng (`BODY_FILE`, `AC_FILE`), để trống file tương ứng nếu BA bỏ qua. Đọc trực tiếp từ file để giữ tiếng Việt và ký tự đặc biệt:**

```bash
set -euo pipefail
issue_fields=(-f "title=$TITLE")
if [[ -s "$BODY_FILE" ]]; then issue_fields+=(-F "body=@$BODY_FILE"); fi
if [[ -n "${ASSIGNEE:-}" ]]; then issue_fields+=(-f "assignees[]=$ASSIGNEE"); fi
if [[ -n "${PBI_TYPE:-}" ]]; then issue_fields+=(-f "type=$PBI_TYPE"); fi
if [[ -n "${PBI_LABELS:-}" ]]; then
  IFS=',' read -r -a labels <<< "$PBI_LABELS"
  for label in "${labels[@]}"; do
    if [[ -n "$label" ]]; then issue_fields+=(-f "labels[]=$label"); fi
  done
fi
ISSUE_URL=$(gh api --method POST "repos/$REPO/issues" "${issue_fields[@]}" --jq '.html_url')
NUMBER=${ISSUE_URL##*/}
printf 'PBI #%s: %s\n' "$NUMBER" "$ISSUE_URL"

if [[ -s "$AC_FILE" ]]; then
  { printf '%s\n' '<!-- ba-acceptance-criteria -->'; cat "$AC_FILE"; } |
    gh api --method POST "repos/$REPO/issues/$NUMBER/comments" -F body=@-
fi

ITEM_ID=$(gh project item-add "$PROJECT_NUMBER" --owner "$PROJECT_OWNER" \
  --url "$ISSUE_URL" --format json --jq '.id')
gh project item-edit --project-id "$PROJECT_ID" --id "$ITEM_ID" \
  --field-id "$ITERATION_FIELD_ID" --iteration-id "$ITERATION_ID"
case "$PRIORITY_KIND" in
  NUMBER) priority_args=(--number "$PRIORITY") ;;
  SINGLE_SELECT) priority_args=(--single-select-option-id "$PRIORITY_OPTION_ID") ;;
  *) exit 1 ;;
esac
gh project item-edit --project-id "$PROJECT_ID" --id "$ITEM_ID" \
  --field-id "$PRIORITY_FIELD_ID" "${priority_args[@]}"
```

> ⚠️ Truyền nội dung bằng `-F body=@file` hoặc `-F body=@-` để Markdown, dấu nháy và xuống dòng được giữ nguyên.
> ⚠️ Dùng `number` trong URL của Issue. Dùng `ITEM_ID` do Project trả về khi gán trường.
> ⚠️ Iteration và Priority phải thuộc đúng Project đã hiển thị ở Bước 2.
> ⚠️ `assignees` nhận login GitHub. Nếu BA chỉ cung cấp tên hiển thị, tra cứu login được phép nhận việc trong repository.
> ⚠️ Khi Description hoặc Acceptance Criteria rỗng, bỏ qua phần tương ứng. Dấu `<!-- ba-acceptance-criteria -->` ở đầu comment giúp các skill khác đọc riêng tiêu chí mà không thay đổi cấu trúc SRS.

**Nếu tạo Issue trả HTTP 201, các bước ghi comment (nếu có) và cập nhật Project đều thành công:**

Đọc lại Issue bằng `gh api "repos/$REPO/issues/$NUMBER"` và đối chiếu `title`, `body`, `assignees`, `type` và `labels` theo các giá trị đã gửi. Lấy số Issue và link từ `number`, `html_url`:

```
────────────────────────────────────
✅ Tạo PBI thành công!

🏷️ PBI ID mới: [owner/repo]#[number]
📋 Tiêu đề:    [title]
🔗 Xem tại: [html_url]
────────────────────────────────────
```

**Nếu thất bại:**

```
❌ Chưa hoàn tất tạo PBI trên GitHub Issues và GitHub Projects.
   HTTP Status: [status code]
   Response: [response body nếu có]

   Nguyên nhân thường gặp:
   1. Sprint không tồn tại hoặc chưa có giá trị Priority phù hợp trong Project
   2. GitHub login không hợp lệ hoặc không thể được gán Issue
   3. Không có quyền tạo Issue hoặc sửa Project

   → Vui lòng kiểm tra và thử lại.
```

Nếu Issue đã tạo, trả số và link ngay cả khi bước sau lỗi. Khi thử lại, đọc Issue, các comment và item trong đúng Project, rồi chỉ thực hiện phần còn thiếu. Nếu POST bị ngắt trước khi nhận phản hồi, kiểm tra repository để xác định Issue vừa tạo trước khi gửi lại.

**Nếu người dùng chọn N ở Bước 2:**

```
🚫 Đã hủy. Không có PBI nào được tạo.
```

→ Kết thúc.

---

## Tiêu chuẩn chất lượng (Quality Gate)

- [ ] `title` không rỗng
- [ ] Sprint không rỗng và khớp Iteration trong đúng GitHub Project
- [ ] Chỉ gửi các field có giá trị thực (bỏ qua field rỗng/null)
- [ ] Description và Acceptance Criteria giữ đúng cấu trúc Markdown đã duyệt
- [ ] Người dùng xác nhận Y trước khi POST
- [ ] GitHub trả HTTP 201 và `number`; Issue đã vào Project với đúng Iteration và Priority

---

## Cảnh báo

> ⚠️ Sprint phải tồn tại sẵn trong trường Iteration của Project – kiểm tra ID của sprint trước khi ghi.

> ⚠️ `assignees` phải là username GitHub hợp lệ (ví dụ: `nccong`, `cvcuong1`) – không phải tên hiển thị.

> ⚠️ Không sử dụng URL UI để kiểm tra – dùng GitHub API để tạo Issue và GitHub CLI để gán vào Project.

---

## Output

- Số GitHub Issue mới được tạo và gắn vào Project
- Link trực tiếp để BA kiểm tra và bổ sung thông tin nếu cần

