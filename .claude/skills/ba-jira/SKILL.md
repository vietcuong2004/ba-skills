---
name: ba-jira
description: Lấy danh sách YCPT đã làm rõ chưa có giải pháp từ JIRA filter 29384, hiển thị Mã JIRA/Tiêu đề/Ghi chú, hỏi người dùng chọn mã cần phân tích, rồi tạo file giải pháp dự kiến vào folder .agents/ycpt/.
trigger: ba-jira|jira-ycpt|phân tích YCPT JIRA|phân tích yêu cầu phát triển JIRA|xử lý YCPT tồn đã duyệt|phân tích yêu cầu phát triển|YCPT JIRA|lấy YCPT
metadata:
  trigger: ba-jira|jira-ycpt|phân tích YCPT JIRA|phân tích yêu cầu phát triển JIRA|xử lý YCPT tồn đã duyệt|phân tích yêu cầu phát triển|YCPT JIRA|lấy YCPT
---

# JIRA YCPT Analyzer – Phân Tích Yêu Cầu Phát Triển

## Mục tiêu

Lấy danh sách **Yêu Cầu Phát Triển (YCPT)** đã làm rõ nhưng chưa có giải pháp từ JIRA filter 29384, hiển thị để BA nắm được tình trạng, sau đó phân tích từng mã JIRA được chọn và tạo **file giải pháp dự kiến** theo chuẩn BA.

---

## Bước 1 – Gọi JIRA REST API để lấy danh sách YCPT

**URL:**
```
${JIRA_URL}/rest/api/2/search?jql=filter=29384&fields=key,summary,customfield_10206,comment,status&maxResults=100
```

**Thực thi bằng curl với Basic Auth:**
```bash
if [ -f .agents/jira.env ]; then
  set -a; source <(grep -E '^[A-Z_]+=.+' .agents/jira.env); set +a
fi
curl -s -u "$JIRA_CRED" \
  "${JIRA_URL}/rest/api/2/search?jql=filter=29384&fields=key,summary,customfield_10206,comment,status&maxResults=100"
```

**Nếu curl thất bại, thử lại với flag `--max-time 30`:**
```bash
if [ -f .agents/jira.env ]; then
  set -a; source <(grep -E '^[A-Z_]+=.+' .agents/jira.env); set +a
fi
curl -s --max-time 30 -u "$JIRA_CRED" \
  "${JIRA_URL}/rest/api/2/search?jql=filter=29384&fields=key,summary,customfield_10206,comment,status&maxResults=100"
```

> ⚠️ Dùng double quotes cho URL để bash không expand ký tự đặc biệt.
> ⚠️ Nếu server trả lỗi 401 → thử thêm header `-H "Content-Type: application/json"`.

---

## Bước 2 – Xử lý lỗi API

**Nếu HTTP response không phải 200 OK hoặc không parse được JSON:**

```
❌ Không thể lấy dữ liệu từ JIRA.

Thông tin lỗi:
- HTTP Status: [status code nếu có]
- URL đã gọi: ${JIRA_URL}/rest/api/2/search?jql=filter=29384
- Nguyên nhân có thể:
  1. Không có quyền truy cập (authentication failed – sai tài khoản/mật khẩu)
  2. Filter #29384 không tồn tại hoặc không có quyền xem
  3. JIRA server không phản hồi (network/firewall/VPN)
  4. URL JIRA sai (kiểm tra lại domain: ${JIRA_URL})

Kiểm tra thủ công tại: ${JIRA_URL}/issues/?filter=29384
```

→ Dừng, không tiếp tục.

---

## Bước 3 – Làm sạch và trích xuất dữ liệu

Từ JSON response (`issues[]`), với mỗi issue trích xuất:

| Field JIRA | Nội dung hiển thị |
|------------|------------------|
| `key` | Mã JIRA (vd: TS-1234) |
| `fields.summary` | Tiêu đề yêu cầu |
| `fields.customfield_10206` | Ghi chú / Mô tả vấn đề |
| `fields.comment.comments` | Comments (nếu customfield_10206 rỗng, fallback sang comment cuối cùng) |
| `fields.status.name` | Trạng thái |

**Làm sạch HTML trong customfield_10206/comment:**
1. Loại bỏ HTML tags (`<p>`, `<br>`, `<ul>`, `<li>`, `<strong>`, `<em>`, `<span>`, v.v.)
2. Decode HTML entities (`&amp;` → `&`, `&lt;` → `<`, `&gt;` → `>`, `&nbsp;` → space)
3. Loại bỏ dòng trống thừa, giữ cấu trúc đọc được

---

## Bước 4 – Hiển thị danh sách YCPT

Sau khi lấy và xử lý xong, hiển thị theo format:

```
✅ Lấy dữ liệu thành công – [N] yêu cầu phát triển
────────────────────────────────────

 #  | Mã JIRA    | Tiêu đề                              | Ghi chú (tóm tắt)
----|------------|--------------------------------------|-------------------
 1  | TS-XXXX    | [summary]                            | [50 ký tự đầu của description...]
 2  | TS-XXXX    | [summary]                            | [50 ký tự đầu của description...]
...

────────────────────────────────────
```

Nếu danh sách rỗng (0 issues):
```
⚠️ Filter #29384 không có YCPT nào hoặc tất cả đã có giải pháp.
Kiểm tra lại tại: ${JIRA_URL}/issues/?filter=29384
```
→ Dừng.

---

## Bước 5 – Hỏi người dùng chọn mã cần phân tích

Sau khi hiển thị danh sách, hỏi:

```
────────────────────────────────────
❓ Bạn muốn phân tích giải pháp cho mã JIRA nào?

Nhập số thứ tự hoặc mã JIRA (cách nhau bằng dấu phẩy).
Ví dụ: 1, 3, 5  hoặc  TS-1234, TS-1256
Nhập "all" để phân tích tất cả.
────────────────────────────────────
```

**Chờ input từ người dùng.** Sau khi nhận input, xác định danh sách mã JIRA cần phân tích.

---

## Bước 6 – Phân tích từng mã JIRA được chọn

Với mỗi mã JIRA trong danh sách đã chọn:

### 6.1 Kiểm tra nội dung đủ để phân tích

Nếu `customfield_10206` của mã đó **rỗng, null, hoặc chỉ có 1-2 từ không rõ nghĩa:**

```
⚠️ TS-XXXX – [summary]
   Mô tả vấn đề không đủ để phân tích giải pháp.
   Nội dung hiện tại: "[customfield_10206 hoặc (rỗng)]"
   → Bỏ qua mã này.
```

Nếu customfield_10206 đủ rõ → tiến hành phân tích.

### 6.2 Phân tích nghiệp vụ từ customfield_10206

Dựa vào **customfield_10206 và comment** của mã JIRA, kết hợp với **đọc code hiện tại** (nếu cần để hiểu phần mềm đang làm gì), phân tích:

1. **Mô tả nghiệp vụ chi tiết:** Bài toán là gì? Ai làm gì? Ảnh hưởng đến phần nào?
2. **Giải pháp sơ bộ:** Luồng nghiệp vụ sau khi có tính năng mới (theo góc nhìn BA – không phải code dev)
3. **Mức độ phức tạp:** Đánh giá dựa trên số lượng màn hình/luồng/module ảnh hưởng

**Thông báo tiến trình:**
```
🔍 Đang phân tích: TS-XXXX – [summary]...
```

### 6.3 Đánh giá mức độ phức tạp

| Mức | Tiêu chí |
|-----|----------|
| **Cao** | Ảnh hưởng nhiều module, thay đổi luồng nghiệp vụ hiện tại, cần thiết kế lại màn hình, ảnh hưởng report/xuất dữ liệu |
| **Vừa** | Bổ sung tính năng mới trong module hiện tại, thêm trường/logic, không thay đổi luồng chính |
| **Thấp** | Sửa hiển thị, thêm validate, điều chỉnh nhỏ trong 1 màn hình, không ảnh hưởng nghiệp vụ khác |

---

## Bước 7 – Tạo file giải pháp

Với mỗi mã JIRA đã phân tích thành công, tạo file tại thư mục `.agents/ycpt/`:

**Tên file:** `[MÃ JIRA]_YCPT_[Tên yêu cầu].md`
- Tên yêu cầu: lấy từ `summary`, bỏ ký tự đặc biệt, thay space bằng `_`, giới hạn 50 ký tự
- Ví dụ: `TS-1234_YCPT_Them_truong_ghi_chu_cho_phieu_nghi.md`

**Template nội dung file (Markdown):**

````markdown
# [MÃ JIRA] – [summary đầy đủ]

| Trường | Giá trị |
|--------|---------|
| Mã JIRA | [key] |
| Ngày phân tích | [ngày hiện tại] |
| Trạng thái JIRA | [status.name] |

---

## I. Tiêu đề yêu cầu

[summary đầy đủ]

## II. Mô tả nghiệp vụ chi tiết

[Diễn giải chi tiết bài toán nghiệp vụ từ customfield_10206, làm rõ:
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
✅ Hoàn thành phân tích YCPT JIRA

📊 Kết quả:
- Đã phân tích: [N] mã JIRA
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

Sau khi hiển thị tổng kết, **hỏi người dùng với từng mã JIRA đã phân tích thành công:**

```
────────────────────────────────────
❓ Bạn có muốn tạo PBI trên GitHub Issues không?

Nhập "có" hoặc "không" (hoặc số thứ tự mã JIRA để chọn riêng lẻ).
────────────────────────────────────
```

**Chờ input từ người dùng.**

---

### Nếu người dùng chọn "Không" → Dừng, kết thúc luồng.

---

### Nếu người dùng chọn "Có" – thực hiện tuần tự theo từng mã JIRA:

#### 9.1 Spawn agent BA để viết tài liệu bàn giao đầy đủ

Với **mỗi mã JIRA** được chọn, spawn một **agent BA mới** (subagent_type: `ba`) và giao nhiệm vụ:

```
Đọc file giải pháp sơ bộ tại: .agents/ycpt/[tên file .md]

Thực thi skill /ba-srs-from-draft:
- Tên tính năng: [summary của JIRA]
- Vấn đề: [mô tả từ section II trong file]
- Giải pháp sơ bộ: [nội dung từ section III trong file]
- Mã JIRA nguồn: [key]

Sau khi viết xong tài liệu bàn giao, lưu kết quả vào file:
  .agents/ycpt/[MÃ JIRA]_SRS_[tên tính năng].md

Báo cáo đường dẫn file khi hoàn thành.
```

Thông báo tiến trình:
```
🚀 Đang spawn BA agent để viết tài liệu bàn giao cho [key]...
```

#### 9.2 Spawn agent BA Lead để review

Sau khi agent viết tài liệu hoàn thành, spawn **agent BA Lead** (subagent_type: `balead`) để review:

```
Đọc file tài liệu bàn giao tại: .agents/ycpt/[MÃ JIRA]_SRS_[tên tính năng].md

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

Sau khi review xong, **đọc và hiển thị toàn bộ nội dung** file `.agents/ycpt/[MÃ JIRA]_SRS_[tên tính năng].md` để người dùng xem trước khi đẩy lên GitHub Issues.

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
- **Title:** [summary của JIRA]
- **Description:** nội dung Markdown của file tài liệu bàn giao
- **Repository và GitHub Project:** dùng cấu hình mặc định của dự án
- **Iteration:** hỏi người dùng sprint trước khi tạo

Thông báo sau khi tạo xong:
```
✅ Đã tạo PBI thành công cho [key]!
🔗 Link GitHub Issue: [URL Issue vừa tạo]
```

---

## Tiêu chuẩn chất lượng (Quality Gate)

- [ ] Gọi JIRA REST API thành công (HTTP 200)
- [ ] Trích xuất được `key`, `summary`, `customfield_10206` cho mỗi issue
- [ ] HTML tags đã được loại bỏ khỏi customfield_10206
- [ ] Hiển thị đúng danh sách trước khi hỏi người dùng
- [ ] Không phân tích mã có customfield_10206 không rõ (thông báo bỏ qua)
- [ ] File giải pháp đủ 4 mục theo template, định dạng `.md`
- [ ] File được tạo đúng tên và đúng thư mục `.agents/ycpt/`
- [ ] Sau tổng kết có hỏi người dùng về việc tạo PBI trên GitHub Issues
- [ ] Nếu chọn "Có": spawn BA agent chạy `/ba-srs-from-draft` → spawn BA Lead agent review → hiển thị file → gọi `/ba-insert-pbi`

---

## Cảnh báo

> ⚠️ **Nếu không lấy được dữ liệu từ JIRA:** Thông báo rõ nguyên nhân (network, authentication, filter không tồn tại, server down) và KHÔNG tự bịa danh sách YCPT.

> ⚠️ **Nếu description quá ngắn/mơ hồ:** Thông báo bỏ qua mã đó thay vì đưa ra giải pháp sai.

> ⚠️ **Phần III – Giải pháp sơ bộ:** Chỉ mô tả nghiệp vụ theo góc nhìn BA (luồng người dùng, màn hình, kết quả). KHÔNG mô tả theo cách dev code (API, database, function).

> ⚠️ **Không dùng URL UI** của JIRA để fetch data – chỉ dùng REST API (`/rest/api/2/search`).


Nếu môi trường thiếu agent BA hoặc BA Lead, thực hiện lần lượt phần viết và phần rà soát theo checklist của từng vai trò. Ghi rõ khi người viết tự rà soát để BA có thể yêu cầu người khác duyệt.
