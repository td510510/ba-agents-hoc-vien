---
name: fr-standard
description: Chuẩn viết và chấm ticket Functional Requirement (template 12 section, rubric, glossary, ví dụ vàng). Dùng khi viết, review, hoặc sửa FR.
---

# Chuẩn FR của tổ chức

Tài liệu tham chiếu (đọc khi cần, không đọc hết nếu không cần):

- `template.md` — khung ticket bắt buộc (12 section, front matter).
- `template-nfr.md` — khung riêng cho ticket phi chức năng (tiêu đề bắt đầu "NFR -"): giữ 12 tiêu đề nhưng đổi cách điền, scenario phải là phép đo mà hệ thống có thể làm fail.
- `rubric.md` — thang chấm 8 tiêu chí cho critic.
- `glossary.md` — thuật ngữ nghiệp vụ; dùng ĐÚNG tên, không đặt đồng nghĩa mới.
- `examples/good-FR.md` — ticket đạt chuẩn (copy phong cách).
- `examples/bad-FR.md` — ticket tệ, chưa có chú thích (bạn tự tìm lỗi ở module 2).

## Nguyên tắc cốt lõi
1. Một cách hiểu duy nhất — dev và tester đọc phải ra cùng một kết quả.
2. Kiểm thử được — mỗi rule có ít nhất một scenario với giá trị cụ thể.
3. Truy vết được — mọi chi tiết đều có `S-xxx`/`A-xxx` hoặc `[ASSUMPTION]`.
4. Chỉ mô tả "cái gì", không mô tả "làm thế nào" (không DB/API/framework).
5. Ngoại lệ quan trọng ngang luồng chính.
