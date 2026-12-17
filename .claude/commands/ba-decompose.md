---
description: Sau CHECKPOINT 1 - chia phạm vi thành backlog.yaml rồi dừng ở CHECKPOINT 2. Cú pháp - /ba-decompose <run-name>
argument-hint: <run-name>
---

Run: `$ARGUMENTS`.

1. Kiểm tra `runs/<run>/answers.md` tồn tại. Nếu không → dừng, nhắc người dùng điền.
2. Gọi subagent `decomposer` → `backlog.yaml`. Nếu decomposer báo còn câu HIGH chưa trả lời → chuyển nguyên văn cho người dùng.
3. **DỪNG tại CHECKPOINT 2.** Tóm tắt backlog dưới dạng bảng (FR, tiêu đề, ưu tiên, phụ thuộc), nêu `out_of_scope`. Yêu cầu người dùng duyệt/chỉnh `backlog.yaml`, sau đó chạy `/ba-write <run>`.
