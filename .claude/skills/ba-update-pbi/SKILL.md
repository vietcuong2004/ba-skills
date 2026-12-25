---
name: ba-update-pbi
description: Cập nhật phần mô tả (body) của PBI trên GitHub Issues sau khi BA đã phân tích xong. Nhận số Issue và nội dung mô tả mới, chuẩn bị Markdown và PATCH lên GitHub Issues.
trigger: update pbi|cập nhật pbi|update description|cập nhật description|ba update|update github description|ghi description lên github|lưu description github
metadata:
  trigger: update pbi|cập nhật pbi|update description|cập nhật description|ba update|update github description|ghi description lên github|lưu description github
---

# BA Update PBI – Cập Nhật Description trên GitHub Issues

## Mục tiêu

Nhận số Issue và nội dung Description (plain text hoặc Markdown) từ BA, chuẩn bị nội dung rồi PATCH lên field `body` của PBI đó trên GitHub Issues.

---

## Input

- **PBI ID**: Số Issue trong repository đích – lấy từ tham số `$ARGUMENTS` hoặc từ tin nhắn người dùng. Chấp nhận số Issue, `owner/repo#number` hoặc URL Issue.
- **Nội dung Description**: Nội dung mới cần ghi vào `body` – BA cung cấp dưới dạng plain text, Markdown, hoặc HTML

---

## Quy trình thực thi

### Bước 0 – Xác nhận đầu vào

Trích xuất PBI ID từ input:

```
📌 PBI ID: [owner/repo]#[ID]
📡 Tiến hành cập nhật Description trên GitHub Issues...
```

Nếu không có ID → báo lỗi và dừng:
```
❌ Lỗi: Không tìm thấy PBI ID.
Cú pháp: /ba-update-pbi [ID]
Ví dụ:   /ba-update-pbi 12345
```

Nếu không có nội dung Description → hỏi người dùng cung cấp nội dung trước khi tiếp tục:
```
⚠️ Chưa có nội dung Description để cập nhật.
Vui lòng cung cấp nội dung mô tả cần ghi vào PBI #{ID}.
```

---

### Bước 1 – Đọc PBI hiện tại (xác nhận tồn tại)

Gọi GitHub Issues REST API để kiểm tra PBI có tồn tại và lấy thông tin cơ bản:

Từ gốc dự án, dùng `python .claude/skills/_shared/project_env.py -- bash` để nạp `.env` cho các lệnh bên dưới. Khi đầu vào chỉ có số Issue, dùng `REPO` từ môi trường hoặc `.env`. URL Issue và `owner/repo#number` xác định repository cho lần chạy.

```bash
endpoint="repos/$REPO/issues/$NUMBER"
CURRENT_ISSUE_FILE=$(mktemp)
preview_fields='if has("pull_request") then error("Pull request") else {number,title,type,state,body} end'
gh api "$endpoint" --jq "$preview_fields" > "$CURRENT_ISSUE_FILE"
```

> ⚠️ `REPO` là `owner/repo`. Lấy `NUMBER` từ URL Issue, `owner/repo#number` hoặc số Issue trong repository đã xác định. Nếu chỉ có số mà chưa biết repository, hỏi BA.
> ⚠️ Dùng phiên `gh` đã xác thực có quyền đọc Issues. Nếu JSON có khóa `pull_request`, dừng vì số này thuộc pull request.
> `CURRENT_ISSUE_FILE` là đường dẫn file tạm riêng cho lần chạy, dùng để đọc JSON và đối chiếu bản preview trước khi PATCH.

**Nếu GET thất bại do mạng:** Thử lại 1 lần với giới hạn 30 giây:

```bash
timeout 30s gh api "$endpoint" --jq "$preview_fields" > "$CURRENT_ISSUE_FILE"
```

Trích xuất từ response:

| Field | Nội dung |
|-------|---------|
| `title` | Tiêu đề PBI |
| `type.name` (nếu có) | Loại (PBI, Task, Bug...); nếu chưa đặt, hiển thị “Issue” |
| `state` | Trạng thái hiện tại |
| `body` | Nội dung Description hiện tại (để hiển thị cho BA xác nhận) |

**Hiển thị xác nhận:**

```
✅ Tìm thấy PBI
────────────────────────────────────
🏷️ ID: [ID]
📋 Tiêu đề: [title]
📁 Loại: [type.name hoặc "Issue"]
📊 Trạng thái: [state]
────────────────────────────────────
📝 Description hiện tại:
[Description trong body – nếu rỗng thì ghi "(chưa có nội dung)"]
────────────────────────────────────
```

**Nếu HTTP response không phải 200 OK:**

```
❌ Không thể truy cập PBI #{ID}.

Nguyên nhân có thể:
1. ID không tồn tại trong GitHub Issues
2. Không có quyền truy cập (authentication failed)
3. GitHub API không phản hồi

Kiểm tra thủ công: https://github.com/{owner}/{repo}/issues/{ID}
```

→ Dừng.

---

### Bước 2 – Chuẩn bị nội dung Markdown

Chuẩn bị nội dung Description từ BA để gửi vào `body` của GitHub Issue:

**Quy tắc định dạng:**

| Định dạng gốc | Nội dung gửi lên GitHub Issues |
|---------------|-------------------|
| Đoạn văn (dòng thường) | Giữ nguyên văn bản |
| Dòng trống giữa đoạn | Giữ nguyên dòng trống |
| `**text**` hoặc `__text__` | Giữ nguyên cú pháp in đậm |
| `*text*` hoặc `_text_` | Giữ nguyên cú pháp in nghiêng |
| Danh sách `- item` hoặc `* item` | Giữ nguyên ký hiệu và thụt dòng |
| Danh sách `1. item` | Giữ nguyên số thứ tự và thụt dòng |
| Tiêu đề `## Heading` | Giữ nguyên tiêu đề cấp 2 |
| Tiêu đề `# Heading` | Giữ nguyên tiêu đề cấp 1 |
| Ký tự `<`, `>`, `&` trong nội dung | Giữ nguyên nội dung nguồn, kể cả trong ví dụ mã |

**Lưu ý:**
- Nếu BA cung cấp HTML sẵn → dùng nguyên, không convert lại
- Giữ nguyên cấu trúc phân đoạn để GitHub Issues hiển thị đúng định dạng
- Không thêm `<html>`, `<body>` wrapper – chỉ cần nội dung bên trong
- Acceptance Criteria do `ba-insert-pbi` tạo nằm trong comment riêng. Nếu Issue viết tay có mục Acceptance Criteria riêng trong `body`, giữ nguyên mục đó khi ghép phần mô tả mới. Chỉ đưa mục này vào body một lần.

---

### Bước 3 – Xác nhận trước khi cập nhật

Hiển thị preview phần mô tả sẽ ghi lên GitHub Issues, gồm cả mục Acceptance Criteria trong body cần giữ (nếu có):

```
────────────────────────────────────
📝 NỘI DUNG SẼ GHI VÀO Description:
────────────────────────────────────
[nội dung sẽ ghi – hiển thị dạng dễ đọc, giữ các đoạn và danh sách]
────────────────────────────────────
❓ Xác nhận ghi đè Description cho PBI #{ID}?

  [Y] Có – tiến hành cập nhật
  [N] Không – hủy, giữ nguyên nội dung cũ

→ Nhập Y hoặc N:
────────────────────────────────────
```

> ⚠️ Thao tác này sẽ **ghi đè** toàn bộ `Description` hiện tại.

---

### Bước 4 – PATCH Description lên GitHub Issues

**Chỉ thực hiện khi người dùng xác nhận Y ở Bước 3.**

Gọi GitHub Issues REST API để cập nhật field `body`. Lưu nguyên văn body đã xác nhận ở Bước 3 vào file UTF-8 `BODY_FILE`. Đọc lại Issue ngay trước khi ghi. Nếu bản ghi đã thay đổi, dừng và hiển thị lại preview từ dữ liệu mới.

```bash
set -euo pipefail
gh api "$endpoint" --jq "$preview_fields" | cmp -s "$CURRENT_ISSUE_FILE" -
gh api --method PATCH "$endpoint" -F "body=@$BODY_FILE"
```

**Nếu HTTP 200:**

```
✅ Đã cập nhật Description cho PBI #{ID} thành công.
🔗 Kiểm tra tại: https://github.com/{owner}/{repo}/issues/{ID}
```

**Nếu thất bại:**

```
❌ Không thể cập nhật PBI #{ID}.
   HTTP Status: [status code]
   Response: [response body nếu có]

   → Vui lòng cập nhật thủ công tại:
     https://github.com/{owner}/{repo}/issues/{ID}
```

**Nếu người dùng chọn N ở Bước 3:**

```
🚫 Đã hủy. Description không thay đổi.
```

→ Kết thúc.

---

## Tiêu chuẩn chất lượng (Quality Gate)

- [ ] PBI ID hợp lệ và tồn tại trên GitHub Issues (HTTP 200 ở Bước 1)
- [ ] Nội dung Description được cung cấp (không rỗng)
- [ ] Markdown giữ đúng cấu trúc, xuống dòng và ký tự của nội dung đã duyệt
- [ ] Người dùng xác nhận Y trước khi PATCH
- [ ] GitHub Issues trả về HTTP 200 sau PATCH

---

## Cảnh báo

> ⚠️ Skill này **ghi đè** toàn bộ `Description`. Nếu PBI đang có nội dung cũ, nội dung đó sẽ bị thay thế hoàn toàn. Luôn hiển thị preview và yêu cầu xác nhận trước khi PATCH.

> ⚠️ Không sử dụng URL UI để fetch data – chỉ dùng REST API `repos/{owner}/{repo}/issues/{number}`.

> ⚠️ Skill này **chỉ cập nhật Description**. Để cập nhật riêng `AcceptanceCriteria`, sửa comment có dòng đầu `<!-- ba-acceptance-criteria -->` trên GitHub Issue. Nếu tiêu chí nằm trong body của Issue viết tay, sửa riêng mục tương ứng.

---

## Output

- Thông báo thành công/thất bại sau PATCH
- Link trực tiếp đến PBI trên GitHub Issues để BA kiểm tra kết quả

