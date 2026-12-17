# Mẫu định dạng cho Module 3

Ba file này cho thấy **hình dạng** đầu ra của `intake` và `extractor` trên một tình huống ngắn (đổi size giày) **không trùng với case nào dùng làm bài tập**.

| File | Là gì |
|---|---|
| `input-mau.txt` | Yêu cầu thô (một email ngắn) |
| `sources-mau.md` | Đầu ra mẫu của `intake` |
| `model-mau.yaml` | Đầu ra mẫu của `extractor` |

## Bạn được và không được làm gì với mẫu
- **Được:** dùng cùng tiền tố ID (`S-`, `ACT-`, `G-`, `PR-`, `E-`, `BR-`, `NFR-`, `CON-`, `AS-`, `CF-`, `T-`) và các trường `src`, `kind`, `confidence`, `vague`. Các agent ở module sau (gap-hunter, decomposer) sẽ đọc `model.yaml`, nên cả nhóm nên thống nhất định dạng. Nếu đổi định dạng, hãy ghi lý do và sửa các agent đọc nó.
- **Không được:** chép nội dung mẫu vào case của bạn. Mẫu có chủ ý chứa một mâu thuẫn (S-009 ↔ S-010), một giá trị mơ hồ ("nhanh") và một việc "tính sau" (S-008) để bạn thấy chúng được ghi ở đâu. Case của bạn có bẫy khác.

## Quy ước cần nhớ
1. Intake chỉ phân loại và chép nguyên văn. Không diễn giải, không rút rule.
2. Extractor chỉ trích những gì có trong `sources.md`. Suy ra thì ghi `kind: assumption` và `confidence`.
3. Từ mơ hồ không được biến thành con số; đánh dấu `vague: true` và để gap-hunter hỏi.
4. Giải pháp kỹ thuật do người viết yêu cầu nêu (ví dụ một tên công cụ) là **ràng buộc** (`constraints`), không phải yêu cầu nghiệp vụ.
5. Mã `BR-` ở đây là **đề xuất** của extractor. Sổ chính thức nằm ở `backlog.yaml` do decomposer cấp (module 5): giữ các mã đã có, thêm mã mới.

## Định nghĩa nhanh (để cả nhóm dùng giống nhau)
- **`confidence`:** `high` = nguồn nói rõ, một người có thẩm quyền, không có từ mơ hồ; `medium` = có từ mơ hồ hoặc người nói tự chưa chắc ("mình nghĩ"); `low` = suy ra, hoặc chính nguồn nói là chưa chốt ("để mình hỏi lại", "chờ xác nhận").
- **Nhãn của intake:** `[REQUIREMENT]` điều hệ thống phải làm/tuân theo; `[CONSTRAINT]` ràng buộc (hạn, phạm vi, công cụ bắt buộc); `[CONTEXT]` bối cảnh (tiêu đề, giới thiệu); `[QUESTION]` câu hỏi chưa có đáp; `[OPINION]` ý kiến cá nhân hoặc việc hoãn ("để xem sau"); `[NOISE]` chào hỏi, cảm ơn, không mang thông tin. Phân loại không chắc thì chọn nhãn an toàn hơn (không phải `[REQUIREMENT]`) và để extractor quyết.
- **Nhãn người nói đầu dòng** (ví dụ `Hùng:` trong biên bản chat): chuyển sang cột Người nói, phần còn lại chép nguyên văn. Phần ghi chú kiểu "Ghi chú thêm từ Bình (CSKH):" là một phần câu, giữ nguyên.
- **`src` rỗng** chỉ hợp lệ khi `kind: assumption` (kèm `confidence`), ví dụ "không có nguồn nêu ngân sách".
- **Chạy lại:** chỉ thêm ID mới, không đổi hay xóa ID cũ (quy tắc 5 trong `CLAUDE.md`). Mục không còn đúng thì thêm `status: deprecated` kèm lý do.
- **Kiểm tra bằng máy:** `python scripts/validate_fr.py --model runs/<run>` kiểm mọi mục có `src`, mã S tồn tại, ID không trùng.
