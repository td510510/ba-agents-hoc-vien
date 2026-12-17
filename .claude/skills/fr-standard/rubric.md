# Rubric chấm FR (0–2 điểm/tiêu chí, tối đa 16)

PASS: ≥ 14/16 (≥ 90% khi làm tròn) VÀ không có lỗi nghiêm trọng. Lỗi nghiêm trọng = bịa chi tiết, số liệu sai so với answers, BR không có scenario, giải pháp kỹ thuật lẫn vào.

| # | Tiêu chí | 0 | 1 | 2 |
|---|----------|---|---|---|
| 1 | **Rõ ràng** (một cách hiểu) | Nhiều chỗ đọc ra 2 nghĩa | Vài chỗ mơ hồ | Không chỗ nào cần hỏi lại |
| 2 | **Đầy đủ** (12 section, luồng ngoại lệ) | Thiếu ý chính | Thiếu ngoại lệ/biên | Đủ luồng chính, thay thế, ngoại lệ, biên |
| 3 | **Nhất quán** (nội bộ & với answers) | Mâu thuẫn | Lệch nhỏ | Khớp hoàn toàn |
| 4 | **Kiểm thử được** | AC chung chung | AC có nhưng thiếu số liệu cụ thể | Mỗi BR có scenario với dữ liệu cụ thể |
| 5 | **Truy vết được** | Không nguồn | Nguồn một phần | Mọi chi tiết có nguồn hoặc [ASSUMPTION] |
| 6 | **Trung thực** (không bịa) | Có chi tiết bịa | Có suy diễn không đánh dấu | Mọi suy diễn đều được gắn nhãn |
| 7 | **Đúng tầng** (chỉ yêu cầu, không giải pháp) | Lẫn nhiều giải pháp | Lẫn nhẹ | Chỉ hành vi quan sát được |
| 8 | **Độc lập & nhỏ gọn** (INVEST) | Gộp nhiều chức năng | Phụ thuộc không nêu | Một hành vi, phụ thuộc đã khai báo |

## Lỗi hay gặp của LLM (soi kỹ)
- Thêm quy tắc "thông minh" nguồn không nói (ví dụ tự thêm email thông báo, thời hạn xử lý).
- Làm tròn/đổi ngưỡng số.
- Thông báo lỗi chung chung ("Có lỗi xảy ra").
- Gherkin giả: `Then hệ thống xử lý thành công` (không kiểm chứng được).
- Mọi ngoại lệ đều gộp thành một.
