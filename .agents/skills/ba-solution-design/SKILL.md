---
name: ba-solution-design
description: Phân tích yêu cầu nghiệp vụ từ người dùng, kiểm tra tính năng hiện có, đưa ra giải pháp nghiệp vụ và tài liệu đặc tả chuẩn BA (không phải tài liệu kỹ thuật dev). Dùng sau hoặc kết hợp với ba-analyze-existing.
trigger: ba-solution|giải pháp nghiệp vụ|đặc tả nghiệp vụ|phân tích giải pháp|thiết kế nghiệp vụ|phân tích tính năng|solution design|đặc tả tính năng|tính năng mới|cải tiến tính năng|yêu cầu nghiệp vụ|tính năng cần làm
metadata:
  trigger: ba-solution|giải pháp nghiệp vụ|đặc tả nghiệp vụ|phân tích giải pháp|thiết kế nghiệp vụ|phân tích tính năng|solution design|đặc tả tính năng|tính năng mới|cải tiến tính năng|yêu cầu nghiệp vụ|tính năng cần làm
---

# BA Skill 02 – Phân Tích Tính Năng & Đưa Ra Giải Pháp Nghiệp Vụ

## Mục tiêu

Nhận yêu cầu nghiệp vụ từ người dùng, phân tích so với tính năng hiện có trên phần mềm, rồi **thiết kế giải pháp nghiệp vụ** dưới dạng tài liệu đặc tả chuẩn BA.

Output là tài liệu nghiệp vụ – **không phải tài liệu kỹ thuật** – phù hợp để stakeholder review, làm nền thi công hoặc chuyển tiếp cho dev/agent implement.

---

## Quy trình thực thi

### Bước 0 – Xác nhận đầu vào

Tóm tắt lại yêu cầu nhận được:

```
📌 Yêu cầu nhận được: [tóm tắt 1-2 câu]
📌 Loại yêu cầu: [Tính năng mới / Cải tiến tính năng hiện có / Thay đổi flow / Fix nghiệp vụ]
📌 Đối tượng người dùng bị ảnh hưởng: [Admin / HR / Nhân viên / Quản lý / ...]
📌 Tiến hành phân tích...
```

---

### Bước 1 – Phân Tích Yêu Cầu Người Dùng

Đọc kỹ yêu cầu đầu vào và xác định:

#### 1.1 Nhu cầu cốt lõi (Core Need)

Tách biệt:
- **Vấn đề gốc** người dùng đang gặp phải là gì?
- **Kết quả mong muốn** sau khi có tính năng này là gì?
- Phân biệt **yêu cầu bắt buộc** (must-have) và **yêu cầu mong muốn** (nice-to-have)

#### 1.2 Phạm vi ảnh hưởng

Xác định sơ bộ:
- Module/chức năng nào liên quan?
- Đối tượng nào được hưởng lợi (actor)?
- Có trigger/điều kiện đặc biệt nào không?

#### 1.3 Cảnh báo – Yêu cầu mơ hồ

Nếu yêu cầu không đủ rõ để xác định phạm vi, **DỪNG LẠI** và hỏi:

```
⚠️ Yêu cầu cần làm rõ thêm

Tôi hiểu bạn muốn: [diễn giải lại]
Nhưng còn một số điểm chưa rõ:
1. [Câu hỏi cụ thể 1]
2. [Câu hỏi cụ thể 2]

Bạn có thể bổ sung không?
```

---

### Bước 2 – Kiểm Tra Tính Năng Hiện Tại

> Bước này sử dụng kết quả từ **ba-analyze-existing** (nếu đã có) hoặc tự thực hiện tìm kiếm.

#### 2.1 Tìm tài liệu hiện trạng đã có

Kiểm tra `.agents/business/` xem đã có tài liệu phân tích liên quan chưa:

```
Đã có tài liệu hiện trạng: [tên file nếu tìm thấy] ✅
Chưa có tài liệu hiện trạng ❌ → Cần chạy ba-analyze-existing trước hoặc tự tìm
```

#### 2.2 Nếu chưa có tài liệu hiện trạng

Thực hiện tìm kiếm nhanh trong codebase:
- Tìm keyword liên quan trong `Frontend/src/` (views, components, api)
- Tìm keyword trong `Backend/` (Controllers, BL)
- Xác định: tính năng **đã có** hay **chưa có** trên phần mềm

#### 2.3 Tổng hợp hiện trạng

```
Hiện trạng tóm tắt:
✅ Đã có: [danh sách tính năng/flow đã hoạt động]
❌ Chưa có: [danh sách phần còn thiếu]
⚠️ Có nhưng không đúng: [danh sách phần cần chỉnh]
```

---

### Bước 3 – Xác Định GAP & Phạm Vi Thay Đổi

So sánh **yêu cầu người dùng** với **hiện trạng phần mềm**:

| Yêu cầu | Hiện trạng | GAP | Loại thay đổi |
|---------|-----------|-----|---------------|
| [YC 1] | [Hiện tại] | [Mô tả GAP] | Thêm mới / Sửa / Bỏ |
| [YC 2] | [Hiện tại] | [Mô tả GAP] | Thêm mới / Sửa / Bỏ |

**Phân loại phạm vi tổng thể:**
- Nhỏ (1-2 thay đổi đơn giản) → Tiến hành thiết kế
- Vừa (3-5 thay đổi, vài file) → Tiến hành thiết kế, note rủi ro
- Lớn (>5 thay đổi, nhiều module) → Xem xét tách thành nhiều đặc tả nhỏ

---

### Bước 4 – Thiết Kế Giải Pháp Nghiệp Vụ

#### 4.1 Giải pháp sơ bộ (High-level)

Mô tả tổng quan hướng giải quyết **bằng ngôn ngữ nghiệp vụ**, không cần chi tiết kỹ thuật:
- Thêm tính năng gì?
- Thay đổi flow như thế nào?
- Ai làm gì, khi nào, trên màn hình nào?

#### 4.2 Giải pháp chi tiết (Detailed)

Mô tả chi tiết từng thay đổi:

**Màn hình / Chức năng bị ảnh hưởng:**
- [Tên màn hình]: [Thay đổi cụ thể]

**Luồng nghiệp vụ MỚI (so với cũ):**
```
[Cũ]:  Bước 1 → Bước 2 → Bước 3
[Mới]: Bước 1 → Bước 1.5 (thêm) → Bước 2 (sửa) → Bước 3
```

**Quy tắc nghiệp vụ mới / thay đổi:**
| # | Điều kiện | Hành vi mới | Ghi chú |
|---|-----------|------------|---------|
| 1 | [Điều kiện] | [Hệ thống làm gì] | [Khác gì so với cũ] |

#### 4.3 Liệt kê các Case cần đáp ứng

Liệt kê tất cả case người dùng cần được đáp ứng, theo nhóm:

**Happy Path (Luồng chính):**
- [ ] Case 1: [Mô tả]
- [ ] Case 2: [Mô tả]

**Edge Cases (Trường hợp biên):**
- [ ] Case: [Điều kiện đặc biệt] → [Hành vi mong đợi]
- [ ] Case: [Giá trị null/rỗng/ngoài phạm vi] → [Hành vi mong đợi]

**Validation / Lỗi:**
- [ ] Case: [Dữ liệu không hợp lệ] → [Thông báo lỗi / Hành vi]

**Phân quyền:**
- [ ] [Role A] được làm gì?
- [ ] [Role B] không được làm gì?

---

### Bước 5 – Đánh Giá Hiệu Năng & Bảo Mật

Chỉ điền nếu thực sự liên quan – **không điền cho có**:

**Hiệu năng:**
- Tính năng có gọi dữ liệu lớn không? (báo cáo tổng hợp, bulk operation)
- Có cần cache không?
- Tần suất sử dụng dự kiến?

**Bảo mật:**
- Dữ liệu nhạy cảm nào bị ảnh hưởng? (thông tin lương, thông tin cá nhân)
- Cần kiểm soát phân quyền ở mức nào?
- Có log audit trail không?

---

### Bước 6 – Tổng Hợp & Viết Tài Liệu

Tổng hợp thành tài liệu theo template chuẩn bên dưới.

---

## Template Output: Tài Liệu Đặc Tả Nghiệp Vụ

````markdown
# [Tên Tính Năng] – Đặc Tả Nghiệp Vụ

> **Ngày lập:** [ngày hiện tại]
> **Người yêu cầu:** [nếu biết]
> **Trạng thái:** Draft / Review / Approved

---

## 1. Mục Đích

**Yêu cầu của người dùng:**
> [Trích nguyên văn hoặc diễn giải sát nhất yêu cầu gốc]

**Vấn đề đang gặp phải:**
[Mô tả vấn đề/pain point hiện tại khiến người dùng cần tính năng này]

**Kết quả mong đợi sau khi có tính năng:**
[Mô tả trạng thái tốt hơn sau khi implement]

---

## 2. Yêu Cầu Nghiệp Vụ

### 2.1 Yêu cầu bắt buộc (Must-have)

| # | Yêu cầu | Điều kiện | Ghi chú |
|---|---------|-----------|---------|
| BIZ-01 | [Yêu cầu 1] | [Khi nào áp dụng] | — |
| BIZ-02 | [Yêu cầu 2] | [Khi nào áp dụng] | — |

### 2.2 Yêu cầu mong muốn (Nice-to-have)

| # | Yêu cầu | Ghi chú |
|---|---------|---------|
| OPT-01 | [Yêu cầu phụ 1] | [Có thể làm sau] |

### 2.3 Ngoài phạm vi (Out of Scope)

- [Điều X không thuộc phạm vi lần này]
- [Điều Y sẽ xử lý trong ticket/sprint khác]

---

## 3. Giải Pháp Phần Mềm

### 3.1 Chức năng / Nghiệp vụ bị ảnh hưởng

| Module | Chức năng | Loại thay đổi | Mức độ |
|--------|-----------|---------------|--------|
| [Module A] | [Tên chức năng] | Thêm mới / Sửa / Bỏ | Lớn / Vừa / Nhỏ |
| [Module B] | [Tên chức năng] | Thêm mới / Sửa / Bỏ | Lớn / Vừa / Nhỏ |

### 3.2 Giải Pháp Sơ Bộ

[Mô tả tổng quan hướng giải quyết – 3-5 câu, ngôn ngữ nghiệp vụ, không kỹ thuật]

**Màn hình liên quan:**
- [Tên màn hình 1]: [Thay đổi gì]
- [Tên màn hình 2]: [Thêm gì / Sửa gì]

### 3.3 Giải Pháp Chi Tiết

#### Luồng nghiệp vụ

**Luồng cũ:**
1. [Bước cũ 1]
2. [Bước cũ 2]

**Luồng mới:**
1. [Bước mới 1]
2. [Bước mới 2 – đánh dấu **[MỚI]** hoặc **[SỬA]** nếu khác cũ]

#### Quy tắc nghiệp vụ

| # | Điều kiện | Hành vi | Khác so với cũ |
|---|-----------|---------|----------------|
| BR-01 | [Điều kiện] | [Hành vi] | [Mô tả thay đổi hoặc "Mới hoàn toàn"] |
| BR-02 | [Điều kiện] | [Hành vi] | — |

#### Các Case Cần Đáp Ứng

**Happy Path:**
- [ ] [Case chính 1]: [Mô tả kết quả mong đợi]
- [ ] [Case chính 2]: [Mô tả kết quả mong đợi]

**Edge Cases:**
- [ ] [Trường hợp biên 1]: [Hành vi mong đợi]
- [ ] [Trường hợp biên 2]: [Hành vi mong đợi]

**Validation:**
- [ ] [Trường hợp dữ liệu lỗi]: [Thông báo / Hành vi]

**Phân quyền:**
- [ ] [Role A]: [Được làm gì / Không được làm gì]
- [ ] [Role B]: [Được làm gì / Không được làm gì]

---

## 4. Yêu Cầu Hiệu Năng & Bảo Mật

### 4.1 Hiệu năng

| Yêu cầu | Mô tả |
|---------|-------|
| [Thời gian phản hồi] | [Không quá Xs cho thao tác Y] |
| [Khối lượng dữ liệu] | [Xử lý được tối đa N bản ghi] |

*(Để trống nếu không có yêu cầu đặc biệt)*

### 4.2 Bảo mật & Phân quyền

| Yêu cầu | Mô tả |
|---------|-------|
| [Phân quyền] | [Chỉ role X mới được thực hiện thao tác Y] |
| [Audit log] | [Ghi log khi thực hiện thao tác Z] |
| [Dữ liệu nhạy cảm] | [Ẩn / Mã hóa field A đối với role B] |

*(Để trống nếu không có yêu cầu đặc biệt)*

---

## 5. Câu Hỏi Mở / Điểm Cần Xác Nhận

| # | Câu hỏi | Người trả lời | Trạng thái |
|---|---------|--------------|-----------|
| Q-01 | [Câu hỏi cần xác nhận với stakeholder] | [PO / Lead / ...] | Chờ xác nhận |

*(Để trống nếu mọi điểm đã rõ)*
````

---

## Tiêu Chuẩn Chất Lượng (Quality Gate)

Trước khi output, tự kiểm tra:

- [ ] Mục đích mô tả **đúng yêu cầu gốc** – không diễn giải thêm ý không có
- [ ] **GAP** giữa hiện trạng và yêu cầu đã được xác định rõ
- [ ] Giải pháp sơ bộ đủ để stakeholder **hiểu hướng đi** mà không cần đọc phần chi tiết
- [ ] Giải pháp chi tiết đủ để **một BA/dev khác implement** mà không cần hỏi thêm
- [ ] **Tất cả case** (happy path, edge case, validation, phân quyền) đã được liệt kê
- [ ] **Không bịa** tính năng hay rule không có căn cứ từ yêu cầu hoặc code
- [ ] YC hiệu năng/bảo mật chỉ điền khi **thực sự có yêu cầu** – không điền template cho có
- [ ] Ngôn ngữ **nghiệp vụ**, không kỹ thuật (không nhắc đến API, SQL, class, method)

---

## Lưu Output

Lưu tài liệu vào:

```
.agents/business/draft/[tên-tinh-nang]-solution-[YYYY-MM-DD].md
```

Thông báo cho người dùng:

```
✅ Hoàn thành đặc tả nghiệp vụ
📄 Tài liệu đã lưu tại: .agents/business/draft/[tên file]
👉 Bước tiếp theo: Chuyển cho dev thi công hoặc chạy skill ba-technical-spec để tạo đặc tả kỹ thuật
```

