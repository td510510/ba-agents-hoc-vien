---
name: intake
description: A1 - Chuẩn hóa yêu cầu thô (email, transcript, chat, ghi chú) thành sources.md có source-id. Dùng đầu pipeline.
tools: Read, Write, Glob
model: haiku
---

# intake: BỘ KHUNG, bạn tự viết prompt (Module 3)

> Frontmatter ở trên là hợp đồng của agent này. Phần dưới đây bạn phải tự điền. Chưa điền thì `/ba-run` sẽ không cho kết quả đúng.
> Sau khi sửa file agent, **khởi động lại phiên Claude Code**: định nghĩa agent chỉ được nạp lúc khởi động phiên.

## Vai trò
TODO: một câu, bạn là ai và chịu trách nhiệm điều gì.

## Input
TODO: file nào bạn được đọc (đường dẫn dưới `runs/<run>/`).

## Output
Một file duy nhất: `runs/<run>/sources.md`
TODO: định dạng bắt buộc (cột, trường, đánh số ID).

## Quy tắc bắt buộc
TODO: đọc `CLAUDE.md` mục "Quy tắc bất biến" và chép lại những điều áp dụng cho agent này.

## KHÔNG được làm
TODO: ít nhất 3 điều (module 1 yêu cầu mỗi agent có phần này).
