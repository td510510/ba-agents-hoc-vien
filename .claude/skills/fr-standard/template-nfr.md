---
id: FR-000
title: NFR - <thuộc tính chất lượng + đối tượng>, ≤ 80 ký tự
epic: EP-00
priority: Must            # Must | Should | Could | Wont
status: draft
sources: S-000, A-000
---
<!--
DÙNG KHI: ticket phi chức năng (tiêu đề bắt đầu "NFR -": hiệu năng, số người dùng đồng thời, nền tảng, tính dễ dùng...).
GIỮ NGUYÊN 12 tiêu đề `## N. ...` (validator nhận diện theo tên), chỉ đổi cách điền. Mục không áp dụng thì viết "Không áp dụng: <lý do một dòng>", đừng bỏ trống hay bịa nội dung.
-->

## 1. Context & User Story
- **Vấn đề/giá trị nghiệp vụ:** vì sao thuộc tính chất lượng này quan trọng với người dùng/kinh doanh (trích nguồn).
- **Actor:** người chịu ảnh hưởng của thuộc tính này.
- **User story:** Là <vai trò>, tôi muốn <thao tác> luôn <đạt mức>, để <giá trị>.
- **Trigger:** thao tác của người dùng bị đo (không phải "người kiểm thử chạy phép đo").

## 2. Preconditions & Postconditions
- **Tiền điều kiện (điều kiện đo):** khối lượng dữ liệu, số người dùng đồng thời, môi trường đo, thời điểm đo. Mục nào nguồn chưa nêu → [OPEN]. Dữ liệu thử phải **khớp mọi BR liên quan** (ví dụ khoảng thời gian mặc định hiển thị), nếu không điều kiện đo tự mâu thuẫn.
- **Hậu điều kiện (đạt):** chỉ số nằm trong ngưỡng ở mục 9.
- **Hậu điều kiện (không đạt):** hành vi khi vượt giới hạn (ví dụ báo lỗi, không hiển thị số liệu cũ), nếu nguồn có nêu.

## 3. Main Flow
Thao tác của **người dùng thật** cần đạt mức này, từng bước. Việc đo đạc để ở mục 8 và 9.
Nếu thuộc tính áp dụng cho nhiều thao tác, mỗi thao tác một dòng kèm ngưỡng riêng.

## 4. Alternative & Exception Flows
- Thao tác **không** thuộc phạm vi mức này (ví dụ xuất file) và hành vi khi vượt giới hạn dữ liệu/tải.
- Dùng đúng thông báo đã có ở FR liên quan (nguyên văn), không viết thông báo mới nếu không có nguồn.

## 5. Business Rules
- **BR-000:** chép nguyên văn từ backlog. Mỗi BR là một cam kết đo được (số + điều kiện).

## 6. Data & Validation
Bảng **đại lượng đo**, không phải trường nhập liệu:
| Đại lượng | Đơn vị | Cách tính | Ngưỡng | Ghi chú |
|-----------|--------|-----------|--------|---------|
| ... | giây / % / số người | phân vị / tỷ lệ lần đạt | ... | ... |

## 7. Permissions & Audit
- Thường "Không áp dụng". Chỉ ghi nếu phép đo hay kết quả đo có quy định về quyền hoặc lưu vết trong nguồn.

## 8. Acceptance Criteria
Mỗi scenario phải là một phép đo mà **hệ thống có thể làm cho fail**:
- `Given` = thiết lập điều kiện đo (khối lượng dữ liệu, số người dùng, môi trường). **Không** viết sẵn kết quả đo ở Given/When.
- `When` = thực hiện thao tác N lần (nêu N, hoặc ghi [OPEN] nếu nguồn chưa nêu).
- `Then` = chỉ số đo được so với ngưỡng (ví dụ "ít nhất 95% số lần hoàn tất trong ≤ 1 giây").
Phân biệt hai loại biên:
- **Biên của điều kiện đầu vào mà hệ thống có thể làm fail** (khối lượng dữ liệu, số người dùng đồng thời, giới hạn dòng): viết thành scenario Gherkin, đủ đúng ngưỡng / ngay trên / ngay dưới.
- **Biên của chính chỉ số đo** (0,999 s so với 1,000 s; 95% so với 94%): đây là **quy tắc chấm** của người đo, không phải hành vi của hệ thống. Ghi ở mục 6 và mục 9 (cách tính, ngưỡng), **không** viết thành scenario Gherkin riêng, vì hệ thống không thể làm chúng fail.
Thêm một scenario cho điều kiện **ngoài** phạm vi đo chỉ khi nguồn có nêu hành vi mong đợi; không thì ghi [OPEN].
Ghi đơn vị và dấu so sánh đúng như BR ("dưới 1 giây" thì ghi "< 1 giây", không đổi thành "≤ 1 giây"). Viết số theo kiểu đã dùng ở FR liên quan để tránh đọc nhầm (ví dụ "1 giây", không "1,000 giây").
```gherkin
@happy
Scenario: <tên>   # BR-000
  Given <điều kiện đo>
  When <thao tác> được thực hiện <N> lần
  Then <chỉ số> ≤ <ngưỡng>

@exception
Scenario: <điều kiện ngoài phạm vi / vượt giới hạn>
  Given ...
  When ...
  Then <hành vi đã nêu ở nguồn, hoặc [OPEN]>
```

## 9. NFR
Trọng tâm của ticket. Mỗi tiêu chí: **số đo + điều kiện đo + cách tính** (phân vị, tỷ lệ lần đạt, khoảng thời gian đo). Thiếu mục nào → ghi vào mục 11, không tự nghĩ số.

## 10. Dependencies & Out of Scope
- **Phụ thuộc:** (chỉ liệt kê FR trong `depends_on` của backlog) FR-000 ...
- **Liên quan:** FR có chung thuộc tính nhưng khác chỉ số (ví dụ FR về số người đồng thời).
- **Ngoài phạm vi:** thao tác/loại tải không nằm trong mức này; **không nêu cách đạt được mức này** (không tên công nghệ, không giải pháp).

## 11. Assumptions & Open Questions
| # | Loại | Nội dung | Chủ sở hữu | Hạn |
|---|------|----------|------------|-----|
| 1 | [OPEN] | Môi trường đo, phía đo (người dùng hay máy chủ), số lần đo tối thiểu, khoảng thời gian đo: nguồn chưa nêu | ... | ... |

## 12. Traceability
- Nguồn: S-000 ...
- Câu trả lời đã duyệt: A-000 ...
- Business rules: BR-000 ...
