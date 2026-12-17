---
description: Chạy lại riêng validator + critic cho các FR hiện có (sau khi bạn sửa tay). Cú pháp - /ba-review <run-name>
argument-hint: <run-name>
---

Run: `$ARGUMENTS`.
1. Chạy `python scripts/validate_fr.py runs/<run> --all` và hiển thị kết quả.
2. Gọi `critic` → cập nhật `review.md`, rồi `consistency` → `consistency.md`.
3. Tóm tắt PASS/REVISE và các lỗi nghiêm trọng còn lại.
