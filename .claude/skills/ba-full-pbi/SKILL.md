---
name: ba-full-pbi
description: Lấy nội dung Description từ PBI trên GitHub Issues, phân tích ra giải pháp đầy đủ bằng ba-srs-from-draft, rồi cập nhật ngược vào GitHub Issues. Dùng khi BA cần hoàn thiện tài liệu cho một PBI đã có trên GitHub Issues.
trigger: cập nhật pbi|phân tích pbi|ba-full-pbi|full pbi|hoàn thiện pbi|phân tích và cập nhật pbi|elaborate pbi|viết đầy đủ cho pbi
metadata:
  trigger: cập nhật pbi|phân tích pbi|ba-full-pbi|full pbi|hoàn thiện pbi|phân tích và cập nhật pbi|elaborate pbi|viết đầy đủ cho pbi
---

# BA Full PBI – Phân Tích & Cập Nhật Tài Liệu PBI Trên GitHub Issues

> Skill này là luồng đầy đủ: **GitHub Issues (lấy dữ liệu)** → **ba-srs-from-draft (phân tích & viết tài liệu)** → **balead (review chất lượng)** → **ba-update-pbi (cập nhật ngược GitHub Issues)**.

---

## Mục tiêu

Lấy nội dung `Description` từ một Product Backlog Item đã có trên GitHub Issues (chứa yêu cầu người dùng / ngữ cảnh / giải pháp sơ bộ), phân tích thành tài liệu bàn giao hoàn chỉnh, rồi cập nhật ngược Description đã hoàn chỉnh vào đúng PBI đó.

---

## Input

**Số Issue**: Số PBI trong repository GitHub đích – từ tham số `$ARGUMENTS` hoặc do người dùng cung cấp. Chấp nhận cả `owner/repo#number` và URL Issue.

---

## Quy trình thực thi

---

### Bước 0 – Xác nhận đầu vào

Trích xuất số Issue:

```
📌 GitHub Issue: [owner/repo]#[ID]
📡 Tiến hành lấy dữ liệu từ GitHub Issues...
```

Nếu không có ID → báo lỗi và dừng:

```
❌ Lỗi: Không tìm thấy số Issue.
Cú pháp: /ba-full-pbi [ID]
Ví dụ:   /ba-full-pbi 12345
```

---

### Bước 1 – Gọi GitHub Issues REST API lấy nội dung PBI

Gọi GitHub Issues REST API để lấy thông tin PBI trong đúng repository:

Từ gốc dự án, dùng `python .claude/skills/_shared/project_env.py -- bash` để nạp `.env` cho các lệnh bên dưới. Khi đầu vào chỉ có số Issue, dùng `REPO` từ môi trường hoặc `.env`. URL Issue và `owner/repo#number` xác định repository cho lần chạy.

```bash
endpoint="repos/$REPO/issues/$NUMBER"
gh api "$endpoint"
```

> ⚠️ `REPO` là `owner/repo`. Lấy `NUMBER` từ URL Issue, `owner/repo#number` hoặc số Issue trong repository đã xác định. Nếu chỉ có số mà chưa biết repository, hỏi BA.
> ⚠️ Dùng phiên `gh` đã xác thực có quyền đọc Issues. Nếu JSON có khóa `pull_request`, dừng vì số này thuộc pull request.

**Nếu GET thất bại (timeout, network error):** Thử lại 1 lần với giới hạn 30 giây:

```bash
timeout 30s gh api "$endpoint"
```

---

### Bước 2 – Xử lý kết quả API

Từ JSON response, trích xuất các field:

| Field GitHub Issues | Nội dung |
|-----------|---------|
| `title` | Tiêu đề Issue |
| `type.name` (nếu có) | Loại (PBI, Task, Bug...); nếu chưa đặt, hiển thị “Issue” |
| `state` | Trạng thái Issue (`open`, `closed`) |
| `body` | **Mô tả từ BA – đây là đầu vào chính** |
| `assignees[].login` | Người được giao |
| Comment bắt đầu bằng `<!-- ba-acceptance-criteria -->` | Tiêu chí chấp nhận (nếu có) |

Lấy các trang comment bằng `gh api --paginate "$endpoint/comments"`. Chỉ lấy nội dung sau dấu đánh dấu ở đầu comment. Nếu có nhiều bản được đánh dấu, xác nhận với BA bản cần dùng. Với Issue đã có tiêu chí trong `body`, dùng mục đó tại chỗ, tránh ghép lặp.

**Hiển thị tóm tắt:**

```
✅ Lấy dữ liệu thành công
────────────────────────────────────
🏷️ ID: [ID]
📋 Tiêu đề: [title]
📁 Loại: [type.name hoặc "Issue"]
📊 Trạng thái: [state]
👤 Người thực hiện: [assignees[].login]
────────────────────────────────────
📝 Description hiện tại:
[Description từ body, giữ định dạng Markdown]
────────────────────────────────────
```

**Xử lý lỗi HTTP:**

Nếu HTTP response không phải 200 OK, hoặc không parse được JSON:

```
❌ Không thể lấy dữ liệu từ GitHub Issues.

Thông tin lỗi:
- HTTP Status: [status code nếu có]
- URL đã gọi: https://api.github.com/repos/{owner}/{repo}/issues/{ID}
- Nguyên nhân có thể:
  1. số Issue [ID] không tồn tại
  2. Không có quyền truy cập (authentication failed)
  3. GitHub API không phản hồi (network/firewall)

Kiểm tra thủ công tại: https://github.com/{owner}/{repo}/issues/{ID}
```

→ Dừng. Không tiếp tục sang bước tiếp theo.

**Xử lý Description rỗng:**

Nếu phần mô tả trong `body` rỗng hoặc null:

```
⚠️ Cảnh báo: PBI #{ID} không có Description.
Kiểm tra thủ công tại: https://github.com/{owner}/{repo}/issues/{ID}

Bạn có muốn tiếp tục với thông tin khác không?
- Title: [title]
- AcceptanceCriteria: [nếu có / "(Không có)"]
```

→ Nếu `AcceptanceCriteria` có dữ liệu, dùng thay thế. Nếu cả hai đều rỗng → dừng, thông báo người dùng.

---

### Bước 3 – Làm sạch nội dung Description và phát hiện mục đã có sẵn

Description từ GitHub Issues dùng Markdown và có thể chứa HTML. Xử lý trên bản dùng để phân tích, giữ bản gốc để ghép lại mục 1 và 2:

1. Với đoạn HTML dùng để định dạng, lấy nội dung văn bản từ các thẻ (`<p>`, `<br>`, `<ul>`, `<li>`, `<strong>`, `<em>`, v.v.)
2. Trong đoạn HTML, decode entities (`&amp;` → `&`, `&lt;` → `<`, `&gt;` → `>`, `&nbsp;` → space). Giữ nguyên ví dụ mã và Markdown gốc.
3. Giữ nguyên cấu trúc văn bản (xuống dòng, danh sách)
4. Kết hợp thêm `AcceptanceCriteria` nếu có và chưa nằm trong Description (thêm section "## Tiêu chí chấp nhận" ở cuối bản dùng để phân tích).

**Phát hiện mục đã có sẵn – QUAN TRỌNG:**

Sau khi chuẩn bị bản phân tích, kiểm tra xem Description có chứa đầy đủ 2 mục đầu không:

| Điều kiện | Hành động |
|-----------|-----------|
| Description **đã có** "1. Mục đích" **và** "2. YC Nghiệp vụ" | **Chế độ Cập nhật Giải pháp** – giữ nguyên 2 mục đầu, chỉ phân tích lại mục 3 và 4 |
| Description **chưa có** hoặc **thiếu** 1 trong 2 mục trên | **Chế độ Viết Mới** – phân tích và viết toàn bộ 4 mục như bình thường |

**Nếu là Chế độ Cập nhật Giải pháp:**

- Tách và lưu riêng phần "1. Mục đích" + "2. YC Nghiệp vụ" từ Description gốc
- Phần còn lại (mục 3 Giải pháp sơ bộ nếu có, hoặc toàn bộ Description nếu không rõ cấu trúc) → dùng làm đầu vào cho phân tích
- Hiển thị thông báo:

```
ℹ️ Description đã có sẵn mục "1. Mục đích" và "2. YC Nghiệp vụ".
→ Chỉ phân tích và cập nhật từ mục 3 trở đi – 2 mục đầu được giữ nguyên.
```

**Format đầu vào chuẩn bị cho ba-srs-from-draft (Chế độ Viết Mới):**

```
[title]

GitHub Issue: {owner}/{repo}#{ID}

## Mô tả yêu cầu (từ BA):
[Description đã làm sạch HTML]

## Tiêu chí chấp nhận:
[AcceptanceCriteria đã làm sạch – nếu có, nếu không bỏ section này]
```

**Format đầu vào chuẩn bị cho ba-srs-from-draft (Chế độ Cập nhật Giải pháp):**

```
[title]

GitHub Issue: {owner}/{repo}#{ID}

⚠️ LƯU Ý: Mục "1. Mục đích" và "2. YC Nghiệp vụ" đã có sẵn và sẽ được GIỮ NGUYÊN.
Chỉ viết/cập nhật mục "3. Giải pháp phần mềm" và "4. YC Hiệu năng, bảo mật".

## Giải pháp sơ bộ / Ngữ cảnh để phân tích:
[Phần mục 3 Giải pháp sơ bộ đã làm sạch HTML – hoặc toàn bộ Description nếu không rõ cấu trúc]

## Tiêu chí chấp nhận:
[AcceptanceCriteria đã làm sạch – nếu có]
```

---

### Bước 4 – Gọi skill `/ba-srs-from-draft` để phân tích và viết tài liệu

**Đọc skill đầy đủ:** `.claude/skills/ba-srs-from-draft/SKILL.md`

Truyền toàn bộ nội dung đã chuẩn bị ở Bước 3 vào `ba-srs-from-draft`.

```
🚀 Đang phân tích nội dung PBI #{ID} và viết tài liệu bàn giao đầy đủ...
```

Skill `ba-srs-from-draft` sẽ tự động thực hiện:
- `ba-solution-design` – đọc code, xác định GAP, chi tiết hóa giải pháp
- `ba-quality-rules` – kiểm tra quy tắc tiện dụng theo cấu hình dự án
- `ba-write-srs` – viết tài liệu PBI đúng chuẩn 4 mục

**Nếu là Chế độ Cập nhật Giải pháp:** Sau khi `ba-srs-from-draft` tạo ra tài liệu mới, lắp ghép lại tài liệu cuối như sau:
- Giữ nguyên phần "1. Mục đích" + "2. YC Nghiệp vụ" đã lưu từ Bước 3
- Thay thế/bổ sung phần từ "3. Giải pháp phần mềm" trở đi bằng nội dung mới từ `ba-srs-from-draft`
- Tài liệu được lưu tại `.agents/business/{ID}-[tên-chức-năng]-srs-[YYYY-MM-DD].md`

**Nếu là Chế độ Viết Mới:** Dùng tài liệu từ `ba-srs-from-draft` trực tiếp, lưu tại `.agents/business/{ID}-[tên-chức-năng]-srs-[YYYY-MM-DD].md`.

> ⚠️ **Lưu ý quan trọng:** Tại Bước 5 (Đồng bộ lên GitHub Issues) trong `ba-srs-from-draft`, **KHÔNG thực hiện bước này** – skill `ba-full-pbi` sẽ tự xử lý việc cập nhật GitHub Issues theo đúng ID đã lấy ở Bước 1. Bỏ qua prompt hỏi "Bạn muốn làm gì tiếp theo?" của `ba-srs-from-draft`.

---

### Bước 5 – Spawn BA Lead agent review tài liệu

Sau khi `ba-srs-from-draft` hoàn tất và tài liệu đã được lưu, spawn **agent BA Lead** (subagent_type: `balead`) để review:

```
🔍 Đang spawn BA Lead agent để review tài liệu PBI #{ID}...
```

Giao nhiệm vụ cho BA Lead agent:

```
Đọc file tài liệu bàn giao tại: .agents/business/{ID}-[tên-chức-năng]-srs-[YYYY-MM-DD].md

Thực hiện quy trình review chuẩn:
- Kiểm tra cấu trúc đủ 4 mục (Yêu cầu nghiệp vụ / Giải pháp sơ bộ / Giải pháp chi tiết / Ảnh hưởng)
- Đối chiếu `BA_QUALITY_RULES_FILE` nếu dự án có cấu hình, cùng các quy tắc liên quan của `ba-quality-rules`.
- Nếu thiếu → bổ sung trực tiếp vào file, ghi chú [BA Lead bổ sung] cho những phần đã thêm
- Nếu đạt → xác nhận "Tài liệu đã đạt chất lượng"

Báo cáo kết quả review khi hoàn thành.
```

Chờ BA Lead agent hoàn thành trước khi tiếp tục sang Bước 6.

---

### Bước 6 – Hỏi người dùng xác nhận cập nhật ngược GitHub Issues

Sau khi `ba-srs-from-draft` hoàn tất và có tài liệu, hiển thị:

```
────────────────────────────────────
✅ Tài liệu bàn giao đã hoàn chỉnh.
📄 Lưu tại: .agents/business/{ID}-[tên]-srs-[YYYY-MM-DD].md
────────────────────────────────────
Bạn có muốn cập nhật tài liệu này vào PBI #{ID} trên GitHub Issues không?

  [Y] Có – cập nhật Description cho PBI #{ID}
  [N] Không – giữ nguyên, không ghi lên GitHub Issues

→ Nhập Y hoặc N:
```

---


### Bước 7 – Gọi skill `/ba-update-pbi` (nếu người dùng chọn Y)

**Đọc skill đầy đủ:** `.claude/skills/ba-update-pbi/SKILL.md`

Truyền vào `ba-update-pbi`:
- **PBI ID**: Repository và số Issue đã lấy từ Bước 0 (không hỏi lại người dùng)
- **Nội dung Description**: Toàn bộ tài liệu vừa được tạo ra bởi `ba-srs-from-draft`

```
🔄 Đang cập nhật Description cho PBI #{ID}...
```

`ba-update-pbi` sẽ:
1. Xác nhận PBI tồn tại
2. Chuẩn bị phần mô tả ở định dạng Markdown của GitHub
3. Hiển thị preview để người dùng xác nhận lần cuối
4. PATCH lên GitHub Issues

**Nếu người dùng chọn N ở Bước 5:**

```
🚫 Không cập nhật GitHub Issues. Tài liệu chỉ lưu cục bộ tại:
  .agents/business/{ID}-[tên]-srs-[YYYY-MM-DD].md
```

→ Kết thúc.

---

## Tiêu chuẩn chất lượng (Quality Gate)

- [ ] Lấy được dữ liệu từ GitHub Issues REST API (HTTP 200)
- [ ] `Description` (hoặc `AcceptanceCriteria`) không rỗng
- [ ] Giữ nguyên Markdown và làm sạch các đoạn HTML định dạng trên bản dùng để phân tích
- [ ] Đã kiểm tra và xác định đúng chế độ (Viết Mới / Cập nhật Giải pháp)
- [ ] **Chế độ Cập nhật Giải pháp:** Mục 1 và 2 từ GitHub Issues được giữ nguyên, không bị ghi đè
- [ ] `ba-srs-from-draft` chạy đủ 3 sub-skill (ba-solution-design → ba-quality-rules → ba-write-srs)
- [ ] Tài liệu lưu thành công tại `.agents/business/`
- [ ] Người dùng xác nhận trước khi cập nhật GitHub Issues
- [ ] Nếu chọn cập nhật: GitHub Issues trả về HTTP 200 sau PATCH

---

## Cảnh báo

> ⚠️ **CẢNH BÁO #1 – Không lấy được dữ liệu GitHub Issues:** Phải thông báo rõ nguyên nhân (network, authentication, ID không tồn tại, server down) và KHÔNG tự bịa nội dung để phân tích.

> ⚠️ **CẢNH BÁO #2 – Không phân tích được từ đầu vào:** Nếu Description quá ngắn hoặc không đủ thông tin làm đầu vào, dừng và yêu cầu người dùng bổ sung trực tiếp trên GitHub Issues trước.

> ⚠️ **CẢNH BÁO #3 – Không cập nhật được GitHub Issues:** Thông báo lỗi chi tiết (HTTP status, response body) và cung cấp link thủ công để người dùng tự cập nhật.

> ⚠️ **CẢNH BÁO #4 – Không dùng URL UI để fetch:** Chỉ dùng REST API `repos/{owner}/{repo}/issues/{number}`. Link `github.com/{owner}/{repo}/issues/{number}` dành cho BA mở trên trình duyệt.

> ⚠️ **CẢNH BÁO #5 – Ghi đè toàn bộ Description:** Thao tác PATCH sẽ thay thế hoàn toàn nội dung cũ. Luôn hiển thị preview và yêu cầu xác nhận Y trước khi ghi.

> ⚠️ **CẢNH BÁO #6 – Issue cố định:** Luôn dùng đúng repository và số Issue từ Bước 0 khi gọi `ba-update-pbi`. Không hỏi lại người dùng về ID khi đã có.

> ⚠️ **CẢNH BÁO #7 – Không được ghi đè mục 1 & 2 khi đã có:** Nếu Description từ GitHub Issues đã chứa đầy đủ "1. Mục đích" và "2. YC Nghiệp vụ", tuyệt đối không viết lại 2 mục này. Tài liệu cuối phải ghép: giữ nguyên phần mục 1+2 từ GitHub Issues, thay thế từ mục 3 trở đi bằng nội dung phân tích mới.

---

## Output

1. Tài liệu bàn giao hoàn chỉnh lưu tại `.agents/business/{ID}-[tên-chức-năng]-srs-[YYYY-MM-DD].md`
2. Thông báo thành công/thất bại sau PATCH lên GitHub Issues
3. Link trực tiếp đến PBI trên GitHub Issues để BA kiểm tra: `https://github.com/{owner}/{repo}/issues/{ID}`

Nếu môi trường thiếu agent BA hoặc BA Lead, thực hiện lần lượt phần viết và phần rà soát theo checklist của từng vai trò. Ghi rõ khi người viết tự rà soát để BA có thể yêu cầu người khác duyệt.
