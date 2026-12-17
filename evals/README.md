# Evals

Mỗi case có thư mục riêng: `evals/<case>/`
- `expected-gaps.md` — câu hỏi Gap Hunter phải tìm ra.
- `gold/FR-xxx.md` — ticket chuẩn do BA viết tay (để so sánh).

Quy trình đo (mỗi lần đổi prompt/agent):
1. Chạy pipeline trên case → `runs/<run>/`.
2. **Tất định:** `python scripts/validate_fr.py runs/<run> --all` → tỷ lệ ticket qua ngay lần đầu.
3. **Gap Hunter:** so `questions.md` với `expected-gaps.md` (phủ, câu thừa).
4. **Chất lượng ticket:** điểm rubric trong `review.md`; so sánh với `gold/`.
5. **Ổn định:** chạy lại 3 lần, so số FR và số câu hỏi HIGH.
6. **Chi phí:** ghi nhận số lượt/lượng quota đã dùng (xem `/usage` hoặc `/cost` trong Claude Code) / số ticket.
7. Ghi kết quả vào `evals/results.md` (ngày, phiên bản prompt, các chỉ số).

Gold hiện có: case1. Case 2–4: học viên tự viết gold trong buổi thực hành (mỗi case có bẫy riêng, xem `inputs/`).

> **Bản học viên:** các file `gold/` và `expected-gaps.md` được giảng viên phát khi nộp bài, không có sẵn trong repo này.
