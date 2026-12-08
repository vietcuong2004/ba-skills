---
name: ba-jira
description: Lấy danh sách YCPT đã làm rõ chưa có giải pháp từ bộ lọc hoặc JQL được cấu hình cho dự án Jira, hiển thị Mã JIRA/Tiêu đề/Ghi chú, hỏi người dùng chọn mã cần phân tích, rồi tạo file giải pháp dự kiến vào folder .agents/ycpt/.
trigger: ba-jira|jira-ycpt|phân tích YCPT JIRA|phân tích yêu cầu phát triển JIRA|xử lý YCPT tồn đã duyệt|phân tích yêu cầu phát triển|YCPT JIRA|lấy YCPT
metadata:
  trigger: ba-jira|jira-ycpt|phân tích YCPT JIRA|phân tích yêu cầu phát triển JIRA|xử lý YCPT tồn đã duyệt|phân tích yêu cầu phát triển|YCPT JIRA|lấy YCPT
---

# JIRA YCPT Analyzer – Phân Tích Yêu Cầu Phát Triển

## Mục tiêu

Lấy danh sách **Yêu Cầu Phát Triển (YCPT)** đã làm rõ nhưng chưa có giải pháp từ bộ lọc hoặc JQL được cấu hình cho dự án Jira, hiển thị để BA nắm được tình trạng, sau đó phân tích từng mã JIRA được chọn và tạo **file giải pháp dự kiến** theo chuẩn BA.

---

## Bước 1 – Xác định cấu hình và lấy danh sách YCPT

Đọc cấu hình ở gốc dự án từ `.agents/jira.env` hoặc biến môi trường. Tệp này dùng cú pháp khai báo biến Bash và chỉ lấy từ cấu hình cục bộ do BA thiết lập. Khi có tệp, giá trị trong tệp ghi đè các biến cùng tên của phiên shell. Dùng tiêu chí lọc BA nhập cho lần chạy trước, sau đó dùng `JIRA_JQL` nếu có, cuối cùng dùng `JIRA_FILTER_ID`. Khi thiếu cả ba, hỏi BA chọn bộ lọc hoặc cung cấp JQL để nhận diện YCPT đã làm rõ và chưa có giải pháp.

| Biến | Cách dùng |
|---|---|
| `JIRA_URL` | URL gốc dành cho API. Với Jira Cloud dùng token có scope, dùng URL API Gateway theo hướng dẫn cài đặt. |
| `JIRA_KIND` | `cloud` gọi `/rest/api/2/search/jql`, `data-center` gọi `/rest/api/2/search`. Nếu chưa đặt, suy ra Cloud từ host `*.atlassian.net` hoặc `api.atlassian.com`. Các host còn lại mặc định dùng Data Center. |
| `JIRA_CRED` hoặc `JIRA_TOKEN` | `JIRA_CRED` chứa cặp tên đăng nhập và mật khẩu/API token cho Basic Auth. Nếu đặt `JIRA_TOKEN`, dùng Bearer cho Jira Data Center hoặc cấu hình đã được quản trị viên cấp quyền theo cách này. |
| `JIRA_JQL` hoặc `JIRA_FILTER_ID` | JQL đầy đủ hoặc ID dạng số của bộ lọc đã lưu. |
| `JIRA_NOTES_FIELD` | Tùy chọn. ID trường chứa ghi chú YCPT, ví dụ `customfield_12345`. Khi trường này thiếu hoặc rỗng, dùng `description` rồi tới bình luận cuối có nội dung. |
| `JIRA_WEB_URL` | Tùy chọn. URL site để mở yêu cầu trong trình duyệt. Cung cấp URL này nếu API đi qua `api.atlassian.com`. |
| `BA_QUALITY_RULES_FILE` | Tùy chọn. Đường dẫn tới bộ quy tắc chất lượng của dự án, dùng ở bước 9. |

Ví dụ chạy một trang từ Bash. Nếu BA cung cấp JQL riêng cho lần chạy, dùng giá trị đó làm `JIRA_JQL` sau khi nạp cấu hình. Khi BA chỉ định bộ lọc đã lưu, đặt `JIRA_JQL` thành `filter=<ID>` cho lần chạy đó.

```bash
if [[ -f .agents/jira.env ]]; then
  source .agents/jira.env || exit 1
fi
: "${JIRA_URL:?Thieu JIRA_URL}"
base_url=${JIRA_URL%/}
jira_kind=${JIRA_KIND:-}
if [[ -z "$jira_kind" ]]; then
  host=${base_url#*://}
  host=${host%%/*}
  case "$host" in
    *.atlassian.net|api.atlassian.com) jira_kind=cloud ;;
    *) jira_kind=data-center ;;
  esac
fi

case "$jira_kind" in
  cloud) search_path='/rest/api/2/search/jql' ;;
  data-center) search_path='/rest/api/2/search' ;;
  *) echo 'JIRA_KIND must be cloud or data-center' >&2; exit 1 ;;
esac

jql=${JIRA_JQL:-}
if [[ -z "$jql" ]]; then
  [[ ${JIRA_FILTER_ID:-} =~ ^[0-9]+$ ]] || { echo 'Set JIRA_JQL or a numeric JIRA_FILTER_ID' >&2; exit 1; }
  jql="filter=$JIRA_FILTER_ID"
fi

if [[ -n "${JIRA_TOKEN:-}" ]]; then
  auth=(-H "Authorization: Bearer $JIRA_TOKEN")
else
  : "${JIRA_CRED:?Thieu JIRA_CRED hoac JIRA_TOKEN}"
  auth=(-u "$JIRA_CRED")
fi
fields='key,summary,description,comment,status'
if [[ -n "${JIRA_NOTES_FIELD:-}" ]]; then
  fields+=",$JIRA_NOTES_FIELD"
fi

curl -fsS --max-time 30 "${auth[@]}" -H 'Accept: application/json' \
  --get "$base_url$search_path" \
  --data-urlencode "jql=$jql" \
  --data-urlencode "fields=$fields" \
  --data-urlencode 'maxResults=100'
```

Với Cloud, đọc trang kế tiếp bằng tham số `nextPageToken` từ phản hồi cho tới trang cuối. Với Data Center, dùng `startAt`, tăng theo số Issue thực nhận và dừng khi đã đạt `total`. Giữ nguyên JQL và các trường khi chuyển trang. Nếu gặp timeout hoặc lỗi mạng, thử lại trang đó một lần. Chỉ báo đã lấy đủ và chấp nhận lựa chọn `all` khi toàn bộ trang đã đọc thành công.

---

## Bước 2 – Xử lý lỗi API

Nếu lệnh lỗi hoặc phản hồi không có mảng `issues`, báo endpoint, mã HTTP nếu có và nguyên nhân có thể kiểm tra. Kiểm tra URL, mạng/VPN, thông tin xác thực, quyền xem bộ lọc/dự án và tính hợp lệ của JQL. Với trường ghi chú không tồn tại, báo BA để sửa ID hoặc dùng `description` theo xác nhận. Khi cần BA kiểm tra trên giao diện, dùng `JIRA_WEB_URL` nếu có, hoặc URL Jira gốc nếu đó là URL site. Dừng luồng nếu chưa đọc được dữ liệu cần thiết.

---

## Bước 3 – Làm sạch và trích xuất dữ liệu

| Field Jira | Nội dung hiển thị |
|---|---|
| `key` | Mã Jira |
| `fields.summary` | Tiêu đề yêu cầu |
| `fields[JIRA_NOTES_FIELD]` | Ghi chú hoặc mô tả vấn đề khi đã cấu hình trường và trường có nội dung |
| `fields.description` | Mô tả gốc khi trường ghi chú chưa được cấu hình hoặc rỗng |
| `fields.comment.comments` | Bình luận bổ sung. Nếu mô tả và ghi chú đều rỗng, dùng bình luận cuối có nội dung. Khi phản hồi chỉ có một phần danh sách bình luận, đọc các trang bình luận cần thiết để xác định bình luận cuối. |
| `fields.status.name` | Trạng thái |

Gọi giá trị đã chọn theo thứ tự trên là **mô tả YCPT**. Với HTML, giữ ngắt đoạn khi loại thẻ và giải mã các entity như `&amp;`, `&lt;`, `&gt;`, `&nbsp;`. Với nội dung dạng JSON có cấu trúc, trích xuất văn bản và giữ thứ tự đoạn, tiêu đề, danh sách. Bỏ dòng trống thừa khi tạo bản tóm tắt.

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
⚠️ Không có YCPT khớp bộ lọc hoặc JQL đang dùng.
Kiểm tra lại tiêu chí và quyền xem trên site Jira của dự án.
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

Nếu `mô tả YCPT` của mã đó **rỗng, null, hoặc chỉ có 1-2 từ không rõ nghĩa:**

```
⚠️ TS-XXXX – [summary]
   Mô tả vấn đề không đủ để phân tích giải pháp.
   Nội dung hiện tại: "[mô tả YCPT hoặc (rỗng)]"
   → Bỏ qua mã này.
```

Nếu mô tả YCPT đủ rõ → tiến hành phân tích.

### 6.2 Phân tích nghiệp vụ từ mô tả YCPT

Dựa vào **mô tả YCPT và comment** của mã JIRA, kết hợp với **đọc code hiện tại** (nếu cần để hiểu phần mềm đang làm gì), phân tích:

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
- Dùng đường dẫn và tên module từ repository hiện tại.
- Ở bước kiểm tra chất lượng, dùng BA_QUALITY_RULES_FILE hoặc tiêu chuẩn BA cung cấp. Các quy tắc dành riêng cho dự án khác chỉ áp dụng khi BA xác nhận dùng chúng. Nếu chưa có bộ quy tắc riêng, rà soát theo yêu cầu nguồn và checklist ba-write-srs.
- Dừng sau khi lưu SRS. Bước 9.5 của skill này thực hiện đồng bộ GitHub sau khi BA xác nhận.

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
- Kiểm tra đủ 4 mục SRS theo ba-write-srs, gồm Mục đích, Yêu cầu nghiệp vụ, Giải pháp phần mềm và phạm vi ảnh hưởng, Yêu cầu hiệu năng và bảo mật.
- Đối chiếu bộ quy tắc của dự án trong BA_QUALITY_RULES_FILE hoặc tài liệu tiêu chuẩn BA đã cung cấp. Nếu thiếu bộ quy tắc riêng, rà soát theo yêu cầu nguồn, cấu trúc SRS và checklist của ba-write-srs.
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
- [ ] Trích xuất được `key`, `summary` và mô tả YCPT theo nguồn đã cấu hình hoặc nguồn dự phòng
- [ ] Mô tả YCPT đã được chuẩn hóa thành văn bản đọc được
- [ ] Hiển thị đúng danh sách trước khi hỏi người dùng
- [ ] Không phân tích mã có mô tả YCPT không rõ (thông báo bỏ qua)
- [ ] File giải pháp đủ 4 mục theo template, định dạng `.md`
- [ ] File được tạo đúng tên và đúng thư mục `.agents/ycpt/`
- [ ] Sau tổng kết có hỏi người dùng về việc tạo PBI trên GitHub Issues
- [ ] Nếu chọn "Có": spawn BA agent chạy `/ba-srs-from-draft` → spawn BA Lead agent review → hiển thị file → gọi `/ba-insert-pbi`

---

## Cảnh báo

> ⚠️ **Nếu không lấy được dữ liệu từ JIRA:** Thông báo rõ nguyên nhân (network, authentication, filter không tồn tại, server down) và KHÔNG tự bịa danh sách YCPT.

> ⚠️ **Nếu description quá ngắn/mơ hồ:** Thông báo bỏ qua mã đó thay vì đưa ra giải pháp sai.

> ⚠️ **Phần III – Giải pháp sơ bộ:** Chỉ mô tả nghiệp vụ theo góc nhìn BA (luồng người dùng, màn hình, kết quả). KHÔNG mô tả theo cách dev code (API, database, function).

> ⚠️ Đọc dữ liệu qua Jira REST API tương ứng với môi trường. Dùng URL site để BA mở và kiểm tra yêu cầu.


Nếu môi trường thiếu agent BA hoặc BA Lead, thực hiện lần lượt phần viết và phần rà soát theo checklist của từng vai trò. Ghi rõ khi người viết tự rà soát để BA có thể yêu cầu người khác duyệt.
