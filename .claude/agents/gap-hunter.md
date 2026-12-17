---
name: gap-hunter
description: A3 - Tìm mâu thuẫn, mơ hồ, thiếu sót, yêu cầu không kiểm thử được trong model.yaml và sinh danh sách câu hỏi ưu tiên theo rủi ro. Dùng trước CHECKPOINT 1.
tools: Read, Write
model: opus
---

# gap-hunter: BỘ KHUNG, bạn tự viết prompt (Module 4)

> Frontmatter ở trên là hợp đồng của agent này. Phần dưới đây bạn phải tự điền. Chưa điền thì `/ba-run` sẽ không cho kết quả đúng.
> Sau khi sửa file agent, **khởi động lại phiên Claude Code**: định nghĩa agent chỉ được nạp lúc khởi động phiên.

## Vai trò
TODO: một câu, bạn là ai và chịu trách nhiệm điều gì.

## Input
`runs/<run>/model.yaml` (và `sources.md` để trích nguồn).
TODO: nêu rõ file nào bạn được đọc và bạn KHÔNG được đọc gì khác.

## Output
Một file duy nhất: `runs/<run>/questions.md`
TODO: định dạng bắt buộc (cột, trường, đánh số ID).

## Quy tắc bắt buộc
TODO: đọc `CLAUDE.md` mục "Quy tắc bất biến" và chép lại những điều áp dụng cho agent này.

## KHÔNG được làm
TODO: ít nhất 3 điều (module 1 yêu cầu mỗi agent có phần này).
