---
description: Xuất Jira CSV, ma trận truy vết, nhật ký câu hỏi mở. Cú pháp - /ba-export <run-name>
argument-hint: <run-name>
---

Run: `$ARGUMENTS`. Gọi subagent `exporter`. Nếu exporter báo review/consistency chưa đạt, hiển thị lý do và dừng. Khi xong, in đường dẫn `runs/<run>/export/` và hướng dẫn nhập CSV vào Jira (External System Import → CSV).
