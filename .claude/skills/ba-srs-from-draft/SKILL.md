---
name: ba-srs-from-draft
description: Viết tài liệu bàn giao hoàn chỉnh từ giải pháp sơ bộ. Nhận giải pháp sơ bộ + thiết kế → phân tích code sâu → giải pháp chi tiết → tài liệu PBI chuẩn bàn giao. Orchestrate ba-solution-design → ba-quality-rules → ba-write-srs thành một luồng liên tục.
trigger: ba-srs-from-draft|viết tài liệu hoàn chỉnh|viết tài liệu bàn giao|viết tài liệu từ giải pháp sơ bộ|elaborate solution|chi tiết hóa giải pháp
metadata:
  trigger: ba-srs-from-draft|viết tài liệu hoàn chỉnh|viết tài liệu bàn giao|viết tài liệu từ giải pháp sơ bộ|elaborate solution|chi tiết hóa giải pháp
---

Đọc toàn bộ [hướng dẫn ba-srs-from-draft](../../../.agents/skills/ba-srs-from-draft/SKILL.md) rồi thực hiện với yêu cầu và tham số người dùng đã cung cấp. Các đường dẫn bắt đầu bằng `.agents/` trong hướng dẫn được tính từ gốc dự án.

Nếu môi trường thiếu công cụ gửi thông báo cho DevLead, hiển thị nguyên văn thông báo bàn giao để BA chuyển tiếp và ghi rõ trạng thái chưa gửi.
