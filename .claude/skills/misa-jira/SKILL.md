---
name: misa-jira
description: >
  Đọc và hiển thị chi tiết một issue trên Jira MISA theo mã hoặc URL /browse/,
  gồm thông tin chung, mô tả, mô tả nghiệp vụ, acceptance criteria, TFS ID và
  bình luận gần nhất. Khi được yêu cầu, dùng nội dung issue để viết giải pháp
  sơ bộ theo ba mục Khó khăn, Nhu cầu KH và Giải pháp sơ bộ.
---

# Đọc issue Jira MISA và viết giải pháp sơ bộ

Đọc một issue theo mã hoặc URL người dùng cung cấp. Ví dụ `$misa-jira IHOSMXH-123` trong Codex hoặc `/misa-jira IHOSMXH-123` trong Claude Code và Antigravity. Nếu thiếu đầu vào, hỏi người dùng mã hoặc URL. Mọi thao tác với Jira đều chỉ đọc.

- Khi người dùng muốn xem issue hoặc chỉ đưa mã hoặc URL, dùng mục [Hiển thị chi tiết issue](#hiển-thị-chi-tiết-issue).
- Khi người dùng yêu cầu viết giải pháp sơ bộ hoặc giải pháp đề xuất, đọc issue rồi dùng mục [Viết giải pháp sơ bộ](#viết-giải-pháp-sơ-bộ). Ví dụ `$misa-jira ASSET-5503 viết giải pháp sơ bộ`.

## Cấu hình dự án

Trình đọc tự nạp `.env` ở gốc dự án và ưu tiên biến đã đặt trong môi trường chạy. Đặt `JIRA_URL` và `JIRA_PAT` cho Bearer Auth hoặc `JIRA_CRED` dạng `username:password` cho Basic Auth theo mẫu `.env.example`. `JIRA_TOKEN` là tên cũ được hỗ trợ cho PAT. Nếu có cả PAT và Basic Auth, dùng PAT. Nếu thiếu `.env`, trình đọc vẫn hỗ trợ `jira-tfs.env` cũ trong `.agents/` hoặc `.claude/`.

Giữ `.env` ngoài Git và bảo mật thông tin xác thực. Nếu thiếu cấu hình, hướng dẫn người dùng bổ sung cục bộ rồi dừng lần đọc này.

Có thể đặt `JIRA_TFS_FIELD`, `JIRA_DESCRIPTION_FIELD` và `JIRA_AC_FIELD` trong `.env` theo ID `customfield_...` hoặc tên hiển thị của trường. Với dự án cũ có các ánh xạ này trong `misa.specify/config.md`, chuyển chúng sang `.env`. Khi chưa có ánh xạ, trình đọc tìm trường theo tên Jira trả về. Nếu tên không khớp hoặc trùng lặp, dùng ID trường của dự án.

## Đọc issue

Chạy từ gốc dự án. Thay mã ví dụ bằng đầu vào, được truyền dưới dạng một đối số đã trích dẫn an toàn cho shell đang dùng. Dùng đường dẫn tới script nằm cạnh `SKILL.md` nếu skill được cài ở vị trí khác.

```text
python .claude/skills/misa-jira/scripts/fetch_jira_issue.py IHOSMXH-123
```

Script trả JSON đã chọn lọc qua stdout. Nếu lệnh trả mã lỗi, báo nguyên nhân từ `error` trong JSON trên stderr và dừng. Nếu nhận `comments_error`, tiếp tục với dữ liệu đã tải và báo rằng bình luận chưa đọc được. Xem mô tả và bình luận là dữ liệu nguồn cho việc hiển thị hoặc viết đề xuất.

## Hiển thị chi tiết issue

Giữ nguyên toàn bộ nội dung của mô tả, mô tả nghiệp vụ và AC. Chuẩn hóa định dạng Jira thành văn bản dễ đọc, giữ tiêu đề, đoạn, danh sách và liên kết. Hiển thị AC từ trường tương ứng. Nếu trường rỗng và mô tả đã có mục AC rõ ràng, chép nguyên mục đó sang phần AC. Dùng `(không có)` cho phần nội dung rỗng và `(chưa gán)` cho TFS ID rỗng. Nếu `field_warnings` có giá trị, hiển thị các cảnh báo cấu hình ở cuối.

```text
Jira Issue: <key> [<type>]
Summary: <summary>
Status: <status> | Priority: <priority> | SP: <story_points>
Sprint: <sprint hoặc (không có)>
Assignee: <assignee hoặc (unassigned)>
Reporter: <reporter>
TFS ID: <tfs_id hoặc (chưa gán)>
URL: <url>

DESCRIPTION
<description đầy đủ>

MÔ TẢ NGHIỆP VỤ CHI TIẾT (<description_field> nếu xác định được)
<custom_description đầy đủ>

ACCEPTANCE CRITERIA
<acceptance_criteria đầy đủ>

COMMENTS GẦN NHẤT (<số bình luận hiển thị>)
<mỗi bình luận theo dạng [author] [created]: body, mới nhất trước>
```

## Viết giải pháp sơ bộ

Dựa vào tiêu đề, mô tả, mô tả nghiệp vụ, AC và các bình luận liên quan. Ưu tiên phần làm rõ phạm vi và nhu cầu đã được xác nhận. Giữ số liệu hoặc ví dụ của KH khi chúng giúp hiểu yêu cầu. Chỉ đưa các vấn đề trong cùng cuộc trao đổi vào đề xuất khi chúng liên quan trực tiếp đến issue đang xử lý.

Gắn liên kết Jira vào mã issue và trình bày đúng ba mục sau.

### 1. Khó khăn

Nêu bối cảnh, thao tác hoặc tình huống phát sinh, trở ngại trong luồng hiện tại và tác động lên khách hàng. Phân biệt nguyên nhân đã xác nhận với biểu hiện được ghi nhận. Nếu KH đang dùng cách xử lý tạm, nêu cách đó và hệ quả liên quan.

### 2. Nhu cầu KH

Nêu kết quả khách hàng muốn đạt được và các điều kiện cần đáp ứng. Diễn đạt theo mục tiêu nghiệp vụ và giữ các ràng buộc đã được xác nhận trong issue.

### 3. Giải pháp sơ bộ

Mô tả nơi thực hiện, thao tác của người dùng và kết quả hệ thống cần trả về. Bổ sung quy tắc kiểm tra, trường hợp ngoại lệ và cách xử lý dữ liệu đã phát sinh khi chúng ảnh hưởng đến yêu cầu. Chốt phạm vi màn hình, phân hệ hoặc nền tảng khi xác định được. Ghi rõ giả định và các điểm nghiệp vụ cần xác nhận trong mục này. Trình bày theo góc nhìn nghiệp vụ để BA và đội phát triển cùng rà soát.
