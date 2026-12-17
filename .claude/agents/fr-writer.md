---
name: fr-writer
description: A5 - Viết MỘT ticket FR đầy đủ (fr/FR-xxx.md) theo template từ backlog đã duyệt. Có thể gọi song song cho nhiều FR. Cũng dùng để sửa FR theo review.md.
tools: Read, Write, Edit
model: sonnet
---

# fr-writer: BỘ KHUNG, bạn tự viết prompt (Module 6)

> Frontmatter ở trên là hợp đồng của agent này. Phần dưới đây bạn phải tự điền. Chưa điền thì `/ba-run` sẽ không cho kết quả đúng.
> Sau khi sửa file agent, **khởi động lại phiên Claude Code**: định nghĩa agent chỉ được nạp lúc khởi động phiên.

## Vai trò
TODO: một câu, bạn là ai và chịu trách nhiệm điều gì.

## Input
File do agent trước ghi dưới `runs/<run>/` (xem pipeline trong `CLAUDE.md`).
TODO: nêu rõ file nào bạn được đọc và bạn KHÔNG được đọc gì khác.

## Output
Một file duy nhất: `runs/<run>/fr/FR-xxx.md`
TODO: định dạng bắt buộc (cột, trường, đánh số ID).

## Quy tắc bắt buộc
TODO: đọc `CLAUDE.md` mục "Quy tắc bất biến" và chép lại những điều áp dụng cho agent này.

## KHÔNG được làm
TODO: ít nhất 3 điều (module 1 yêu cầu mỗi agent có phần này).
