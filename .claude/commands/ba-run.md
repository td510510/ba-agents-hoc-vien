---
description: Chạy pipeline BA từ đầu đến CHECKPOINT 1 (hoặc tiếp tục từ bước đang dở). Cú pháp - /ba-run <run-name> <đường dẫn input>
argument-hint: <run-name> <inputs/case-x>
---

Điều phối pipeline BA. Tham số: `$ARGUMENTS` (run-name, đường dẫn input). Bạn là orchestrator: KHÔNG tự viết nội dung nghiệp vụ, hãy giao cho subagent và kiểm tra file kết quả.

## Cách chạy
1. Tạo `runs/<run>/` nếu chưa có. Xem file nào đã tồn tại để **tiếp tục từ bước dở**, không chạy lại bước đã xong (tiết kiệm quota) trừ khi người dùng yêu cầu.
2. Theo thứ tự, gọi subagent và xác nhận file output tồn tại trước khi sang bước sau:
   - `intake` → `sources.md`
   - `extractor` → `model.yaml`
   - `gap-hunter` → `questions.md`
3. **DỪNG tại CHECKPOINT 1.** In ra: số câu hỏi theo mức rủi ro, đường dẫn `questions.md`, và hướng dẫn tạo `runs/<run>/answers.md`, mỗi dòng `Q-001: <đáp án>`. Câu Loại D có thể gõ `OK` để chấp nhận gợi ý; câu Loại V (ngưỡng, SLA, thời hạn lưu, chỉ tiêu...) bắt buộc ghi giá trị cụ thể, `OK` không hợp lệ. Liệt kê riêng các câu Loại V. Nhắc: sau khi điền, chạy `/ba-decompose <run>`.

Không tiếp tục sang bước tiếp theo khi chưa có `answers.md`.
