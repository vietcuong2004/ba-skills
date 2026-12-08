---
name: ba-github-ycpt
description: Phân tích YCPT từ GitHub Projects. Liệt kê YCPT đã làm rõ nhưng chưa có giải pháp, cho BA chọn mã, lưu giải pháp dự kiến và hỗ trợ viết SRS, review, tạo PBI.
trigger: ba-github-ycpt|lấy YCPT từ GitHub Projects|phân tích YCPT GitHub
metadata:
  trigger: ba-github-ycpt|lấy YCPT từ GitHub Projects|phân tích YCPT GitHub
---

# GitHub Projects YCPT Analyzer – Phân Tích Yêu Cầu Phát Triển

## Mục tiêu

Lấy danh sách **Yêu Cầu Phát Triển (YCPT)** đã làm rõ nhưng chưa có giải pháp từ GitHub Projects, hiển thị để BA chọn, phân tích từng Issue và tạo **file giải pháp dự kiến** theo chuẩn BA. Mỗi YCPT nguồn là một GitHub Issue trong Project. Nhánh bàn giao có thể tạo một PBI riêng và dẫn về YCPT nguồn.

---

## Bước 1 – Lấy danh sách YCPT từ GitHub Projects

Xác định `PROJECT_OWNER`, `PROJECT_NUMBER` và tiêu chí của danh sách YCPT đã làm rõ, chưa có giải pháp từ Project hoặc đầu vào của BA. Chấp nhận URL Project để xác định chủ sở hữu và số. Nếu thiếu Project hoặc chưa rõ nhãn và trạng thái tương ứng, hỏi BA trước khi lọc. Ví dụ dự án dùng nhãn `YCPT`, trạng thái `Đã làm rõ` và nhãn `Đã có giải pháp` để đánh dấu các yêu cầu cần loại ra.

Dùng GitHub CLI đã xác thực, có quyền đọc cả Project lẫn các repository chứa Issue:

```bash
# Ví dụ, thay bộ lọc bằng quy ước thực tế của Project.
YCPT_QUERY='is:issue is:open label:YCPT status:"Đã làm rõ" -label:"Đã có giải pháp"'
gh project item-list "$PROJECT_NUMBER" --owner "$PROJECT_OWNER" --query "$YCPT_QUERY" --limit 100 --format json
```

Chỉ đưa GitHub Issue khớp tiêu chí vào danh sách. Khi kết quả chạm giới hạn, lấy đủ item bằng GraphQL có phân trang rồi đối chiếu cùng tiêu chí. Tương tự, nếu phiên bản CLI hoặc máy chủ không hỗ trợ `--query`, đọc item và trường Project qua GraphQL rồi lọc theo tiêu chí đã xác định. Kiểm tra đủ dữ liệu trước khi chấp nhận lựa chọn `all`.

---

## Bước 2 – Xử lý lỗi API

Nếu lệnh lỗi, phản hồi có lỗi API hoặc không đọc được JSON, báo lệnh hoặc thao tác bị lỗi, mã lỗi nếu có và URL Project để BA kiểm tra. Xác minh đăng nhập bằng `gh auth status`, quyền xem Project và repository, đúng số Project và kết nối mạng. Nếu lỗi mạng tạm thời, thử đọc lại một lần. Dừng nếu vẫn không đọc đủ dữ liệu.

---

## Bước 3 – Làm sạch và trích xuất dữ liệu

| Trường | Nội dung hiển thị |
|---|---|
| Repository và số Issue | Mã đầy đủ `owner/repo#number` để phân biệt các repository |
| Tiêu đề Issue | Tiêu đề yêu cầu |
| `body` của Issue | Ghi chú hoặc mô tả vấn đề |
| `comments` của Issue | Nội dung bổ sung. Khi mô tả rỗng, dùng bình luận cuối nếu có |
| Trường `Status` của Project item | Trạng thái YCPT trong Project |

Dùng URL Issue khi cần đọc mô tả hoặc bình luận đầy đủ, chẳng hạn `gh issue view "$ISSUE_URL" --json number,title,body,comments,url`. Dùng trường `Status` từ item trong Project. Giữ cấu trúc Markdown và đường dẫn, bỏ dòng trống thừa khi tạo phần tóm tắt. Nếu không truy cập được một Issue, báo rõ mã hoặc URL và bỏ qua mục đó.

---

## Bước 4 – Hiển thị danh sách YCPT

Sau khi lấy và xử lý xong, hiển thị theo format:

```
✅ Lấy dữ liệu thành công – [N] yêu cầu phát triển
────────────────────────────────────

 #  | Mã GitHub Issue    | Tiêu đề                              | Ghi chú (tóm tắt)
----|------------|--------------------------------------|-------------------
 1  | owner/repo#42    | [summary]                            | [50 ký tự đầu của description...]
 2  | owner/repo#42    | [summary]                            | [50 ký tự đầu của description...]
...

────────────────────────────────────
```

Nếu danh sách rỗng (0 issues):
```
⚠️ Project không có YCPT khớp tiêu chí đã chọn.
Kiểm tra lại tại: [URL Project và bộ lọc đã dùng]
```
→ Dừng.

---

## Bước 5 – Hỏi người dùng chọn mã cần phân tích

Sau khi hiển thị danh sách, hỏi:

```
────────────────────────────────────
❓ Bạn muốn phân tích giải pháp cho mã GitHub Issue nào?

Nhập số thứ tự hoặc mã GitHub Issue (cách nhau bằng dấu phẩy).
Ví dụ: 1, 3, 5  hoặc  owner/repo#42, owner/repo#57
Nhập "all" để phân tích tất cả.
────────────────────────────────────
```

**Chờ input từ người dùng.** Sau khi nhận input, xác định danh sách mã GitHub Issue cần phân tích.

---

## Bước 6 – Phân tích từng mã GitHub Issue được chọn

Với mỗi mã GitHub Issue trong danh sách đã chọn:

### 6.1 Kiểm tra nội dung đủ để phân tích

Nếu `mô tả YCPT` của mã đó **rỗng, null, hoặc chỉ có 1-2 từ không rõ nghĩa:**

```
⚠️ owner/repo#42 – [summary]
   Mô tả vấn đề không đủ để phân tích giải pháp.
   Nội dung hiện tại: "[mô tả YCPT hoặc (rỗng)]"
   → Bỏ qua mã này.
```

Nếu mô tả YCPT đủ rõ → tiến hành phân tích.

### 6.2 Phân tích nghiệp vụ từ mô tả YCPT

Dựa vào **mô tả YCPT và các bình luận làm rõ yêu cầu** của mã GitHub Issue, kết hợp với **đọc code hiện tại** (nếu cần để hiểu phần mềm đang làm gì), phân tích:

1. **Mô tả nghiệp vụ chi tiết:** Bài toán là gì? Ai làm gì? Ảnh hưởng đến phần nào?
2. **Giải pháp sơ bộ:** Luồng nghiệp vụ sau khi có tính năng mới (theo góc nhìn BA – không phải code dev)
3. **Mức độ phức tạp:** Đánh giá dựa trên số lượng màn hình/luồng/module ảnh hưởng

**Thông báo tiến trình:**
```
🔍 Đang phân tích: owner/repo#42 – [summary]...
```

### 6.3 Đánh giá mức độ phức tạp

| Mức | Tiêu chí |
|-----|----------|
| **Cao** | Ảnh hưởng nhiều module, thay đổi luồng nghiệp vụ hiện tại, cần thiết kế lại màn hình, ảnh hưởng report/xuất dữ liệu |
| **Vừa** | Bổ sung tính năng mới trong module hiện tại, thêm trường/logic, không thay đổi luồng chính |
| **Thấp** | Sửa hiển thị, thêm validate, điều chỉnh nhỏ trong 1 màn hình, không ảnh hưởng nghiệp vụ khác |

---

## Bước 7 – Tạo file giải pháp

Với mỗi mã GitHub Issue đã phân tích thành công, tạo file tại thư mục `.agents/ycpt/`:

**Tên file:** `[MÃ FILE]_YCPT_[Tên yêu cầu].md`
- Mã file: dùng `owner__repo__number`, ví dụ `owner__repo__42` cho `owner/repo#42`.
- Tên yêu cầu: lấy từ `summary`, bỏ ký tự đặc biệt, thay space bằng `_`, giới hạn 50 ký tự
- Ví dụ: `owner__repo__42_YCPT_Them_truong_ghi_chu_cho_phieu_nghi.md`

**Template nội dung file (Markdown):**

````markdown
# [MÃ FILE] – [summary đầy đủ]

| Trường | Giá trị |
|--------|---------|
| Mã GitHub Issue | [key] |
| Ngày phân tích | [ngày hiện tại] |
| Trạng thái Project | [Status của item] |

---

## I. Tiêu đề yêu cầu

[summary đầy đủ]

## II. Mô tả nghiệp vụ chi tiết

[Diễn giải chi tiết bài toán nghiệp vụ từ mô tả YCPT, làm rõ:
- Người dùng đang gặp vấn đề gì?
- Luồng hiện tại đang xử lý thế nào?
- Tại sao cần thay đổi/bổ sung?
- Các trường hợp/nghiệp vụ liên quan]

## III. Giải pháp sơ bộ

[Mô tả luồng nghiệp vụ mới ngắn gọn theo góc nhìn BA:
- Người dùng thao tác gì ở màn hình nào?
- Hệ thống xử lý ra sao?
- Kết quả hiển thị/lưu trữ như thế nào?
KHÔNG mô tả theo cách code dev – chỉ mô tả nghiệp vụ]

## IV. Mức độ phức tạp của giải pháp

**Mức độ:** [Cao / Vừa / Thấp]

**Lý do:** [Giải thích tại sao đánh giá mức này]
````

**Tạo thư mục `.agents/ycpt/` nếu chưa tồn tại** trước khi ghi file.

---

## Bước 8 – Tổng kết

Sau khi hoàn thành tất cả mã được chọn, hiển thị tổng kết:

```
────────────────────────────────────
✅ Hoàn thành phân tích YCPT GitHub Projects

📊 Kết quả:
- Đã phân tích: [N] mã GitHub Issue
- Đã tạo file : [N] file giải pháp tại thư mục .agents/ycpt/
- Bỏ qua     : [N] mã (mô tả không đủ rõ)

📄 Danh sách file đã tạo:
  - .agents/ycpt/[tên file 1]
  - .agents/ycpt/[tên file 2]
  ...
────────────────────────────────────
```

---

## Bước 9 – Gợi ý tạo PBI trên GitHub Issues

Sau khi hiển thị tổng kết, **hỏi người dùng với từng mã GitHub Issue đã phân tích thành công:**

```
────────────────────────────────────
❓ Bạn có muốn tạo PBI trên GitHub Issues không?

Nhập "có" hoặc "không" (hoặc số thứ tự mã GitHub Issue để chọn riêng lẻ).
────────────────────────────────────
```

**Chờ input từ người dùng.**

---

### Nếu người dùng chọn "Không" → Dừng, kết thúc luồng.

---

### Nếu người dùng chọn "Có" – thực hiện tuần tự theo từng mã GitHub Issue:

#### 9.1 Spawn agent BA để viết tài liệu bàn giao đầy đủ

Với **mỗi mã GitHub Issue** được chọn, spawn một **agent BA mới** (subagent_type: `ba`) và giao nhiệm vụ:

```
Đọc file giải pháp sơ bộ tại: .agents/ycpt/[tên file .md]

Thực thi skill /ba-srs-from-draft:
- Tên tính năng: [summary của Issue]
- Vấn đề: [mô tả từ section II trong file]
- Giải pháp sơ bộ: [nội dung từ section III trong file]
- Mã GitHub Issue nguồn: [key]

Sau khi viết xong tài liệu bàn giao, lưu kết quả vào file:
  .agents/ycpt/[MÃ FILE]_SRS_[tên tính năng].md

Báo cáo đường dẫn file khi hoàn thành. Bỏ qua bước đồng bộ GitHub trong ba-srs-from-draft vì bước 9.5 xử lý việc tạo PBI.
```

Thông báo tiến trình:
```
🚀 Đang spawn BA agent để viết tài liệu bàn giao cho [key]...
```

#### 9.2 Spawn agent BA Lead để review

Sau khi agent viết tài liệu hoàn thành, spawn **agent BA Lead** (subagent_type: `balead`) để review:

```
Đọc file tài liệu bàn giao tại: .agents/ycpt/[MÃ FILE]_SRS_[tên tính năng].md

Thực hiện quy trình review chuẩn:
- Kiểm tra cấu trúc đủ 4 mục (Yêu cầu nghiệp vụ / Giải pháp sơ bộ / Giải pháp chi tiết / Ảnh hưởng)
- Đọc skill ba-quality-rules và đối chiếu với bộ quy tắc tiện dụng chung AMIS Chấm công
- Nếu thiếu → bổ sung trực tiếp vào file, ghi chú [BA Lead bổ sung] cho những phần đã thêm
- Nếu đạt → xác nhận "Tài liệu đã đạt chất lượng"

Báo cáo kết quả review khi hoàn thành.
```

Thông báo tiến trình:
```
🔍 Đang spawn BA Lead agent để review tài liệu [key]...
```

#### 9.3 Hiển thị nội dung file tài liệu bàn giao

Sau khi review xong, **đọc và hiển thị toàn bộ nội dung** file `.agents/ycpt/[MÃ FILE]_SRS_[tên tính năng].md` để người dùng xem trước khi đẩy lên GitHub Issues.

#### 9.4 Hỏi xác nhận trước khi tạo PBI

```
────────────────────────────────────
📋 Tài liệu bàn giao cho [key] đã sẵn sàng (xem nội dung ở trên).

❓ Xác nhận tạo PBI trên GitHub Issues với tài liệu này không?
Nhập "có" để tiếp tục, "không" để bỏ qua mã này.
────────────────────────────────────
```

#### 9.5 Gọi skill /ba-insert-pbi để tạo PBI

Nếu người dùng xác nhận "Có", thực thi skill `/ba-insert-pbi` với:
- **Title:** [summary của Issue]
- **Description:** nội dung Markdown của file tài liệu bàn giao, kèm link Issue YCPT nguồn ngay dưới tiêu đề tài liệu.
- **Repository và GitHub Project:** dùng cấu hình mặc định của dự án
- **Iteration:** hỏi người dùng sprint trước khi tạo

Thông báo sau khi tạo xong:
```
✅ Đã tạo PBI thành công cho [key]!
🔗 Link GitHub Issue: [URL Issue vừa tạo]
```

---

## Tiêu chuẩn chất lượng (Quality Gate)

- [ ] Gọi GitHub Projects và GitHub Issues API thành công
- [ ] Trích xuất được mã Issue, tiêu đề, trạng thái Project và mô tả YCPT
- [ ] Đọc được Markdown và bình luận cần thiết của Issue
- [ ] Hiển thị đúng danh sách trước khi hỏi người dùng
- [ ] Không phân tích mã có mô tả YCPT không rõ (thông báo bỏ qua)
- [ ] File giải pháp đủ 4 mục theo template, định dạng `.md`
- [ ] File được tạo đúng tên và đúng thư mục `.agents/ycpt/`
- [ ] Sau tổng kết có hỏi người dùng về việc tạo PBI trên GitHub Issues
- [ ] Nếu chọn "Có": spawn BA agent chạy `/ba-srs-from-draft` → spawn BA Lead agent review → hiển thị file → gọi `/ba-insert-pbi`

---

## Cảnh báo

> ⚠️ **Nếu không lấy được dữ liệu từ GitHub Projects:** Thông báo rõ nguyên nhân (network, authentication, Project hoặc tiêu chí lọc không hợp lệ, server down) và KHÔNG tự bịa danh sách YCPT.

> ⚠️ **Nếu description quá ngắn/mơ hồ:** Thông báo bỏ qua mã đó thay vì đưa ra giải pháp sai.

> ⚠️ **Phần III – Giải pháp sơ bộ:** Chỉ mô tả nghiệp vụ theo góc nhìn BA (luồng người dùng, màn hình, kết quả). KHÔNG mô tả theo cách dev code (API, database, function).

> ⚠️ Dùng GitHub CLI hoặc GraphQL API để đọc dữ liệu. URL Project và Issue dùng để BA mở kiểm tra.


Nếu môi trường thiếu agent BA hoặc BA Lead, thực hiện lần lượt phần viết và phần rà soát theo checklist của từng vai trò. Ghi rõ khi người viết tự rà soát để BA có thể yêu cầu người khác duyệt.
