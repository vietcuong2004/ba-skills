---
name: ba-write-srs
description: Quy chuẩn viết tài liệu nghiệp vụ bàn giao BA cho Dev (PBI). Tự động áp dụng khi BA viết tài liệu bàn giao hoặc đính vào GitHub Issue.
trigger: '(tự động) + từ khóa: ba-write-srs, viết tài liệu bàn giao, viết PBI, bàn giao dev, đính PBI, viết spec bàn giao'
metadata:
  trigger: '(tự động) + từ khóa: ba-write-srs, viết tài liệu bàn giao, viết PBI, bàn giao dev, đính PBI, viết spec bàn giao'
---
# BA Write SRS – Quy Chuẩn Viết Tài Liệu Bàn Giao (PBI)

> Nguồn: Nguyên tắc viết PBI + ví dụ mẫu thực tế nội bộ MISA

---

## PHẦN I – TRIGGER & MỤC TIÊU

**Trigger tự động:** Áp dụng mỗi khi BA viết tài liệu nghiệp vụ bàn giao cho Dev, dù được gọi tường minh hay không.

**Mục tiêu:** Đảm bảo tài liệu PBI/SRS bàn giao cho Dev:

- Đúng cấu trúc 4 mục chuẩn
- Đủ nội dung để Dev implement không cần hỏi lại
- Bao phủ các ảnh hưởng chéo đến các chức năng liên quan

**Input cần thu thập trước khi viết:**

- Yêu cầu nghiệp vụ / nội dung YCPT (câu chuyện khách hàng)
- Thiết kế UI (Figma/ảnh mockup) nếu có
- Thông tin về các chức năng hiện tại liên quan

---

## PHẦN II – HAI LOẠI PBI VÀ CẤU TRÚC TƯƠNG ỨNG

### Loại I – PBI mô tả nghiệp vụ thay đổi / tiện ích

Áp dụng cho: bổ sung trường thông tin, thêm chức năng, thay đổi quy tắc tính toán, nhập khẩu, v.v.

**Cấu trúc bắt buộc:**

```
1. Mục đích
2. YC Nghiệp vụ
3. Giải pháp phần mềm, chức năng/nghiệp vụ bị ảnh hưởng
4. YC Hiệu năng, bảo mật
```

---

### Loại II – PBI mô tả báo cáo

Áp dụng cho: báo cáo thống kê, danh sách, biểu đồ, v.v.

**Cấu trúc bắt buộc:**

```
1. Mục đích
2. YC Nghiệp vụ
3. Giải pháp phần mềm, chức năng/nghiệp vụ bị ảnh hưởng
   - Thiết kế: Không có (theo style báo cáo chung trên phần mềm)
   - Giải pháp sơ bộ
   - Giải pháp chi tiết: [Xem file Excel đặc tả báo cáo riêng]
4. YC Hiệu năng, bảo mật
```

> **Lưu ý:** Giải pháp chi tiết của PBI báo cáo là một **file Excel riêng** theo mẫu chuẩn. Xem mẫu tại Phần V.

---

## PHẦN III – CHI TIẾT TỪNG MỤC

### Mục 1. Mục đích

Mô tả ngắn gọn **lý do tồn tại** của PBI này. Trả lời câu hỏi: *Tính năng này giúp ai, giải quyết vấn đề gì?*

Ví dụ:

> "HR mong muốn giới hạn thời gian nộp đơn đăng ký làm thêm so với thời điểm bắt đầu và kết thúc ca để quản lý chặt chẽ việc đăng ký làm thêm, giảm tình trạng phát sinh ngoài kiểm soát."

---

### Mục 2. YC Nghiệp vụ

Gồm **5 phần con bắt buộc** (và 1 phần con tùy chọn):

#### 2.1 Đặc điểm khách hàng

| Thông tin                                                              | Giá trị |
| ----------------------------------------------------------------------- | --------- |
| Tên khách hàng                                                       |           |
| Lĩnh vực                                                              |           |
| Quy mô (số nhân sự)                                                 |           |
| Giai đoạn (tư vấn bán hàng / đang triển khai / đang sử dụng) |           |

#### 2.2 Câu chuyện nghiệp vụ

Mô tả **bối cảnh hoạt động** của khách hàng, quy trình/quy định hiện tại của họ có liên quan đến tính năng này.

#### 2.3 Phần mềm đáp ứng

Mô tả rõ:

- **Đã đáp ứng:** phần mềm hiện tại đang làm được gì
- **Chưa đáp ứng:** phần mềm còn thiếu gì so với yêu cầu

#### 2.4 Khó khăn

Khách hàng đang gặp khó khăn gì do phần mềm chưa đáp ứng? (ảnh hưởng thực tế: tốn thời gian, dễ sai sót, v.v.)

#### 2.5 Mong muốn

Khách hàng kỳ vọng phần mềm sẽ làm được gì sau khi tính năng được phát triển?

#### 2.6 Phân tích khác *(tùy chọn)*

Các edge case, yêu cầu linh hoạt, trường hợp ngoại lệ mà khách hàng đề xuất thêm.

---

### Mục 3. Giải pháp phần mềm, chức năng/nghiệp vụ bị ảnh hưởng

Gồm 4 phần con:

#### 3.A Thiết kế (UI Design)

Đính kèm link ảnh thiết kế Figma/UI tương ứng với từng chức năng.

Format:

```
- Chấm công / Thiết lập: [đường dẫn ảnh]
- Chấm công / Quản lý đơn: [đường dẫn ảnh]
- Nhân viên: [đường dẫn ảnh]
- Mobile: [đường dẫn ảnh]
```

> Nếu PBI báo cáo không có thiết kế riêng: ghi `Không có (theo style báo cáo chung trên phần mềm)`

---

#### 3.B Giải pháp sơ bộ *(bỏ qua nếu PBI quá đơn giản)*

Mô tả ngắn gọn hướng giải quyết ở cấp độ tổng quan. Người đọc cần nắm được **ý tưởng chính** trước khi đọc chi tiết.

---

#### 3.C Giải pháp chi tiết *(bắt buộc)*

**Cách mô tả:** Theo **dòng luồng người dùng** – từ hành động đầu tiên đến kết quả cuối cùng.

> Ví dụ luồng: Nhấn "Thêm" → mở form → mô tả từng trường → validate → lưu → hiển thị trên danh sách như thế nào.

**Checklist cho từng loại chức năng:**

---

**Màn hình danh sách:**

| Mục cần mô tả                   | Ví dụ                                 |
| ----------------------------------- | --------------------------------------- |
| Quy tắc load dữ liệu mặc định | Lọc theo đơn vị, trạng thái...    |
| Thứ tự sắp xếp bản ghi         | Alphabet theo tên, ngày giảm dần... |
| Danh sách cột mặc định         | Tên cột, kiểu dữ liệu, độ rộng  |
| Chức năng với 1 bản ghi         | Sửa, Xóa, Xem chi tiết...            |
| Chức năng với nhiều bản ghi    | Xóa nhiều, Xuất khẩu...             |
| Tìm kiếm                          | Tìm theo trường nào, kiểu tìm     |
| Bộ lọc                            | Các tiêu chí lọc                    |
| Tùy chỉnh cột                    | Cột được/không được tùy chỉnh |
| Phân trang                         | Số bản ghi/trang mặc định          |

---

**Form nhập liệu (Thêm / Sửa):**

Với **mỗi trường** trên form:

| Trường | Định dạng                            | Bắt buộc?  | Validate   | Ghi chú |
| -------- | --------------------------------------- | ------------ | ---------- | -------- |
| [Tên]   | Freetext / Combobox / Số / Ngày / ... | Có / Không | [Quy tắc] |          |

**3 mức cảnh báo validate:**

| Mức                                               | Khi nào áp dụng                                                               | Hành vi hệ thống                                    |
| -------------------------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------ |
| **Bôi đỏ + cảnh báo tại trường**     | Để trống trường bắt buộc, sai định dạng, sai quy tắc nhập liệu      | Hiển thị message ngay tại trường, không cho lưu |
| **Popup thông báo lỗi & không cho lưu** | Conflict dữ liệu giữa các trường, bản ghi đã tồn tại (nghiêm trọng) | Bật popup báo lỗi, block lưu đến khi sửa        |
| **Popup cảnh báo & vẫn cho lưu**         | Chỉ mang tính nhắc nhở, không conflict dữ liệu                            | Bật popup cảnh báo, người dùng vẫn lưu được |

> **Quan trọng:** Phải viết rõ **nội dung text cụ thể** của từng thông báo (không viết chung chung "hiển thị lỗi"). Ví dụ:
>
> - "Đơn đăng ký làm thêm trước ca phải được gửi trước 15 phút so với Giờ bắt đầu ca (08:00). Vui lòng kiểm tra lại."

---

**Xóa:**

| Mục cần mô tả          | Nội dung                                                     |
| -------------------------- | ------------------------------------------------------------- |
| Check phát sinh dữ liệu | Bản ghi đang được dùng ở đâu? Xử lý thế nào?     |
| Nội dung confirm popup    | Tiêu đề, message, các nút (Hủy / Không lưu / Xóa...) |

---

**Nhập khẩu:**

| Mục cần mô tả        | Nội dung                            |
| ------------------------ | ------------------------------------ |
| File mẫu nhập khẩu    | Các cột, quy tắc điền dữ liệu |
| Từng bước nhập khẩu | Bước 1, 2, 3...                    |
| Các tình huống lỗi   | Loại lỗi → thông báo cụ thể   |

---

**Xuất khẩu:**

| Vị trí nút                            | Hành vi                                    |
| ---------------------------------------- | ------------------------------------------- |
| Trên màn hình (không chọn bản ghi) | Xuất **tất cả** bản ghi           |
| Sau khi tích chọn bản ghi             | Xuất **các bản ghi được chọn** |

---

#### 3.D Ảnh hưởng *(bắt buộc – BA hay bỏ sót phần này)*

> ⚠️ **Cảnh báo:** Đây là phần BA dễ bỏ sót nhất. Cần hiểu kỹ phần mềm để chỉ ra phạm vi ảnh hưởng.

**Bảng ảnh hưởng phổ biến:**

| Loại thay đổi                                              | Ảnh hưởng đến                                             |
| ------------------------------------------------------------- | -------------------------------------------------------------- |
| Bổ sung thêm trường thông tin trên form                 | Cột mặc định trên danh sách                              |
|                                                               | Tùy chỉnh cột, Bộ lọc                                     |
|                                                               | Tiêu chí tìm kiếm                                          |
|                                                               | Xuất khẩu, Nhập khẩu                                       |
| Bổ sung thêm chức năng mới                               | Phân quyền                                                   |
|                                                               | Thiết lập ẩn/hiện phân hệ (nếu bổ sung phân hệ mới) |
|                                                               | Ghi log                                                        |
| Bổ sung dữ liệu mới dùng dữ liệu khác làm đầu vào | Check phát sinh khi xóa dữ liệu đầu vào                 |

Viết rõ từng ảnh hưởng cụ thể, ví dụ:

```
- Ghi log thao tác khi chỉnh sửa thiết lập
- Checkbox "Không áp dụng khi lập đơn hộ nhân viên khác": nếu có tích → [mô tả hành vi cụ thể]
```

---

### Mục 4. YC Hiệu năng, bảo mật

Ghi cố định:

> "Theo file đảm bảo yêu cầu hiệu năng chung của dự án."

---

## PHẦN IV – PHƯƠNG THỨC TRÌNH BÀY

| Loại PBI                                              | Cách trình bày                                                                          |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| **Ngắn, đơn giản, là yêu cầu cải tiến** | Mô tả giải pháp trực tiếp trên PBI – không cần file riêng                       |
| **Chức năng mới, có nhiều UI**              | Tách ra từng luồng nghiệp vụ con, gắn ảnh thiết kế tương ứng từng chức năng |
| **Báo cáo**                                    | Giải pháp chi tiết = file Excel riêng theo mẫu (xem Phần V)                          |
| **Đặc thù khác**                             | BA tùy biến cách trình bày phù hợp đặc điểm PBI                                 |

---

## PHẦN IV.B – QUY TẮC MỨC ĐỘ CHI TIẾT & NGÔN NGỮ

### Phân loại quy mô để chọn format Giải pháp chi tiết

| Quy mô PBI         | Đặc điểm                                                         | Format Giải pháp chi tiết                                       |
| ------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------ |
| **Nhỏ**      | Thêm option/điều kiện/trường đơn giản vào UI đã có sẵn | Format ngắn gọn (bullet list, ~10 dòng)                         |
| **Vừa/Lớn** | Chức năng mới, màn hình mới, luồng phức tạp                 | Format đầy đủ (bảng trường, validate, luồng người dùng) |

---

### Format ngắn gọn – dành cho PBI nhỏ

Áp dụng khi: thêm option vào combo/dropdown đã có, thêm điều kiện vào danh sách điều kiện đã có, thêm trường đơn giản vào form đã có sẵn quy ước UI.

```
Tại [Đường dẫn màn hình trong phần mềm]: [Mô tả thay đổi ngắn gọn]
- Định nghĩa: [Ý nghĩa nghiệp vụ của option/trường mới]
- Vị trí: [Ví dụ: dưới cùng trong danh sách / sau trường X]
- [Thuộc tính nghiệp vụ khác]: [Giá trị – tham chiếu quy tắc chung nếu giống]
- Kiểu dữ liệu: [Số / Ngày / Text / ...]
Kiểm tra ảnh hưởng khi [hành động nghiệp vụ liên quan] (trên [danh sách platform: Chấm công / Nhân viên / Mobile])
Ảnh hưởng: [1 dòng mô tả ảnh hưởng chính]
```

> **Ví dụ thực tế:**
>
> ```
> Tại Thiết lập > Quy định làm đơn > Quy trình duyệt đơn > Đăng ký làm thêm > Mục "Điều kiện và hành động":
> Bổ sung điều kiện mới "Số giờ làm thêm" trong combo chọn điều kiện
> - Định nghĩa: Là trường Số giờ làm thêm trên đơn
> - Vị trí trong combo: dưới cùng
> - Phép so sánh: Bằng, Khác, Nhỏ hơn, Nhỏ hơn hoặc bằng, Lớn hơn, Lớn hơn hoặc bằng, Trong khoảng (giống quy tắc chung cho trường kiểu số hiện tại)
> - Kiểu dữ liệu: Số thập phân
> Kiểm tra ảnh hưởng khi lập/duyệt đơn theo quy trình có thiết lập điều kiện này (trên Chấm công, Nhân viên, Mobile)
> Ảnh hưởng: Lưu log khi chỉnh sửa thiết lập quy trình duyệt đơn
> ```

---

### Quy tắc ngôn ngữ – BẮT BUỘC toàn bộ tài liệu

> ⚠️ **CẢNH BÁO NGÔN NGỮ:** Tài liệu BA là tài liệu **nghiệp vụ**, không phải tài liệu kỹ thuật. Vi phạm các quy tắc dưới đây = tài liệu CHƯA đạt chuẩn.

| Quy tắc                                                                | Đúng                                             | Sai                                            |
| ----------------------------------------------------------------------- | -------------------------------------------------- | ---------------------------------------------- |
| Dùng tên màn hình/menu trong phần mềm                             | "Tại Thiết lập > Quy trình duyệt đơn"       | "Trong ProcessApprovalDetail.vue"              |
| Dùng tên trường nghiệp vụ                                         | "trường Số giờ làm thêm"                     | "field TotalTime, ConditionFieldID=7"          |
| Dùng tên tính năng người dùng thấy                              | "combo chọn điều kiện"                         | "listConditionOverTime, NumberType=3"          |
| Tham chiếu quy tắc chung thay vì lặp lại                           | "(giống quy tắc chung cho trường kiểu số)"   | Liệt kê lại toàn bộ quy tắc đã có     |
| Mô tả hành vi người dùng                                          | "HR chọn điều kiện → nhập giá trị → lưu" | "GetValueByFieldName() trả về reflection"    |
| Mô tả phạm vi ảnh hưởng (mục 3.D) theo chức năng người dùng | "Xử lý và tổng hợp dữ liệu báo cáo"       | "Backend / API / endpoint / server / database" |

**Phân tích code = để hiểu phần mềm đang làm gì, KHÔNG phải để đưa vào tài liệu.**

---

## PHẦN V – TEMPLATE ĐẦU RA

### Template A – PBI Nghiệp vụ thay đổi / Tiện ích

```markdown
# [Tên tính năng / Mã PBI]

## 1. Mục đích

[Mô tả ngắn gọn: tính năng này giúp ai, giải quyết vấn đề gì]

## 2. YC Nghiệp vụ

### 2.1 Đặc điểm khách hàng
- Tên KH: ...
- Lĩnh vực: ...
- Quy mô: ... nhân sự
- Giai đoạn: ...

### 2.2 Câu chuyện nghiệp vụ
[Bối cảnh, quy trình/quy định hiện tại của KH liên quan đến tính năng]

### 2.3 Phần mềm đáp ứng
- Đã đáp ứng: ...
- Chưa đáp ứng: ...

### 2.4 Khó khăn
[KH đang gặp khó khăn gì do phần mềm chưa đáp ứng]

### 2.5 Mong muốn
[KH kỳ vọng phần mềm sẽ làm được gì]

### 2.6 Phân tích khác *(nếu có)*
[Edge cases, yêu cầu linh hoạt, ngoại lệ]

## 3. Giải pháp phần mềm, chức năng/nghiệp vụ bị ảnh hưởng

### Thiết kế
- [Module / Màn hình]: [đường dẫn ảnh]

### Giải pháp sơ bộ *(bỏ qua nếu PBI đơn giản)*
[Mô tả hướng giải quyết tổng quan]

### Giải pháp chi tiết

#### [Tên màn hình / Chức năng 1]
> [Gắn ảnh thiết kế UI nếu có]

[Mô tả theo luồng người dùng...]

**Danh sách cột mặc định:**
| STT | Tên cột | Kiểu dữ liệu | Ghi chú |
|-----|---------|-------------|---------|

**Form nhập liệu:**
| Trường | Định dạng | Bắt buộc? | Validate | Ghi chú |
|--------|-----------|-----------|----------|---------|

**Thông báo:**
- Trường hợp X: "[Nội dung message cụ thể]"
- Trường hợp Y: "[Nội dung message cụ thể]"

#### [Tên màn hình / Chức năng 2]
...

### Ảnh hưởng
- [Mô tả ảnh hưởng cụ thể 1]
- [Mô tả ảnh hưởng cụ thể 2]

## 4. YC Hiệu năng, bảo mật

Theo file đảm bảo yêu cầu hiệu năng chung của dự án.
```

---

### Template B – PBI Báo cáo

**Nội dung trên GitHub Issue/PBI:**

```markdown
# [Tên báo cáo / Mã PBI]

## 1. Mục đích
[Mô tả ngắn gọn báo cáo này dùng để làm gì, ai sử dụng]

## 2. YC Nghiệp vụ
### 2.1 Đặc điểm khách hàng
...
### 2.2–2.5 (giống Template A)
...

## 3. Giải pháp phần mềm, chức năng/nghiệp vụ bị ảnh hưởng

### Thiết kế
Không có (theo style báo cáo chung trên phần mềm)

### Giải pháp sơ bộ
Tại phân hệ Báo cáo: bổ sung báo cáo [Tên báo cáo]

### Giải pháp chi tiết
Xem file: [đường dẫn file Excel đặc tả báo cáo]

## 4. YC Hiệu năng, bảo mật
Theo file đảm bảo yêu cầu hiệu năng chung của dự án.
```

**File Excel đặc tả báo cáo** (file riêng, đặt tên `[Tên báo cáo].xlsx`):

```
Sheet nội dung gồm các phần:

────────────────────────────────────────
Tên báo cáo: [Tên]
Phân hệ: Báo cáo

1. Mục đích
   [Mô tả ngắn gọn]

────────────────────────────────────────
2. Mẫu bảng số liệu
   <Liệt kê các trường hợp khác nhau của mẫu bảng theo các tham số khác nhau>

   TH1: [Điều kiện – ví dụ: Kỳ báo cáo chỉ có 1 ngày]
   [Hình mockup hoặc bảng dữ liệu mẫu]

   TH2: [Điều kiện – ví dụ: Kỳ báo cáo có > 1 ngày]
   [Hình mockup hoặc bảng dữ liệu mẫu]

   Quy tắc hiển thị:
   - [Quy tắc 1]
   - [Quy tắc 2]

────────────────────────────────────────
3. Tham số báo cáo

   | Tham số | Nội dung / Giá trị | Giá trị ngầm định | Ghi chú |
   |---------|-------------------|------------------|---------|
   | CCTC    | Cây CCTC trong phạm vi quyền hạn người dùng | Tất cả đơn vị | Lần đầu ngầm định, từ lần sau nhớ theo user |
   | Kỳ báo cáo | Hôm nay / Tuần này / Tháng này / Hôm qua / Tuần trước / Tháng trước / Tùy chọn (Từ...đến) | Hôm nay | Từ lần sau nhớ theo user |
   | [Tham số khác] | ... | ... | ... |

────────────────────────────────────────
4. Cách lấy số liệu

   4.1 Căn cứ lấy dữ liệu
   - Điều kiện lọc nhân viên/dữ liệu đưa vào báo cáo
   - Nguồn dữ liệu (bảng nào, từ đâu)

   4.2 Cách lấy số liệu tại từng cột
   | Cột | Cách lấy dữ liệu |
   |-----|-----------------|
   | STT | Sinh số tăng dần từ 1 |
   | Mã nhân viên | Lấy theo thông tin nhân viên |
   | [Cột khác] | [Mô tả logic lấy dữ liệu] |

────────────────────────────────────────
5. Tiện ích / Chức năng khác
   [Ví dụ: Cho phép thực hiện các chức năng: tùy chỉnh cột, lọc, xuất khẩu, gửi email tương tự các báo cáo khác]
```

---

## PHẦN VI – YÊU CẦU VIẾT TÀI LIỆU

| Yêu cầu                                | Chi tiết                                                                                  |
| ---------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Đầy đủ chức năng**         | Mô tả đầy đủ, không bỏ sót                                                        |
| **Câu từ ngắn gọn, đủ ý**   | Dùng đúng thuật ngữ: radio button, checkbox, combobox, popup, grid, toast, tooltip... |
| **Nội dung thông báo cụ thể** | Phải viết rõ text message, không viết chung chung "hiển thị lỗi"                   |
| **Rà soát vùng ảnh hưởng**   | Chỉ ra ảnh hưởng đến các chức năng liên quan                                     |
| **Đính kèm thiết kế UI**      | Link ảnh Figma cho từng chức năng (trừ PBI báo cáo theo style chung)                |

---

## PHẦN VII – QUALITY CHECKLIST

Sau khi viết xong tài liệu, kiểm tra từng mục:

### Cấu trúc 4 mục

- [ ] Có **Mục 1 – Mục đích** (ngắn gọn, rõ ràng)
- [ ] Có **Mục 2 – YC Nghiệp vụ** với đầy đủ 5 phần con (Đặc điểm KH / Câu chuyện NV / PM đáp ứng / Khó khăn / Mong muốn)
- [ ] Có **Mục 3 – Giải pháp phần mềm** (Thiết kế + Giải pháp + Ảnh hưởng)
- [ ] Có **Mục 4 – YC Hiệu năng, bảo mật**

### Thiết kế UI

- [ ] Đính kèm link ảnh Figma/UI cho từng màn hình/chức năng
- [ ] Hoặc ghi rõ "Không có (theo style chung)" ví dụ: PBI báo cáo, chỉ thêm trường đơn giản đã có sẵn UI Style chung

### Giải pháp chi tiết – Màn hình danh sách (nếu có)

- [ ] Quy tắc load dữ liệu mặc định
- [ ] Thứ tự sắp xếp bản ghi
- [ ] Danh sách cột mặc định
- [ ] Chức năng với 1/nhiều bản ghi nếu có
- [ ] Tìm kiếm, Bộ lọc, Tùy chỉnh cột nếu có

### Giải pháp chi tiết – Form nhập liệu (nếu có)

- [ ] Mỗi trường có: Định dạng, Bắt buộc/không, Validate
- [ ] Phân biệt 3 mức cảnh báo validate
- [ ] Nội dung text **cụ thể** của từng thông báo lỗi/cảnh báo

### Giải pháp chi tiết – Xóa (nếu có)

- [ ] Check phát sinh dữ liệu
- [ ] Nội dung confirm popup

### PBI Báo cáo (nếu là PBI báo cáo)

- [ ] Có file Excel đặc tả riêng
- [ ] File Excel có: Tên, Mục đích, Mẫu bảng số liệu (nhiều TH), Tham số, Cách lấy dữ liệu, Tiện ích
- [ ] Tham số báo cáo có đủ: Nội dung, Giá trị ngầm định, Ghi chú
- [ ] Cách lấy dữ liệu từng cột được mô tả rõ

### Ảnh hưởng

- [ ] Thêm trường → có ảnh hưởng cột/bộ lọc/tìm kiếm/xuất nhập khẩu không?
- [ ] Thêm chức năng → có ảnh hưởng phân quyền/ẩn-hiện phân hệ/log không?
- [ ] Thêm dữ liệu mới → có ảnh hưởng check phát sinh khi xóa không?

### Ngôn ngữ nghiệp vụ

- [ ] Không có tên file kỹ thuật (.vue, .cs, .js)
- [ ] Không có tên biến/trường kỹ thuật (ConditionFieldID, TotalTime, listConditionOverTime, v.v.)
- [ ] Không có tên class/method (GetValueByFieldName, ValidateNumber, v.v.)
- [ ] Giải pháp chi tiết dùng **tên màn hình/menu** như HR nhìn thấy trên phần mềm
- [ ] Quy tắc đã có → tham chiếu "(giống quy tắc chung)" thay vì lặp lại
- [ ] Mục 3.D không dùng thuật ngữ hạ tầng (Backend, API, endpoint, server, database, service) – thay bằng tên chức năng nghiệp vụ (VD: "Xử lý và tổng hợp dữ liệu báo cáo")

### Mức độ chi tiết phù hợp

- [ ] PBI nhỏ (thêm option/điều kiện đơn giản) → dùng format ngắn gọn (xem Phần IV.B)
- [ ] PBI vừa/lớn (chức năng mới, màn hình mới) → dùng format bảng đầy đủ

### Chất lượng viết

- [ ] Câu từ ngắn gọn, dùng thuật ngữ chuyên môn
- [ ] Nội dung thông báo viết cụ thể (không chung chung) – chỉ áp dụng cho PBI vừa/lớn có validate phức tạp
- [ ] Ảnh thiết kế UI đính kèm đầy đủ

> ⚠️ **Tài liệu KHÔNG đạt Quality Checklist = tài liệu CHƯA hoàn thành.**
