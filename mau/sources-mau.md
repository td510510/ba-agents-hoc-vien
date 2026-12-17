# Sources — mau

| ID | Loại | Người nói | Ngày | File:vị trí | Nội dung nguyên văn |
|----|------|-----------|------|-------------|---------------------|
| S-001 | [CONTEXT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:2 | "Chủ đề: Đổi size giày online" |
| S-002 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:4 | "Bên mình muốn cho khách đổi size giày trên website, không cần gọi hotline." |
| S-003 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:5 | "Khách chỉ được đổi 1 lần cho mỗi đơn, trong vòng 10 ngày kể từ khi nhận hàng." |
| S-004 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:6 | "Giày đã mang rồi thì không đổi." |
| S-005 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:6 | "Kho sẽ kiểm tra giày khi nhận lại." |
| S-006 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:7 | "Phải làm nhanh, khách đừng phải chờ lâu." |
| S-007 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:8 | "Nếu size mới hết hàng thì cho khách chọn hoàn tiền hoặc chờ." |
| S-008 | [OPINION] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:8 | "Cái này tính sau." |
| S-009 | [REQUIREMENT] | Mai (Trưởng bộ phận Kho) | 2026-02-03 | input-mau.txt:9 | "Phí vận chuyển chiều đổi do khách trả." |
| S-010 | [REQUIREMENT] | Bình (CSKH) | 2026-02-03 | input-mau.txt:10 | "Ghi chú thêm từ Bình (CSKH): phí này công ty chịu." |

## Cách đọc mẫu này
- **Một dòng = một ý đơn**, chép **nguyên văn từng ký tự**. Câu chứa hai ý độc lập thì tách, nhưng mẫu này chủ ý giữ nguyên câu S-003 (hai điều kiện "1 lần" và "10 ngày" cùng một câu); việc tách thành hai rule làm ở `model.yaml`.
- `File:vị trí` cho phép lần ngược về dòng gốc. Người nói và ngày giúp phát hiện mâu thuẫn giữa hai người (S-009 và S-010).
- Loại gồm: `[REQUIREMENT]`, `[CONSTRAINT]`, `[CONTEXT]`, `[QUESTION]`, `[OPINION]`, `[NOISE]`. Intake **chỉ phân loại**, không diễn giải, không rút ra rule.
- ID đánh số 3 chữ số, liên tục, theo thứ tự xuất hiện, và **không đổi** sau khi đã cấp.
