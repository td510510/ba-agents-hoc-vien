---
description: Viết ticket FR cho toàn bộ backlog đã duyệt (song song), rồi review và sửa tối đa 2 vòng. Cú pháp - /ba-write <run-name> [FR-ids]
argument-hint: <run-name> [FR-001 FR-002 ...]
---

Tham số: `$ARGUMENTS` (run-name, tuỳ chọn danh sách FR; mặc định tất cả FR có `status: draft` trong backlog).

1. Đọc `backlog.yaml`. Liệt kê FR cần viết (bỏ qua FR đã có file đạt PASS trong `review.md` trừ khi người dùng chỉ định).
2. Gọi subagent `fr-writer` cho từng FR. Chỉ truyền FR-ID và tên run; writer tự đọc file.
   - **FR độc lập** (không phụ thuộc nhau, không cùng actor/cùng luồng): có thể song song, tối đa 4 FR/lượt (giới hạn quota).
   - **FR liên quan** (có `depends_on` lẫn nhau, hoặc là cặp song sinh như duyệt/từ chối): viết **lần lượt**. Sau mỗi ticket, lấy các câu thông báo, tên thao tác và thứ tự ưu tiên điều kiện chặn của nó (nguyên văn) truyền vào prompt của writer kế tiếp, để các ticket không lệch nhau.
   - Khi sửa (bước 4) cũng áp dụng như trên.
3. Gọi `critic` → `review.md`.
4. Với FR bị REVISE: gọi lại `fr-writer` ở chế độ SỬA, rồi `critic` lại. Tối đa **2 vòng**; còn lỗi sau vòng 2 thì để nguyên và đưa vào báo cáo. KHÔNG tự sửa `backlog.yaml` ở bước này: lỗi do backlog chỉ liệt kê cho người dùng. Writer không được sửa chữ của business rule để qua validator; nếu rule tham chiếu mã khác, ghi `[OPEN]`.
5. Gọi `consistency` → `consistency.md`.
6. Báo cáo: số FR PASS/REVISE, số lỗi consistency, tổng số `[ASSUMPTION]`. Hướng dẫn người dùng đọc `review.md`/`consistency.md`, sửa tay nếu cần, rồi chạy `/ba-export <run>`.
