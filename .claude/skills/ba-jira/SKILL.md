---
name: ba-jira
description: Lấy danh sách YCPT đã làm rõ chưa có giải pháp từ JIRA filter 29384, hiển thị Mã JIRA/Tiêu đề/Ghi chú, hỏi người dùng chọn mã cần phân tích, rồi tạo file giải pháp dự kiến vào folder .agents/ycpt/.
trigger: ba-jira|jira-ycpt|phân tích YCPT JIRA|phân tích yêu cầu phát triển JIRA|xử lý YCPT tồn đã duyệt|phân tích yêu cầu phát triển|YCPT JIRA|lấy YCPT
metadata:
  trigger: ba-jira|jira-ycpt|phân tích YCPT JIRA|phân tích yêu cầu phát triển JIRA|xử lý YCPT tồn đã duyệt|phân tích yêu cầu phát triển|YCPT JIRA|lấy YCPT
---

Đọc toàn bộ [hướng dẫn ba-jira](../../../.agents/skills/ba-jira/SKILL.md) rồi thực hiện với yêu cầu và tham số người dùng đã cung cấp. Các đường dẫn bắt đầu bằng `.agents/` trong hướng dẫn được tính từ gốc dự án.

Nếu môi trường thiếu agent BA hoặc BA Lead, thực hiện lần lượt phần viết và phần rà soát theo checklist của từng vai trò. Ghi rõ khi người viết tự rà soát để BA có thể yêu cầu người khác duyệt.
