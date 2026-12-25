---
name: ba-srs-from-draft
description: Viết tài liệu bàn giao hoàn chỉnh từ giải pháp sơ bộ. Nhận giải pháp sơ bộ + thiết kế → phân tích code sâu → giải pháp chi tiết → tài liệu PBI chuẩn bàn giao. Orchestrate ba-solution-design → ba-quality-rules → ba-write-srs thành một luồng liên tục.
trigger: ba-srs-from-draft|viết tài liệu hoàn chỉnh|viết tài liệu bàn giao|viết tài liệu từ giải pháp sơ bộ|elaborate solution|chi tiết hóa giải pháp
metadata:
  trigger: ba-srs-from-draft|viết tài liệu hoàn chỉnh|viết tài liệu bàn giao|viết tài liệu từ giải pháp sơ bộ|elaborate solution|chi tiết hóa giải pháp
---

# BA Skill – Viết Tài Liệu Bàn Giao Hoàn Chỉnh Từ Giải Pháp Sơ Bộ

> Skill orchestration: chuỗi `ba-solution-design` → `ba-quality-rules` → `ba-write-srs` thành một luồng liên tục.

---

## PHẦN I – TRIGGER & MỤC TIÊU

**Trigger:**
- Từ khóa tường minh: `ba-srs-from-draft`, `viết tài liệu hoàn chỉnh`, `viết tài liệu đầy đủ`, `viết tài liệu bàn giao`, `viết tài liệu từ giải pháp sơ bộ`
- Tự động: khi BA nhận được giải pháp sơ bộ và được yêu cầu viết tài liệu bàn giao đầy đủ

**Điểm khác biệt so với `/ba-write-srs`:**

| | `ba-write-srs` | `ba-srs-from-draft` |
|---|---|---|
| Input | Giải pháp đã chi tiết hóa | **Giải pháp sơ bộ** (thô, chưa đủ) |
| Phân tích code | Không bắt buộc | **Bắt buộc** – đọc code để chi tiết hóa |
| Luồng | Viết thẳng theo template | Phân tích → kiểm tra → viết |

**Mục tiêu:**
1. Nhận giải pháp sơ bộ (+ thiết kế nếu có)
2. Phân tích code hiện tại để chi tiết hóa giải pháp
3. Đảm bảo đúng quy tắc tiện dụng áp dụng cho dự án
4. Xuất tài liệu PBI bàn giao hoàn chỉnh, Dev implement không cần hỏi lại

---

## PHẦN II – INPUT CẦN THU THẬP

Trước khi bắt đầu, xác nhận đủ các thông tin sau. Nếu thiếu → hỏi người dùng bổ sung.

### Input bắt buộc

| # | Thông tin | Ví dụ |
|---|-----------|-------|
| 1 | **Tên chức năng / tính năng** | "Giới hạn thời gian nộp đơn đăng ký làm thêm" |
| 2 | **Mô tả vấn đề** | Khách hàng phàn nàn nhân viên nộp đơn retroactive |
| 3 | **Giải pháp sơ bộ** | Thêm cấu hình giới hạn X ngày trước/sau ngày công |
| 4 | **Module / màn hình liên quan** | Đăng ký làm thêm, Cài đặt chính sách |

### Input tùy chọn (nếu có)

| # | Thông tin |
|---|-----------|
| 5 | Link Figma thiết kế UI |
| 6 | Phạm vi ảnh hưởng đã biết |
| 7 | Loại PBI dự kiến (Nghiệp vụ / Báo cáo) |
| 8 | Tài liệu nghiệp vụ hiện tại `.agents/business/` |

---

## PHẦN III – QUY TRÌNH THỰC THI (6 BƯỚC)

### BƯỚC 0 – Tiếp nhận & xác nhận Input

```
📌 Tính năng: [tên]
📌 Vấn đề: [tóm tắt 1-2 câu]
📌 Giải pháp sơ bộ: [liệt kê bullet]
📌 Thiết kế: [link Figma / "Không có"]
📌 Module liên quan: [danh sách]
📌 Tiến hành phân tích sâu...
```

Nếu thiếu thông tin quan trọng → dừng, hỏi người dùng. **Không đoán mò.**

---

### BƯỚC 1 – Gọi `/ba-solution-design` để chi tiết hóa giải pháp

**Mục tiêu của bước này:** Từ giải pháp sơ bộ (thô), đọc code thực tế để xác định:
- Phần mềm hiện tại đang có gì liên quan (tính năng đã có, màn hình nào, có sẵn điều kiện nào)
- Phần mềm còn thiếu gì so với yêu cầu (GAP)
- Xác nhận tính khả thi kỹ thuật (backend đã hỗ trợ chưa, cần thêm gì)

> ⚠️ **GIỚI HẠN PHẠM VI:** Phân tích code chỉ để **hiểu phần mềm đang làm gì** – KHÔNG đưa tên file, tên component, tên biến, tên class, tên method, hay bất kỳ thuật ngữ kỹ thuật nào vào tài liệu BA.

> Đúng: "Phần mềm đã có điều kiện theo Ca làm việc trong danh sách điều kiện chuyển bước"
> Sai: "ProcessApprovalDetail.vue đã có ConditionFieldID=7 trong listConditionOverTime với NumberType=3"

**Đọc skill đầy đủ:** `.claude/skills/ba-solution-design/SKILL.md`

**Truyền vào `/ba-solution-design`:**
```
Yêu cầu: [mô tả vấn đề đầy đủ]
Giải pháp sơ bộ: [bullet points từ input]
Thiết kế: [link Figma nếu có]
Module: [danh sách module liên quan]
```

**Output của bước này:**
- Xác định rõ: phần mềm đang có gì (Phần mềm đáp ứng) và còn thiếu gì (GAP)
- Xác định navigation path đến tính năng (để viết Giải pháp chi tiết)
- Xác định quy mô PBI: nhỏ / vừa / lớn → ảnh hưởng đến format Giải pháp chi tiết

---

### BƯỚC 2 – Áp dụng `/ba-quality-rules` kiểm tra giải pháp chi tiết

**Mục tiêu:** Đảm bảo giải pháp chi tiết không thiếu sót các quy tắc tiện dụng chung trước khi viết tài liệu bàn giao.

**Đọc skill đầy đủ:** `.claude/skills/ba-quality-rules/SKILL.md`

Nếu `.env` hoặc môi trường có `BA_QUALITY_RULES_FILE`, dùng tài liệu đó làm quy tắc riêng của dự án. Có thể nạp biến từ gốc dự án bằng `python .claude/skills/_shared/project_env.py -- bash`.

**Đối chiếu giải pháp chi tiết với từng nhóm quy tắc:**

| Nhóm quy tắc | Kiểm tra |
|---|---|
| Danh sách (nếu có) | Cột, căn lề, tùy chỉnh, phân trang, màn hình trống, skeleton |
| Form Thêm/Sửa (nếu có) | Validate, required fields, maxLength, thông báo lỗi cụ thể |
| Xóa (nếu có) | Popup xác nhận, điều kiện không cho xóa |
| Tìm kiếm / Lọc (nếu có) | Điều kiện lọc theo từng kiểu dữ liệu |
| Thông báo | Toast success/error, popup cảnh báo, confirm |

**Hành động:**
- Thiếu quy tắc nào → **bổ sung vào giải pháp chi tiết ngay**
- Có ngoại lệ → ghi rõ lý do trong tài liệu
- ⚠️ Không được bỏ qua: tài liệu thiếu quy tắc = tài liệu CHƯA hoàn chỉnh

---

### BƯỚC 3 – Gọi `/ba-write-srs` để viết tài liệu bàn giao

**Mục tiêu:** Dùng giải pháp chi tiết đã đủ chuẩn → format thành tài liệu PBI đúng cấu trúc.

**Đọc skill đầy đủ:** `.claude/skills/ba-write-srs/SKILL.md`

**Xác định loại PBI trước khi viết:**
- **Loại I (Nghiệp vụ)** → dùng Template A (Markdown đầy đủ 4 mục)
- **Loại II (Báo cáo)** → dùng Template B (Markdown + file Excel spec riêng)

**Viết theo đúng cấu trúc 4 mục:**

```
1. Mục đích
2. YC Nghiệp vụ
   2.1 Đặc điểm khách hàng
   2.2 Câu chuyện nghiệp vụ
   2.3 Phần mềm đáp ứng
   2.4 Khó khăn
   2.5 Mong muốn
   2.6 Phân tích khác (tùy chọn)
3. Giải pháp phần mềm, chức năng/nghiệp vụ bị ảnh hưởng
   3.A Thiết kế (link Figma / ảnh)
   3.B Giải pháp sơ bộ
   3.C Giải pháp chi tiết
   3.D Ảnh hưởng
4. YC Hiệu năng, bảo mật → **Ghi cố định: "Theo file đảm bảo yêu cầu hiệu năng chung của dự án." – KHÔNG phân tích, KHÔNG chia nhỏ thành 4.1/4.2, KHÔNG viết thêm bất kỳ nội dung nào khác.**
```

---

### BƯỚC 4 – Final Review & Output

Chạy checklist tổng hợp cuối cùng trước khi xuất tài liệu:

#### ✅ Checklist cuối cùng

**Cấu trúc:**
- [ ] Đủ 4 mục chính theo đúng thứ tự
- [ ] Mục 2 có đủ 5 submục YC Nghiệp vụ (2.1 → 2.5)
- [ ] Mục 3.C Giải pháp chi tiết mô tả đầy đủ từng luồng người dùng
- [ ] Mục 3.D Ảnh hưởng liệt kê tất cả tác động chéo đã xác định

**Nội dung:**
- [ ] Ngôn ngữ nghiệp vụ – không có thuật ngữ kỹ thuật không cần thiết
- [ ] Thông báo lỗi/thành công viết cụ thể (không phải "hiển thị thông báo lỗi")
- [ ] Business rules rõ ràng, không mơ hồ
- [ ] Edge cases đã được xử lý trong giải pháp chi tiết

**Chất lượng tiện dụng:**
- [ ] Quy tắc danh sách áp dụng (nếu có màn hình danh sách)
- [ ] Quy tắc form áp dụng (nếu có form thêm/sửa)
- [ ] Quy tắc xóa áp dụng (nếu có xóa dữ liệu)
- [ ] Thông báo đúng loại (toast / popup xác nhận / cảnh báo)

**Tự đứng vững:**
- [ ] Dev đọc tài liệu này có thể implement mà không cần hỏi thêm
- [ ] Tài liệu không có câu "tương tự như..." mà không giải thích rõ

#### Output cuối

Lưu tài liệu tại:
```
.agents/business/[tên-chức-năng]-srs-[YYYY-MM-DD].md
```

---

### BƯỚC 5 – Đồng bộ lên GitHub & Thông báo

Sau khi file tài liệu đã được lưu, hỏi người dùng theo đúng 3 lựa chọn sau:

```
📄 Tài liệu đã lưu tại: .agents/business/[tên]-srs-[YYYY-MM-DD].md

Bạn muốn làm gì tiếp theo?
1. Đã có PBI trên GitHub Issues – cập nhật tài liệu vào PBI đó
2. Chưa có PBI trên GitHub Issues – tạo Issue và thêm vào GitHub Project
3. Không làm gì
```

**Xử lý theo lựa chọn:**

- **Chọn 1 – Cập nhật PBI có sẵn:**
  - Hỏi người dùng số Issue của PBI cần cập nhật trong repository đích (hoặc URL Issue)
  - Gọi skill **`/ba-update-pbi`** với ID vừa nhập và nội dung tài liệu vừa tạo
  - Đọc skill đầy đủ tại `.claude/skills/ba-update-pbi/SKILL.md` trước khi thực thi

- **Chọn 2 – Tạo mới PBI:**
  - Gọi skill **`/ba-insert-pbi`** với nội dung tài liệu vừa tạo
  - Đọc skill đầy đủ tại `.claude/skills/ba-insert-pbi/SKILL.md` trước khi thực thi

- **Chọn 3 – Không làm gì:**
  - Bỏ qua bước GitHub, tiến thẳng đến thông báo DevLead

**Sau khi xử lý GitHub xong** (hoặc chọn 3), thông báo cho DevLead qua SendMessage:
```
✅ Tài liệu bàn giao [tên chức năng] đã hoàn chỉnh.
📄 File: .agents/business/[tên]-srs-[YYYY-MM-DD].md
📋 Loại PBI: [Nghiệp vụ / Báo cáo]
🔗 Thiết kế: [link Figma / "Không có"]
📁 GitHub Issue: [owner/repo#number nếu đã tạo/cập nhật / "Chưa đồng bộ"]
```

---

## PHẦN IV – XỬ LÝ CÁC TRƯỜNG HỢP ĐẶC BIỆT

### Thiết kế Figma chưa có

Khi không có link Figma:
- Mô tả chi tiết UI trong văn bản (vị trí control, label, placeholder)
- Ghi rõ "Thiết kế: Chưa có – mô tả bằng văn bản"
- Không tự vẽ hoặc giả định layout

### Giải pháp sơ bộ quá thô

Nếu giải pháp sơ bộ chỉ có 1-2 câu chưa đủ làm cơ sở phân tích:
1. Hỏi người dùng 3 câu hỏi làm rõ tối đa:
   - Luồng người dùng mong muốn là gì?
   - Điều kiện nào trigger tính năng này?
   - Có giới hạn hay điều kiện đặc biệt nào không?
2. Chỉ tiến hành phân tích sau khi có đủ thông tin

### Có nhiều phương án giải pháp

Nếu `/ba-solution-design` tìm ra nhiều cách xử lý:
- Liệt kê 2-3 phương án ngắn gọn (ưu/nhược)
- **Hỏi người dùng chọn** – không tự quyết định
- Tiếp tục viết tài liệu theo phương án được chọn

### Ảnh hưởng chéo phức tạp

Nếu Bước 1 phát hiện ảnh hưởng tới nhiều module khác:
- Liệt kê tất cả trong Mục 3.D
- Phân loại: "Cần thay đổi" vs "Cần kiểm tra lại"
- Nếu ảnh hưởng quá rộng → cân nhắc tách thành nhiều PBI nhỏ hơn, hỏi người dùng

---

## PHẦN V – CẢNH BÁO

> ⚠️ **CẢNH BÁO #1:** Bỏ qua bất kỳ bước nào trong quy trình = tài liệu CHƯA hoàn chỉnh.

> ⚠️ **CẢNH BÁO #2:** Tài liệu không qua Quality Checklist (Bước 2 + Bước 4) = tài liệu CHƯA hoàn chỉnh.

> ⚠️ **CẢNH BÁO #3:** Tài liệu BA có tên file kỹ thuật (.vue, .cs, tên biến, tên class, tên method/function, ConditionFieldID, v.v.) = sai quy chuẩn. Phân tích code chỉ để hiểu phần mềm đang có gì – KHÔNG đưa thuật ngữ kỹ thuật vào tài liệu. **Đặc biệt tại mục 3.D Ảnh hưởng:** cấm dùng các từ "Backend", "API", "endpoint", "server", "database", "service" – thay bằng tên chức năng/phạm vi nghiệp vụ. Sai: "Backend – API báo cáo | Thêm mới endpoint". Đúng: "Xử lý và tổng hợp dữ liệu báo cáo | Thêm mới". **Dấu hiệu nhận biết:** bất kỳ đoạn text nào được bao bởi backtick (`` `...` ``) trong tài liệu BA đều là dấu hiệu có thể đã lọt thuật ngữ kỹ thuật – kiểm tra lại trước khi xuất.

> ⚠️ **CẢNH BÁO #4:** Thông báo viết chung chung ("hiển thị thông báo lỗi", "thông báo thành công") = chưa đủ. Phải viết text cụ thể – nhưng chỉ khi PBI có validate phức tạp (PBI vừa/lớn). PBI nhỏ không cần liệt kê từng thông báo validate.

> ⚠️ **CẢNH BÁO #5:** Giải pháp chi tiết quá dài cho PBI nhỏ = sai mức độ. PBI nhỏ (thêm option/điều kiện đơn giản) dùng format ngắn gọn bullet list ~10 dòng, KHÔNG dùng bảng validate đầy đủ.


Nếu môi trường thiếu công cụ gửi thông báo cho DevLead, hiển thị nguyên văn thông báo bàn giao để BA chuyển tiếp và ghi rõ trạng thái chưa gửi.
