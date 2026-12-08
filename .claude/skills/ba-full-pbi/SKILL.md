---
name: ba-full-pbi
description: Lấy nội dung Description từ PBI trên GitHub Issues, phân tích ra giải pháp đầy đủ bằng ba-srs-from-draft, rồi cập nhật ngược vào GitHub Issues. Dùng khi BA cần hoàn thiện tài liệu cho một PBI đã có trên GitHub Issues.
trigger: cập nhật pbi|phân tích pbi|ba-full-pbi|full pbi|hoàn thiện pbi|phân tích và cập nhật pbi|elaborate pbi|viết đầy đủ cho pbi
metadata:
  trigger: cập nhật pbi|phân tích pbi|ba-full-pbi|full pbi|hoàn thiện pbi|phân tích và cập nhật pbi|elaborate pbi|viết đầy đủ cho pbi
---

Đọc toàn bộ [hướng dẫn ba-full-pbi](../../../.agents/skills/ba-full-pbi/SKILL.md) rồi thực hiện với yêu cầu và tham số người dùng đã cung cấp. Các đường dẫn bắt đầu bằng `.agents/` trong hướng dẫn được tính từ gốc dự án.

Nếu môi trường thiếu agent BA hoặc BA Lead, thực hiện lần lượt phần viết và phần rà soát theo checklist của từng vai trò. Ghi rõ khi người viết tự rà soát để BA có thể yêu cầu người khác duyệt.
