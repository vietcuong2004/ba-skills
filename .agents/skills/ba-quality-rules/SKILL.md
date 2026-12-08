---
name: ba-quality-rules
description: Bộ quy tắc chất lượng BA – kiểm tra tài liệu nghiệp vụ đúng chuẩn tiện dụng chung AMIS Chấm công. Tự động áp dụng mỗi khi BA phân tích nghiệp vụ hoặc viết tài liệu đặc tả.
trigger: (tự động) – áp dụng mỗi khi BA phân tích nghiệp vụ hoặc viết tài liệu nghiệp vụ
metadata:
  trigger: (tự động) – áp dụng mỗi khi BA phân tích nghiệp vụ hoặc viết tài liệu nghiệp vụ
---

# BA Quality Rules – Yêu Cầu Tiện Dụng Chung AMIS Chấm Công

## Mục tiêu

Mỗi khi BA **phân tích nghiệp vụ** hoặc **viết tài liệu đặc tả**, PHẢI tuân thủ toàn bộ quy tắc trong file này trước khi xuất tài liệu. Sau khi viết xong, chạy **Quality Checklist** ở cuối file để tự kiểm tra.

---

## PHẦN I – YÊU CẦU TIỆN DỤNG CHUNG

Nguồn: `Yêu cầu tiện dụng chung - AMIS Chấm công.xlsx` – Sheet "Yêu cầu tiện dụng"

---

### 1. DANH SÁCH

#### 1.1 Danh sách cột hiển thị
BA mô tả tại từng PBI về:
- Danh sách **cột mặc định** (hiển thị sẵn khi mở màn hình)
- Danh sách **cột tùy chỉnh** – liệt kê đầy đủ tất cả cột có thể hiển thị
- **Cố định** tại cột nào (nếu có)
- **Thứ tự sắp xếp** bản ghi: nếu nhiều tiêu chí thì liệt kê thứ tự ưu tiên
  VD: Sắp xếp danh sách đơn xin nghỉ theo: Từ ngày giảm dần → Đến ngày giảm dần → Alphabet mã nhân viên

#### 1.2 Quy tắc hiển thị giá trị (căn lề)
| Trường hợp | Title header | Dữ liệu |
|------------|-------------|---------|
| **Có** vạch ngăn cách cột | Căn giữa | Thời gian (Ngày/Tháng/Năm) → căn giữa; Số, tiền tệ → căn phải; Khác → căn trái |
| **Không có** vạch ngăn cách | Căn theo dữ liệu | Số, tiền tệ → căn phải; Khác → căn trái |

> ⚠️ **Bắt buộc:** Nếu giá trị không hiển thị hết trên cột → hover phải có **tooltip** hiển thị đầy đủ.

#### 1.3 Tùy chỉnh cột
- Có ở **tất cả** màn hình danh sách (ngoại lệ BA mô tả chi tiết)
- Chức năng bao gồm: ẩn/hiện cột, sắp xếp thứ tự cột, lấy lại mặc định
- Ngoài form tùy chỉnh: **ghim cột** qua hover icon; **kéo thả** cột để thay đổi thứ tự
- **Lưu tùy chỉnh theo user**

#### 1.4 Chức năng trên danh sách
BA mô tả:
- Các chức năng trên **toàn danh sách**, VD: cập nhật, xuất khẩu,...
- Chức năng hiển thị khi **tích chọn bản ghi** (1 hoặc nhiều), VD: xuất khẩu, sửa hàng loạt, xóa,...
- Chức năng hiển thị khi **hover vào từng bản ghi**, VD: sửa, xóa, ngừng theo dõi,...

#### 1.5 Phân trang
- Giá trị phân trang: **15, 25, 50, 100**
- Mặc định: **50**, nhớ theo user

#### 1.6 Màn hình trống
- Chưa có dữ liệu nào → hiển thị **màn hình trống** (có UI riêng tại mỗi màn hình), kèm chức năng **Thêm / Nhập khẩu**
- Đã có dữ liệu, user xóa trống: tại thời điểm sau khi xóa → hiển thị danh sách trạng thái "Chưa có dữ liệu"; nếu **reload** → quay về màn hình trống

#### 1.7 Load dữ liệu
- Khi đang load → hiển thị **Skeleton Loading** (áp dụng chung tất cả ứng dụng)

---

### 2. TÌM KIẾM

#### 2.1 Tiêu chí tìm kiếm
- Thông thường sẽ cho phép tìm kiếm theo một số keyword chính để định danh bản ghi, VD: mã, tên
- Nếu có ngoại lệ → BA mô tả chi tiết tại PBI

#### 2.2 Quy tắc tìm kiếm
- **Auto search** khi nhập từ khóa (nhập đến đâu hiển thị kết quả đến đó)
- Không có dữ liệu → hiển thị text **"Không có dữ liệu"** trên màn hình

---

### 3. LỌC

#### 3.1 Quy tắc hiển thị
- Bộ lọc có ở **tất cả** màn hình danh sách (ngoại lệ BA mô tả chi tiết)

#### 3.2 Điều kiện lọc
- Áp dụng quy tắc điều kiện lọc **chung theo từng kiểu dữ liệu** → xem **Phần II** (Danh sách kiểu dữ liệu)

#### 3.3 Tiêu chí lọc
- Cho phép lọc theo **tất cả trường** (ngoại lệ: BA mô tả danh sách tiêu chí lọc tại từng PBI)

---

### 4. XEM

#### 4.1 Quy tắc hiển thị
- Hiển thị **đầy đủ** các thông tin đã khai báo (hầu hết giống form thêm)
- **Không** đánh dấu trường bắt buộc (không hiển thị dấu `*`)

#### 4.2 Kiểu dữ liệu đặc biệt cần lưu ý
| Kiểu | Cách hiển thị |
|------|---------------|
| Chọn nhiều | Hiển thị dạng **tag**, mỗi giá trị là 1 tag |
| Tải tệp | Tên tệp dạng **hyperlink** → nhấn để download |
| Email | Hiển thị dạng **hyperlink** → nhấn để mở ứng dụng email (hoặc mở thiết lập nếu chưa cài) |
| Đường dẫn | Hiển thị dạng **hyperlink** → nhấn để mở trình duyệt web |

---

### 5. THÊM MỚI

#### 5.1 Yêu cầu nhập liệu / thao tác
- Thực hiện theo **phân quyền** (chi tiết phân quyền ở PBI Phân quyền)
- **Tab order**: trên → dưới → trái → phải
- **Quy tắc validate chung** (nếu có thêm quy tắc riêng → mô tả trong PBI):
  - Để trống trường require → bôi đỏ trường + cảnh báo: `"<Tên trường> không được để trống"`
  - Nhập trùng giá trị → bôi đỏ trường + cảnh báo: `"<Tên trường> đã tồn tại"`
  - Nhập sai định dạng → bôi đỏ + cảnh báo: `"<Tên trường> không đúng định dạng"`

#### 5.2 Thông báo sau khi thêm
- Toast: **"Thêm mới \<tên đối tượng\> thành công"**
  VD: `"Thêm mới ca làm việc thành công"`

#### 5.3 Xác nhận khi hủy bỏ thao tác thêm
- Khi user nhập liệu nhưng nhấn Hủy / tắt form / back → popup:
  **"Bạn có muốn lưu lại các thông tin vừa nhập không?"**
- 3 lựa chọn:
  - **Hủy**: đóng popup, giữ nguyên màn hình nhập liệu
  - **Không lưu**: đóng popup + form, không thêm bản ghi
  - **Lưu**: đóng popup + form, thêm bản ghi

---

### 6. SỬA

#### 6.1 Yêu cầu nhập liệu / thao tác
- Thực hiện theo **phân quyền**
- Chỉ cho phép với **từng bản ghi** (tích chọn nhiều bản ghi → không hiển thị chức năng)
- Tab order + validate: **giống form thêm mới** (ngoại lệ mô tả trong PBI)

#### 6.2 Thông báo sau khi sửa
- Toast: **"Sửa \<loại đối tượng\> thành công"**
  VD: `"Sửa ca làm việc thành công"`

#### 6.3 Xác nhận khi hủy bỏ thao tác sửa
- Điều kiện: user đã sửa ít nhất 1 thông tin so với bản ghi cũ, rồi nhấn Hủy / tắt form / back
- Popup + 3 lựa chọn: **giống Thêm mới**

---

### 7. XÓA

#### 7.1 Yêu cầu
- Thực hiện theo **phân quyền**
- Cho phép thực hiện tại:
  - Từng bản ghi
  - Tích chọn nhiều bản ghi

#### 7.2 Xác nhận trước khi xóa
- Xóa **1** đối tượng: `"Bạn có chắc chắn muốn xóa <tên đối tượng> không?"`
- Xóa **nhiều** đối tượng: `"Bạn có chắc chắn muốn xóa các <loại đối tượng> đã chọn không?"`
- 2 lựa chọn: **Hủy** / **Xóa**

#### 7.3 Thông báo sau khi xóa
- Toast: **"Xóa \<loại đối tượng\> thành công"**
  VD: `"Xóa ca làm việc thành công"`

---

### 8. NHẬP KHẨU

#### 8.1 Quy tắc nhập khẩu
- Thực hiện theo **phân quyền**
- Gồm **3 bước**: Chọn file → Ghép trường thông tin → Kiểm tra dữ liệu
- BA tạo PBI mô tả màn hình nhập khẩu **chung** (chỉ mô tả 1 lần về giao diện). Quy tắc NK riêng tại từng nghiệp vụ → mô tả trong PBI tương ứng

#### 8.2 File mẫu nhập khẩu
BA thiết kế file mẫu trên Excel, bao gồm:
- Title file NK
- Các cột dữ liệu nhập khẩu
- **Data validation** cho từng cột (mô tả cách nhập liệu, các giá trị có thể chọn nếu là combobox)
- Quy tắc format file:
  - Font: **Times New Roman**
  - Size: Title **16pt**, Dữ liệu **12pt**
  - Header: **căn giữa**, **in đậm**, **nền xám** (phân biệt với phần dữ liệu)

#### 8.3 File tải xuống kết quả nhập khẩu
- Có cột **Kết quả** và **Giải thích** (hiển thị chữ màu đỏ)
- Format: **giống file mẫu nhập khẩu**

---

### 9. XUẤT KHẨU

#### 9.1 Quy tắc xuất khẩu
- Thực hiện theo **phân quyền**
- Cho phép xuất:
  - Toàn danh sách
  - Tích chọn các bản ghi

---

### 10. NHẬP LIỆU

#### 10.1 Quy tắc nhập liệu / hiển thị giá trị sau khi nhập
→ Áp dụng theo từng **kiểu dữ liệu** – xem **Phần II** bên dưới

---

### 11. THÔNG BÁO / CẢNH BÁO

#### 11.1 Thực hiện hành động thành công
- Hiển thị **toast message**
  VD: `"Thêm mới ca làm việc thành công"`

#### 11.2 Cảnh báo không có quyền
- Toast: **"Bạn không có quyền thực hiện chức năng này"**

#### 11.3 Cảnh báo lỗi ngay tại trường
Áp dụng khi:
- Để trống trường require
- Sai định dạng trường
- Trùng giá trị
- Sai quy tắc nhập liệu

VD: `"Mã ca không được để trống"` | `"Giờ kết thúc ca phải lớn hơn giờ bắt đầu ca"`

#### 11.4 Cảnh báo lỗi khi lưu
VD: `"Ca làm việc đã phát sinh dữ liệu liên quan. Bạn không thể xóa"`

#### 11.5 Xác nhận khi thực hiện 1 hành động
- Hiển thị **dạng popup**
- Nội dung **tùy biến** theo từng trường hợp (mô tả chi tiết trong PBI)
- Các nút: **Hủy** + tên action chính (Xóa / Lưu / Cập nhật / Kích hoạt,...)
  VD: `"Bạn có thực sự muốn xóa ca làm việc <Tên ca> không?"` → Hủy / Xóa

---

## PHẦN II – DANH SÁCH KIỂU DỮ LIỆU

Nguồn: Sheet "Danh sách kiểu dữ liệu"

BA PHẢI áp dụng đúng quy tắc nhập liệu, max length, và điều kiện lọc theo bảng sau khi đặc tả từng trường:

---

### 1. Một dòng (Text)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Freetext, nội dung hiển thị **1 dòng** |
| Max length | **255** ký tự |
| Điều kiện lọc | Chứa / Bằng / Bắt đầu bằng / Kết thúc bằng / Không chứa / Trống / Không trống |
| Giá trị lọc | Người dùng tự nhập freetext |

---

### 2. Nhiều dòng (Textarea)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Freetext, Enter để xuống dòng. Sau khi lưu hiển thị đúng số dòng như khai báo |
| Max length | **2000** ký tự |
| Điều kiện lọc | Chứa / Bằng / Bắt đầu bằng / Kết thúc bằng / Không chứa / Trống / Không trống |
| Giá trị lọc | Người dùng tự nhập freetext |

---

### 3. Chọn một (Combobox)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Chọn **1 giá trị** từ combo |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác / Trống / Không trống |
| Giá trị lọc | Chọn từ combo (cho phép chọn nhiều, hiển thị dạng tag) |

---

### 4. Chọn nhiều (Combobox multiple)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Combo có **checkbox** trước giá trị, cho phép chọn nhiều. Kết quả hiển thị dạng **tag** |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác / Trống / Không trống |
| Giá trị lọc | Chọn từ combo (nhiều giá trị, tag) |

---

### 5. Chọn người dùng / nhân viên
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Combo danh sách nhân viên gồm: **Mã nhân viên**, **Họ tên**, **Vị trí công việc**. Cách lấy dữ liệu **tùy biến theo từng PBI** – BA mô tả chi tiết |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác / Trống / Không trống |
| Giá trị lọc | Chọn nhiều, hiển thị **tên nhân viên** dạng tag |

---

### 6. Ngày (Date)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Dạng `DD/MM/YYYY` hoặc chọn từ **date picker** |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác / Nhỏ hơn / Nhỏ hơn hoặc bằng / Lớn hơn / Lớn hơn hoặc bằng / Trống / Không trống / Hôm nay / Tuần này / Tháng này / Năm nay / Hôm qua / Tuần trước / Tháng trước / Năm trước / Ngày mai / Tuần sau / Tháng sau / Năm sau / Trong khoảng |
| Giá trị lọc | Bằng/Khác/Lớn/Nhỏ hơn → nhập `DD/MM/YYYY`; Cố định (Hôm nay/Tuần này,...) → không hiện ô nhập; Trong khoảng → **2 ô nhập** |

---

### 7. Ngày - giờ (DateTime)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Dạng `DD/MM/YYYY - HH:MM` hoặc date picker |
| Max length | Không có |
| Điều kiện lọc | (giống Ngày) |
| Giá trị lọc | Bằng/Khác/Lớn/Nhỏ hơn → nhập `DD/MM/YYYY - HH:MM`; Cố định → không hiện ô; Trong khoảng → 2 ô |

---

### 8. Giờ (Time)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Dạng `HH:MM` |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác / Nhỏ hơn / Nhỏ hơn hoặc bằng / Lớn hơn / Lớn hơn hoặc bằng / Trống / Không trống / Trong khoảng |
| Giá trị lọc | Bằng/Khác/Lớn/Nhỏ hơn → nhập `HH:MM`; Trống/Không trống → không hiện ô; Trong khoảng → 2 ô |

---

### 9. Tháng (Month)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Dạng `MM/YYYY` hoặc date picker |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác / Nhỏ hơn / Nhỏ hơn hoặc bằng / Lớn hơn / Lớn hơn hoặc bằng / Trống / Không trống / Tháng này / Năm này / Tháng trước / Năm trước / Tháng sau / Năm sau / Trong khoảng |
| Giá trị lọc | Bằng/Khác/Lớn/Nhỏ hơn → nhập `MM/YYYY`; Cố định → không hiện ô; Trong khoảng → 2 ô |

---

### 10. Số (Number)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Nhập dạng số |
| Hiển thị mặc định | 2 chữ số thập phân; dấu `,` ngăn phần thập phân; dấu `.` ngăn phần nghìn (có thể theo thiết lập định dạng của người dùng) |
| Max length | **20** ký tự |
| Điều kiện lọc | Bằng / Khác / Nhỏ hơn / Nhỏ hơn hoặc bằng / Lớn hơn / Lớn hơn hoặc bằng / Trống / Không trống |
| Giá trị lọc | Nhập dạng số |

---

### 11. Mã tự động
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | **Tự động sinh tăng** theo quy tắc (thông thường có check trùng) |
| Max length | **30** ký tự |
| Điều kiện lọc | Chứa / Bằng / Bắt đầu bằng / Kết thúc bằng / Không chứa / Trống / Không trống |
| Giá trị lọc | Người dùng tự nhập freetext |

---

### 12. Tiền tệ (Currency)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Nhập dạng số |
| Hiển thị | Giống Số (2 thập phân, dấu phân cách); theo thiết lập định dạng tiền tệ người dùng (nếu có) |
| Max length | **20** ký tự |
| Điều kiện lọc | Bằng / Khác / Nhỏ hơn / Nhỏ hơn hoặc bằng / Lớn hơn / Lớn hơn hoặc bằng / Trống / Không trống |
| Giá trị lọc | Nhập dạng số |

---

### 13. Đường dẫn (URL)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Nhập text dạng URL |
| Hiển thị | Dạng **hyperlink** → nhấn điều hướng đến link người dùng nhập |
| Max length | **255** ký tự |
| Điều kiện lọc | Chứa / Bằng / Bắt đầu bằng / Kết thúc bằng / Không chứa / Trống / Không trống |
| Giá trị lọc | Nhập freetext |

---

### 14. Tích chọn (Checkbox / Boolean)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | **Checkbox** (tích / bỏ tích) |
| Max length | Không có |
| Điều kiện lọc | Bằng / Khác |
| Giá trị lọc | Chọn từ: **Có** / **Không** |

---

### 15. Tải ảnh (Image upload)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Chọn ảnh để hiển thị trên trường |
| Hiển thị sau tải | Tùy biến theo từng form (BA mô tả chi tiết trong PBI) |
| Max length | Không có |
| Lọc | **Không lọc** các trường có định dạng này |

---

### 16. Tải tệp (File upload)
| Mục | Quy tắc |
|-----|---------|
| Nhập liệu | Chọn tập tin để tải lên |
| Hiển thị trên danh sách | Tên tệp dạng **hyperlink** + icon preview → nhấn để download |
| Hiển thị chi tiết | Tên tệp dạng **hyperlink** → nhấn để download |
| Max length | Không có |
| Lọc | **Không lọc** các trường có định dạng này |

---

## PHẦN III – QUALITY CHECKLIST (Chạy sau khi viết tài liệu)

Sau khi hoàn thành phân tích hoặc viết tài liệu đặc tả, BA tự kiểm tra theo checklist sau:

### A. Màn hình Danh sách
- [ ] Đã mô tả danh sách cột mặc định?
- [ ] Đã mô tả đầy đủ danh sách cột tùy chỉnh?
- [ ] Đã chỉ rõ cột cố định (nếu có)?
- [ ] Đã mô tả thứ tự sắp xếp bản ghi (ưu tiên)?
- [ ] Đã mô tả chức năng toàn danh sách + khi tích chọn bản ghi?
- [ ] Đã áp dụng phân trang 15/25/50/100, mặc định 50?

### B. Tìm kiếm & Lọc
- [ ] Tiêu chí tìm kiếm: nếu không theo toàn bộ grid → đã liệt kê ngoại lệ?
- [ ] Điều kiện lọc đúng theo kiểu dữ liệu từng trường (Phần II)?
- [ ] Tiêu chí lọc: nếu không theo toàn bộ trường → đã liệt kê ngoại lệ?

### C. Thêm / Sửa
- [ ] Đã mô tả validate: trống, trùng, sai định dạng?
- [ ] Toast message đúng format: `"Thêm mới/Sửa <đối tượng> thành công"`?
- [ ] Đã có popup xác nhận khi hủy bỏ (3 nút: Hủy / Không lưu / Lưu)?

### D. Xóa
- [ ] Popup xác nhận đúng: 1 bản ghi vs nhiều bản ghi?
- [ ] Toast đúng format: `"Xóa <đối tượng> thành công"`?

### E. Nhập khẩu (nếu có)
- [ ] Đã thiết kế file mẫu NK đúng format (Font TNR, size, header nền xám)?
- [ ] Đã thiết kế file kết quả NK với cột Kết quả + Giải thích (chữ đỏ)?

### F. Kiểu dữ liệu từng trường
- [ ] Mỗi trường đã xác định đúng kiểu dữ liệu theo Phần II?
- [ ] Max length đúng theo quy định (255/2000/30/20)?
- [ ] Điều kiện lọc trong bộ lọc nâng cao đúng theo kiểu?

### G. Thông báo
- [ ] Mô tả đủ 5 loại thông báo: thành công / không quyền / lỗi tại trường / lỗi khi lưu / popup xác nhận?

---

## Cảnh báo

> ⚠️ **Nếu tài liệu THIẾU** bất kỳ mục nào trong checklist → PHẢI bổ sung trước khi hoàn thành, KHÔNG được bỏ qua.

> ⚠️ **Nếu có ngoại lệ** so với quy tắc chung → PHẢI ghi rõ ngoại lệ đó trong PBI, không được im lặng.

> ⚠️ **Không tự sáng tạo** quy tắc UX/UI khác với chuẩn trên. Nếu có yêu cầu đặc biệt → ghi rõ lý do và thống nhất với team.

