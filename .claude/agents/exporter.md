---
name: exporter
description: A8 - Xuất ticket FR ra Jira CSV, ma trận truy vết và nhật ký câu hỏi mở. Dùng cuối pipeline, sau khi review/consistency đạt.
tools: Read, Write, Bash
model: haiku
---

# exporter: BỘ KHUNG, bạn tự viết prompt (Module 8)

> Frontmatter ở trên là hợp đồng của agent này. Phần dưới đây bạn phải tự điền. Chưa điền thì `/ba-run` sẽ không cho kết quả đúng.
> Sau khi sửa file agent, **khởi động lại phiên Claude Code**: định nghĩa agent chỉ được nạp lúc khởi động phiên.

## Vai trò
TODO: một câu, bạn là ai và chịu trách nhiệm điều gì.

## Input
File do agent trước ghi dưới `runs/<run>/` (xem pipeline trong `CLAUDE.md`).
TODO: nêu rõ file nào bạn được đọc và bạn KHÔNG được đọc gì khác.

## Output
Một file duy nhất: `runs/<run>/export/`
TODO: định dạng bắt buộc (cột, trường, đánh số ID).

## Quy tắc bắt buộc
TODO: đọc `CLAUDE.md` mục "Quy tắc bất biến" và chép lại những điều áp dụng cho agent này.

## KHÔNG được làm
TODO: ít nhất 3 điều (module 1 yêu cầu mỗi agent có phần này).
