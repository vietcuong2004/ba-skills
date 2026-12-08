---
name: ba-analyze-existing
description: Phân tích và suy luận nghiệp vụ hiện có trên phần mềm liên quan đến yêu cầu người dùng. Đọc code thực tế, gom lại thành tài liệu nghiệp vụ chuẩn BA để làm nền phân tích giải pháp.
trigger: ba-analyze|phân tích nghiệp vụ|nghiệp vụ hiện tại|nghiệp vụ cũ|suy luận nghiệp vụ|phân tích yêu cầu cũ|cải tiến nghiệp vụ|cập nhật nghiệp vụ|bổ sung nghiệp vụ|hiện tại đang làm gì|code đang làm gì
metadata:
  trigger: ba-analyze|phân tích nghiệp vụ|nghiệp vụ hiện tại|nghiệp vụ cũ|suy luận nghiệp vụ|phân tích yêu cầu cũ|cải tiến nghiệp vụ|cập nhật nghiệp vụ|bổ sung nghiệp vụ|hiện tại đang làm gì|code đang làm gì
---

# BA Skill 01 — Phân Tích Nghiệp Vụ Hiện Có Liên Quan Đến Yêu Cầu

## Mục tiêu

Đọc và suy luận từ source code thực tế để hiểu **nghiệp vụ phần mềm đang hoạt động như thế nào** liên quan đến yêu cầu người dùng cung cấp. Output là tài liệu Markdown mô tả nghiệp vụ hiện tại — làm nền để phân tích GAP, thiết kế giải pháp, hoặc bàn giao cho dev thi công.

---

## Quy trình thực thi

### Bước 0 — Xác nhận đầu vào

Trước khi làm bất cứ điều gì, tóm tắt lại yêu cầu người dùng:

```
📌 Yêu cầu nhận được: [tóm tắt 1-2 câu]
📌 Phạm vi phân tích dự kiến: [module/feature/màn hình liên quan]
📌 Bắt đầu phân tích từ Frontend...
```

---

### Bước 1 — Tìm điểm vào (Entry Points)

Xác định các điểm liên quan trong codebase theo thứ tự **từ Frontend vào Backend**:

#### 1.1 Frontend — Màn hình & Component (ưu tiên đầu tiên)

BA hiểu nghiệp vụ qua UI trước — tìm màn hình liên quan để nắm luồng người dùng:

- Tìm trong `Frontend/src/views/` — page-level components (route targets)
- Tìm trong `Frontend/src/components/` — shared/reusable components
- Tìm trong `Frontend/src/api/` — API call modules (biết FE đang gọi endpoint nào)
- Tìm trong `Frontend/src/store/` — Vuex state liên quan
- Keyword search: tên màn hình, tên chức năng, tên route, tên nghiệp vụ (tiếng Việt/Anh)

> **Mục tiêu bước này:** Xác định được **luồng người dùng** (user flow) và **các API endpoint** mà FE đang gọi.

#### 1.2 API Controller — Điểm nhận request

Từ endpoint FE đang gọi, tìm Controller tương ứng:

- `Backend/MISA.AMIS.TimeSheet/MISA.AMIS.TimeSheet.API/Controllers/`
- Các API project liên quan: `Employee.API`, `Open.API`, `Timekeeper.API`, `EmployeeMobile.API`
- Xác định action method, HTTP method, route, request/response type

#### 1.3 BL (Business Logic) — Xử lý nghiệp vụ chính

- Ưu tiên `TimeSheetBaseBL.cs` (215KB — class base trung tâm, chứa hầu hết logic)
- Tìm trong `Backend/MISA.AMIS.TimeSheet/MISA.AMIS.TimeSheet.BL/`
- Xác định method chính thực thi luồng nghiệp vụ, các nhánh điều kiện, validation

#### 1.4 Model/DTO — Cấu trúc dữ liệu

- `Backend/MISA.AMIS.TimeSheet/MISA.AMIS.TimeSheet.Model/`
- Xác định các field, kiểu dữ liệu, enum, validation attribute, required field

#### 1.5 SQL/Data Layer — Truy vấn dữ liệu

- Tìm DL layer hoặc inline SQL trong BL
- Xác định bảng/view đang dùng — tuân thủ bảng chuẩn:
  - Nhân viên → `ts_view_dbo_employee` (không dùng `employee`)
  - Đơn vị công tác → `ts_view_dbo_organization_unit`
  - Đơn xin nghỉ → `ts_attendance`

---

### Bước 2 — Đọc và phân tích code theo vùng

Với mỗi file/vùng code liên quan:

- **Đọc toàn bộ logic** của method/function liên quan (không bỏ qua điều kiện phụ)
- Ghi chú nội bộ cho từng phần:
  - Đầu vào (params, validation)
  - Luồng xử lý chính (happy path)
  - Các nhánh điều kiện (if/else, switch)
  - Xử lý ngoại lệ (catch, error case)
  - Đầu ra (return value, side effects: queue, cache, log)
- Liên kết giữa các layer **FE → Controller → BL → DL → DB**

---

### Bước 3 — Cảnh báo và xác nhận (nếu cần)

#### Trường hợp 1: Nghiệp vụ liên quan quá lớn

Nếu phát hiện > 5 module lớn hoặc > 15 file cần đọc, **DỪNG LẠI** và hỏi:

```
⚠️ CẢNH BÁO: Nghiệp vụ liên quan có phạm vi lớn

Phát hiện các module/khu vực liên quan:
1. [Module A] — [mô tả ngắn, số file ước tính]
2. [Module B] — [mô tả ngắn, số file ước tính]
3. ...

Bạn muốn:
A) Phân tích TẤT CẢ (có thể mất thời gian, output dài)
B) Chỉ phân tích phần cốt lõi nhất: [tên phần cốt lõi]
C) Tự chỉ định phạm vi cụ thể

→ Trả lời A / B / C ?
```

#### Trường hợp 2: Không tìm thấy nghiệp vụ liên quan

Nếu không tìm thấy code nào liên quan, **DỪNG LẠI** và hỏi:

```
⚠️ CẢNH BÁO: Không tìm thấy nghiệp vụ hiện có

Đã tìm kiếm với các keyword: [danh sách keyword đã dùng]
Không tìm thấy code liên quan đến: [mô tả yêu cầu]

Khả năng xảy ra:
1. Đây là nghiệp vụ MỚI chưa được implement
2. Nghiệp vụ tồn tại nhưng dưới tên/từ khóa khác

Bạn muốn:
A) Xác nhận đây là nghiệp vụ MỚI → chuyển sang phân tích giải pháp mới
B) Cung cấp thêm keyword/tên file để tìm kiếm lại
C) Chỉ định đường dẫn file cụ thể để phân tích

→ Trả lời A / B / C ?
```

---

### Bước 4 — Tổng hợp và viết tài liệu

Sau khi đã đọc đủ code, tổng hợp thành tài liệu theo template chuẩn bên dưới.

---

## Template Output: Tài Liệu Nghiệp Vụ Hiện Tại

````markdown
# [Tên Nghiệp Vụ] – Phân Tích Hiện Trạng

> **Ngày phân tích:** [ngày hiện tại]
> **Phân tích từ yêu cầu:** [tóm tắt yêu cầu người dùng]
> **Phạm vi:** [danh sách module/file đã phân tích]

---

## 1. Tổng Quan Nghiệp Vụ

[Mô tả 3-5 câu: nghiệp vụ này làm gì, phục vụ ai, trong bối cảnh nào của hệ thống]

---

## 2. Màn Hình & Luồng Người Dùng (Frontend)

| Màn hình | File | Chức năng |
|----------|------|-----------|
| [Tên màn hình] | `Frontend/src/views/...` | [mô tả] |
| [Tên component] | `Frontend/src/components/...` | [mô tả] |

### Luồng người dùng (User Flow)
1. Người dùng vào màn hình **[Tên màn hình]**
2. Thực hiện thao tác **[tên hành động]**
3. Hệ thống gọi API `[METHOD] /api/...`
4. Hiển thị kết quả **[mô tả]**

### API đang được gọi từ Frontend
| Tên hàm | Endpoint | Mục đích |
|---------|----------|---------|
| `[apiFunction]` | `[METHOD] /api/v1/...` | [mô tả] |

---

## 3. API Endpoint

| Thông tin | Chi tiết |
|-----------|----------|
| Method | GET / POST / PUT / DELETE |
| Endpoint | `/api/v1/...` |
| Controller | `[ControllerName].[ActionName]` |
| Request body/params | [mô tả] |
| Response | `ServiceResult<[Type]>` |

---

## 4. Luồng Xử Lý Business Logic

1. **Bước 1:** [mô tả bước xử lý đầu tiên]
2. **Bước 2:** [mô tả bước xử lý tiếp theo]
3. **Bước N:** [...]

---

## 5. Các Quy Tắc Nghiệp Vụ (Business Rules)

| # | Điều kiện | Hành vi hệ thống |
|---|-----------|-----------------|
| 1 | [Điều kiện A] | [Hệ thống làm gì] |
| 2 | [Điều kiện B] | [Hệ thống làm gì] |
| 3 | [Trường hợp lỗi] | [Hệ thống trả về lỗi gì] |

---

## 6. Cấu Trúc Dữ Liệu

### Input Model
```csharp
// [Tên class DTO / request model]
// [liệt kê các field quan trọng và validation]
```

### Output Model
```csharp
// [Tên class response model]
// [liệt kê các field trả về]
```

### Bảng/View Database
| Tên | Mục đích | Điều kiện lọc chính |
|-----|----------|---------------------|
| `ts_view_dbo_employee` | Lấy thông tin nhân viên | `TenantID = @TenantID` |
| `[tên bảng/view]` | [mục đích] | [điều kiện] |

### Enum / Hằng Số Liên Quan
| Tên | Giá trị | Ý nghĩa nghiệp vụ |
|-----|---------|-------------------|
| `[EnumName.Value]` | [số/chuỗi] | [nghiệp vụ] |

---

## 7. Tích Hợp & Side Effects

| Thành phần | Tương tác | Mô tả |
|------------|-----------|-------|
| RabbitMQ | Publish / Subscribe | [topic, khi nào publish] |
| Redis | Read / Write / Invalidate | [cache key, TTL] |
| MFace | Gọi API | [khi nào gọi] |
| AVA | Gọi AI | [khi nào gọi] |

*(Chỉ liệt kê các tích hợp thực sự có trong code)*

---

## 8. Điểm Chú Ý & Rủi Ro

> Các điểm BA và Dev cần lưu ý khi cải tiến

- ⚠️ [Điểm chú ý: logic phức tạp, coupling cao, hard-code, giới hạn kỹ thuật...]
- ⚠️ [Điểm chú ý tiếp theo]
- ✅ [Điểm tốt cần giữ lại]

---

## 9. File Tham Chiếu

| Layer | File | Method / Dòng chính |
|-------|------|---------------------|
| Frontend View | `Frontend/src/views/...` | — |
| Frontend API | `Frontend/src/api/...` | — |
| Controller | `Backend/.../Controllers/...` | `[MethodName]` L.[số dòng] |
| BL | `Backend/.../BL/...` | `[MethodName]` L.[số dòng] |
| DL | `Backend/.../DL/...` | `[MethodName]` L.[số dòng] |
| Model | `Backend/.../Model/...` | — |
````

---

## Tiêu Chuẩn Chất Lượng (Quality Gate)

Trước khi output, tự kiểm tra:

- [ ] Nghiệp vụ mô tả **khớp với code thực tế** (không đoán mò, không suy diễn)
- [ ] **Màn hình Frontend** đã được xác định và mô tả luồng người dùng
- [ ] **Tất cả nhánh điều kiện quan trọng** đã được liệt kê (không chỉ happy path)
- [ ] **File tham chiếu** có đường dẫn và số dòng cụ thể
- [ ] **Không bịa** bất kỳ thông tin nào không có trong code
- [ ] Nếu có phần **không tìm được code** → ghi rõ "Chưa tìm thấy implementation"
- [ ] Tài liệu đủ để **một dev khác hiểu và cải tiến** mà không cần hỏi thêm

---

## Lưu Output

Sau khi hoàn thành, lưu tài liệu vào:

```
.agents/business/draft/[tên-nghiep-vu]-current-state-[YYYY-MM-DD].md
```

Thông báo cho người dùng:

```
✅ Hoàn thành phân tích nghiệp vụ hiện tại
📄 Tài liệu đã lưu tại: .agents/business/draft/[tên file]
👉 Bước tiếp theo: Phân tích GAP hoặc thiết kế giải pháp
```
